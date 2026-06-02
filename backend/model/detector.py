"""
Plant Disease Detector — Roboflow REST API.

Sends images to Roboflow's hosted inference endpoint and draws
bounding boxes locally with Pillow.

Zero native dependencies — no torch, no CUDA, no NVIDIA.
Works on Python 3.11 / 3.12 / 3.13+.
"""

import asyncio
import base64
import io
import logging
import os

import httpx
from PIL import Image, ImageDraw, ImageFont

from model.disease_info import DISEASE_INFO, get_disease_info

logger = logging.getLogger(__name__)

_ROBOFLOW_URL = "https://detect.roboflow.com/{project}/{version}"

SEVERITY_COLORS = {
    "None":     (34,  197,  94),
    "Low":      (132, 204,  22),
    "Moderate": (245, 158,  11),
    "High":     (249, 115,  22),
    "Critical": (239,  68,  68),
    "Unknown":  (167, 139, 250),
}


class PlantDiseaseDetector:

    def __init__(self) -> None:
        self._api_key = ""
        self._url     = ""
        self._client: httpx.AsyncClient | None = None

    # ── Lifecycle ──────────────────────────────────────────────────────────────

    async def load_model(self) -> None:
        self._api_key = os.getenv("ROBOFLOW_API_KEY", "").strip()
        project       = os.getenv("ROBOFLOW_PROJECT", "plant-disease-detection-3anip")
        version       = os.getenv("ROBOFLOW_VERSION", "1")

        if not self._api_key:
            raise RuntimeError(
                "ROBOFLOW_API_KEY is not set.\n"
                "  1. Get a free key at https://app.roboflow.com (no credit card)\n"
                "  2. cp .env.example .env  →  fill in ROBOFLOW_API_KEY=rf_...\n"
                "  3. Restart the server"
            )

        self._url    = _ROBOFLOW_URL.format(project=project, version=version)
        self._client = httpx.AsyncClient(timeout=30.0)
        logger.info(f"Roboflow endpoint: {self._url}")

    # ── Public API ─────────────────────────────────────────────────────────────

    def get_class_names(self) -> list[str]:
        return list(DISEASE_INFO.keys())

    async def predict(self, image_bytes: bytes) -> dict:
        if not self._client:
            raise RuntimeError("Detector not initialised — did lifespan run?")
        return await self._run_inference(image_bytes)

    @property
    def is_ready(self) -> bool:
        return self._client is not None

    # ── Inference ──────────────────────────────────────────────────────────────

    async def _run_inference(self, image_bytes: bytes) -> dict:
        image        = Image.open(io.BytesIO(image_bytes)).convert("RGB")
        img_w, img_h = image.size

        conf = float(os.getenv("CONFIDENCE_THRESHOLD", "0.40"))
        iou  = float(os.getenv("IOU_THRESHOLD",        "0.45"))

        b64 = base64.b64encode(image_bytes).decode("utf-8")

        try:
            resp = await self._client.post(
                self._url,
                params={
                    "api_key":    self._api_key,
                    "confidence": int(conf * 100),
                    "overlap":    int(iou  * 100),
                },
                content=b64,
                headers={"Content-Type": "application/x-www-form-urlencoded"},
            )
            resp.raise_for_status()
        except httpx.HTTPStatusError as exc:
            raise RuntimeError(
                f"Roboflow API error {exc.response.status_code}: {exc.response.text}"
            ) from exc
        except httpx.RequestError as exc:
            raise RuntimeError(
                f"Could not reach Roboflow API: {exc}\n"
                "Check your internet connection."
            ) from exc

        data = resp.json()
        predictions   = self._parse_predictions(data)
        annotated_b64 = await asyncio.get_event_loop().run_in_executor(
            None, self._draw_annotations, image, predictions
        )

        return {
            "success":          True,
            "model_type":       "detect",
            "predictions":      predictions,
            "annotated_image":  annotated_b64,
            "image_size":       {"width": img_w, "height": img_h},
            "total_detections": len(predictions),
        }

    # ── Parsing ────────────────────────────────────────────────────────────────

    def _parse_predictions(self, data: dict) -> list[dict]:
        raw = data.get("predictions", [])

        if not raw:
            return [{
                "class_raw":      "No disease detected",
                "class":          "No Disease Detected",
                "confidence":     0.99,
                "confidence_pct": 99.0,
                "bbox":           None,
                "info": {
                    "display_name": "No Disease Detected",
                    "plant":        "—",
                    "type":         "Healthy",
                    "severity":     "None",
                    "description":  "No diseases were detected. The plant appears healthy.",
                    "symptoms":     [],
                    "treatment":    [],
                    "prevention":   [
                        "Continue regular monitoring",
                        "Maintain proper irrigation and fertilization",
                    ],
                    "urgency": "No action required",
                },
            }]

        out = []
        for p in raw:
            cls  = p.get("class", "Unknown")
            conf = float(p.get("confidence", 0))
            cx   = float(p.get("x", 0))
            cy   = float(p.get("y", 0))
            bw   = float(p.get("width",  0))
            bh   = float(p.get("height", 0))

            x1, y1 = cx - bw / 2, cy - bh / 2
            x2, y2 = cx + bw / 2, cy + bh / 2

            info = get_disease_info(cls)
            out.append({
                "class_raw":      cls,
                "class":          info.get("display_name", cls),
                "confidence":     round(conf, 4),
                "confidence_pct": round(conf * 100, 1),
                "bbox":           [round(x1,1), round(y1,1), round(x2,1), round(y2,1)],
                "info":           info,
            })

        out.sort(key=lambda x: x["confidence"], reverse=True)
        return out

    # ── Annotation ─────────────────────────────────────────────────────────────

    def _draw_annotations(self, image: Image.Image, predictions: list[dict]) -> str:
        img  = image.copy().convert("RGB")
        draw = ImageDraw.Draw(img, "RGBA")
        w, h = img.size

        font_size = max(14, min(w, h) // 40)
        try:
            font = ImageFont.truetype(
                "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", font_size
            )
        except Exception:
            font = ImageFont.load_default()

        for pred in predictions:
            if not pred.get("bbox"):
                continue

            x1, y1, x2, y2 = pred["bbox"]
            sev       = pred["info"].get("severity", "Unknown")
            rgb       = SEVERITY_COLORS.get(sev, (167, 139, 250))
            thickness = max(2, min(w, h) // 200)

            draw.rectangle([x1, y1, x2, y2], fill=(*rgb, 35), outline=(*rgb, 220), width=thickness)

            label = f"{pred['class']}  {pred['confidence_pct']}%"
            bb    = draw.textbbox((0, 0), label, font=font)
            tw, th = bb[2] - bb[0], bb[3] - bb[1]
            pad   = 5

            lx1 = x1
            ly1 = y1 - th - pad * 2 if y1 - th - pad * 2 >= 0 else y2
            lx2 = lx1 + tw + pad * 2
            ly2 = ly1 + th + pad * 2

            draw.rectangle([lx1, ly1, lx2, ly2], fill=(*rgb, 210))
            draw.text((lx1 + pad, ly1 + pad), label, fill=(8, 18, 12), font=font)

        buf = io.BytesIO()
        img.save(buf, format="JPEG", quality=88)
        return base64.b64encode(buf.getvalue()).decode()