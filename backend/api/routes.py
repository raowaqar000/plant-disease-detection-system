"""
API route definitions.
"""

import base64
import logging
import time

from fastapi import APIRouter, File, HTTPException, Request, UploadFile
from fastapi.responses import JSONResponse

from utils.image_utils import (
    get_image_metadata,
    preprocess_for_display,
    validate_image,
)

logger = logging.getLogger(__name__)
router = APIRouter()


# ── Health ─────────────────────────────────────────────────────────────────────

@router.get("/health", summary="Health check")
async def health_check(request: Request):
    detector = getattr(request.app.state, "detector", None)

    model_loaded = detector is not None and getattr(detector, "is_ready", False)

    return {
        "status": "healthy" if model_loaded else "loading",
        "model_loaded": model_loaded,
        "service": "Plant Disease Detection API v1.0",
    }


# ── Disease catalogue ──────────────────────────────────────────────────────────

@router.get("/diseases", summary="List all detectable diseases")
async def list_diseases(request: Request):
    detector = getattr(request.app.state, "detector", None)

    if detector and detector.is_ready:
        names = detector.get_class_names()
    else:
        from model.disease_info import DISEASE_INFO
        names = list(DISEASE_INFO.keys())

    return {"total": len(names), "diseases": names}


# ── Prediction ─────────────────────────────────────────────────────────────────

@router.post("/predict", summary="Detect plant disease from an uploaded image")
async def predict_disease(request: Request, file: UploadFile = File(...)):

    # ── Content-type guard ───────────────────────────────────────
    ct = file.content_type or ""
    if not ct.startswith("image/") and ct not in ("application/octet-stream", ""):
        raise HTTPException(
            status_code=415,
            detail=f"Unsupported media type '{ct}'. Please upload an image file.",
        )

    # ── Read file ────────────────────────────────────────────────
    try:
        content = await file.read()
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    # ── Validate image ───────────────────────────────────────────
    valid, err_msg = validate_image(content)
    if not valid:
        raise HTTPException(status_code=422, detail=err_msg)

    # ── Metadata ────────────────────────────────────────────────
    meta = get_image_metadata(content)

    # ── Preview image ───────────────────────────────────────────
    try:
        preview_bytes = preprocess_for_display(content, max_size=900)
        preview_b64 = base64.b64encode(preview_bytes).decode()
    except Exception:
        preview_b64 = None

    # ── Detector ────────────────────────────────────────────────
    detector = getattr(request.app.state, "detector", None)

    if detector is None or not detector.is_ready:
        raise HTTPException(
            status_code=503,
            detail="The AI model is still loading. Please retry in a few seconds.",
        )

    # ── Inference ───────────────────────────────────────────────
    t0 = time.perf_counter()

    try:
        result = await detector.predict(content)
    except Exception as exc:
        logger.exception("Inference error")
        raise HTTPException(status_code=500, detail=str(exc))

    elapsed = round(time.perf_counter() - t0, 3)

    result["processing_time_s"] = elapsed
    result["file_name"] = file.filename or "upload"
    result["image_metadata"] = meta
    result["preview_image"] = preview_b64

    return JSONResponse(content=result)