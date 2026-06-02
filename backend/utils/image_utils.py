"""
Image validation and preprocessing utilities.
"""

import io
import logging
from typing import Tuple

from PIL import Image, UnidentifiedImageError

logger = logging.getLogger(__name__)

# ── Limits ────────────────────────────────────────────────────────────────────
MAX_FILE_SIZE_BYTES = 10 * 1024 * 1024   # 10 MB
MIN_FILE_SIZE_BYTES = 1_000              # 1 KB
MAX_DIMENSION_PX = 8_000
MIN_DIMENSION_PX = 32
ALLOWED_FORMATS = {"JPEG", "PNG", "BMP", "WEBP", "TIFF"}


def validate_image(content: bytes) -> Tuple[bool, str]:
    """
    Validate raw image bytes.

    Returns:
        (True, "") on success
        (False, error_message) on failure
    """
    # ── Size check ────────────────────────────────────────────────────────────
    size = len(content)
    if size < MIN_FILE_SIZE_BYTES:
        return False, "File is too small or empty — please upload a valid image."
    if size > MAX_FILE_SIZE_BYTES:
        return False, (
            f"File size ({size / 1_048_576:.1f} MB) exceeds the 10 MB limit. "
            "Please resize the image and try again."
        )

    # ── PIL decode check ──────────────────────────────────────────────────────
    try:
        img = Image.open(io.BytesIO(content))
        img.verify()                       # verify file integrity without full decode
    except UnidentifiedImageError:
        return False, "Cannot read the file — it does not appear to be a valid image."
    except Exception as exc:
        return False, f"Image validation failed: {exc}"

    # ── Re-open after verify (PIL closes the file after verify()) ─────────────
    try:
        img = Image.open(io.BytesIO(content))
        fmt = img.format
        w, h = img.size
    except Exception as exc:
        return False, f"Could not read image metadata: {exc}"

    # ── Format check ──────────────────────────────────────────────────────────
    if fmt not in ALLOWED_FORMATS:
        return False, (
            f"Unsupported image format '{fmt}'. "
            f"Please upload one of: {', '.join(sorted(ALLOWED_FORMATS))}."
        )

    # ── Dimension check ───────────────────────────────────────────────────────
    if w < MIN_DIMENSION_PX or h < MIN_DIMENSION_PX:
        return False, (
            f"Image dimensions ({w}×{h} px) are too small. "
            f"Minimum is {MIN_DIMENSION_PX}×{MIN_DIMENSION_PX} px."
        )
    if w > MAX_DIMENSION_PX or h > MAX_DIMENSION_PX:
        return False, (
            f"Image dimensions ({w}×{h} px) are too large. "
            f"Maximum is {MAX_DIMENSION_PX}×{MAX_DIMENSION_PX} px."
        )

    return True, ""


def preprocess_for_display(content: bytes, max_size: int = 1_200) -> bytes:
    """
    Resize the image for display/preview purposes only.
    Does NOT affect the image passed to the model (model handles its own resize).

    Returns JPEG bytes.
    """
    img = Image.open(io.BytesIO(content)).convert("RGB")
    w, h = img.size

    if max(w, h) > max_size:
        ratio = max_size / max(w, h)
        new_w, new_h = int(w * ratio), int(h * ratio)
        img = img.resize((new_w, new_h), Image.LANCZOS)

    buf = io.BytesIO()
    img.save(buf, format="JPEG", quality=88, optimize=True)
    return buf.getvalue()


def get_image_metadata(content: bytes) -> dict:
    """Return basic metadata about the image."""
    try:
        img = Image.open(io.BytesIO(content))
        return {
            "format": img.format or "Unknown",
            "width": img.size[0],
            "height": img.size[1],
            "mode": img.mode,
            "size_bytes": len(content),
        }
    except Exception as exc:
        logger.warning(f"Could not read image metadata: {exc}")
        return {"size_bytes": len(content)}
