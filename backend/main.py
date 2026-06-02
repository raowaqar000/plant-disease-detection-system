"""
Plant Disease Detection API — FastAPI entry point.

Setup:
    1. cp .env.example .env   (fill in ROBOFLOW_API_KEY)
    2. pip install -r requirements.txt
    3. uvicorn main:app --host 0.0.0.0 --port 8000 --reload
"""

import logging
from contextlib import asynccontextmanager

from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.routes import router
from model.detector import PlantDiseaseDetector

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(name)s — %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("═" * 60)
    logger.info("  PhytoScan — Plant Disease Detection API")
    logger.info("═" * 60)

    detector = PlantDiseaseDetector()
    app.state.detector = detector

    try:
        await detector.load_model()
        logger.info("✔  Model ready for inference")
    except RuntimeError as exc:
        logger.error(f"✘  {exc}")
        logger.warning("  /predict will return 503 until the issue is resolved.")

    logger.info("═" * 60)
    yield
    logger.info("Shutting down.")


app = FastAPI(
    title="PhytoScan — Plant Disease Detection API",
    description=(
        "YOLOv8 object detection for 30 plant disease classes across 11 crop species. "
        "Powered by Roboflow inference (local CPU runtime)."
    ),
    version="2.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api", tags=["Plant Disease Detection"])


@app.get("/", include_in_schema=False)
async def root():
    return {
        "message": "PhytoScan — Plant Disease Detection API v2",
        "docs":    "/docs",
        "health":  "/api/health",
        "predict": "POST /api/predict  (multipart/form-data, field: file)",
    }
