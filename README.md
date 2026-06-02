# 🌿 PhytoScan — AI Plant Disease Detection System

A fully functional, end-to-end plant disease detection web application using a
**pre-trained YOLOv8 model** (no training required) backed by a **FastAPI** server
and a pure **HTML + CSS + JS** frontend.

---

## 📁 Project Structure

```
plant-disease-detector/
│
├── backend/
│   ├── main.py                  ← FastAPI app entry point
│   ├── requirements.txt         ← Python dependencies
│   │
│   ├── api/
│   │   ├── __init__.py
│   │   └── routes.py            ← REST API routes
│   │
│   ├── model/
│   │   ├── __init__.py
│   │   ├── detector.py          ← YOLOv8 model loading & inference
│   │   └── disease_info.py      ← 38-class disease info database
│   │
│   ├── utils/
│   │   ├── __init__.py
│   │   └── image_utils.py       ← Image validation & preprocessing
│   │
│   └── model_cache/             ← Downloaded model weights (auto-created)
│
└── frontend/
    ├── index.html               ← Single-page application
    ├── css/
    │   └── styles.css           ← Botanical Intelligence dark theme
    └── js/
        └── app.js               ← Frontend logic (upload, API, rendering)
```

---

## 🤖 AI Model

| Property      | Value                                                                 |
|---------------|-----------------------------------------------------------------------|
| Architecture  | YOLOv8 (Ultralytics)                                                  |
| Source        | [foduucom/plant-leaf-disease-detection](https://huggingface.co/foduucom/plant-leaf-disease-detection) (HuggingFace) |
| Dataset       | PlantVillage (open-access)                                            |
| Classes       | 38 disease classes across 14 crop species                             |
| Training      | **None required** — pre-trained weights downloaded automatically      |

---

## 🚀 Quick Start

### Prerequisites

- **Python 3.10+** (3.11 recommended)
- **pip** or **pip3**
- Internet connection (first run only — to download model ~6 MB)

---

### Step 1 — Clone / Navigate to the project

```bash
cd plant-disease-detector/backend
```

### Step 2 — Create a virtual environment (recommended)

```bash
# Create venv
python -m venv venv

# Activate on Linux/macOS
source venv/bin/activate

# Activate on Windows
venv\Scripts\activate
```

### Step 3 — Install Python dependencies

```bash
pip install -r requirements.txt
```

> ⚠️ `opencv-python-headless` is used instead of `opencv-python` to avoid GUI
> dependencies on servers. If you're on a desktop and face issues, try:
> `pip install opencv-python` instead.

### Step 4 — Start the backend API server

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

**First-run output** (model downloads automatically):

```
08:42:01  INFO     Plant Disease Detection API — starting up
08:42:01  INFO     Model not found locally — downloading from HuggingFace…
08:42:14  INFO     Model saved to model_cache/plant_disease_yolov8.pt
08:42:15  INFO     Model loaded — task='classify', classes=38
08:42:15  INFO     ✔  Model ready for inference
INFO:     Uvicorn running on http://0.0.0.0:8000
```

Subsequent starts skip the download and load in ~2 seconds.

### Step 5 — Open the frontend

Open a **new terminal** and serve the frontend with Python's built-in server:

```bash
cd plant-disease-detector/frontend
python -m http.server 3000
```

Then open your browser at: **http://localhost:3000**

> **Alternative:** You can simply open `frontend/index.html` directly in your
> browser (`file://...`). CORS is fully enabled on the backend, so this works too.

---

## 📡 API Endpoints

| Method | Endpoint         | Description                                      |
|--------|------------------|--------------------------------------------------|
| `GET`  | `/api/health`    | Health check + model load status                 |
| `GET`  | `/api/diseases`  | List all 38 detectable disease class names       |
| `POST` | `/api/predict`   | Upload image → get predictions + annotated image |
| `GET`  | `/docs`          | Swagger UI (interactive API documentation)       |
| `GET`  | `/redoc`         | ReDoc API documentation                          |

### `POST /api/predict` — Request

```
Content-Type: multipart/form-data
Field: file  (image/jpeg, image/png, image/bmp, image/webp — max 10 MB)
```

### `POST /api/predict` — Response (JSON)

```json
{
  "success": true,
  "model_type": "classify",
  "predictions": [
    {
      "class_raw": "Tomato___Late_blight",
      "class": "Tomato — Late blight",
      "confidence": 0.9134,
      "confidence_pct": 91.3,
      "bbox": null,
      "info": {
        "display_name": "Late Blight",
        "plant": "Tomato",
        "type": "Fungal/Oomycete",
        "severity": "Critical",
        "description": "...",
        "symptoms": ["..."],
        "treatment": ["..."],
        "prevention": ["..."],
        "urgency": "CRITICAL – Act immediately"
      }
    },
    ...
  ],
  "annotated_image": "<base64-jpeg>",
  "preview_image": "<base64-jpeg>",
  "image_size": { "width": 800, "height": 600 },
  "total_detections": 1,
  "processing_time_s": 1.24,
  "file_name": "tomato_leaf.jpg",
  "image_metadata": {
    "format": "JPEG",
    "width": 800,
    "height": 600,
    "mode": "RGB",
    "size_bytes": 184320
  }
}
```

---

## 🌱 Supported Crops & Diseases

| Crop              | Diseases Detected                                                                 |
|-------------------|-----------------------------------------------------------------------------------|
| 🍎 Apple          | Apple Scab, Black Rot, Cedar Apple Rust, Healthy                                  |
| 🫐 Blueberry      | Healthy                                                                           |
| 🍒 Cherry         | Powdery Mildew, Healthy                                                           |
| 🌽 Corn (Maize)   | Gray Leaf Spot, Common Rust, Northern Leaf Blight, Healthy                        |
| 🍇 Grape          | Black Rot, Esca (Black Measles), Leaf Blight, Healthy                             |
| 🍊 Orange         | Citrus Greening (HLB) — **Critical**                                              |
| 🍑 Peach          | Bacterial Spot, Healthy                                                           |
| 🫑 Bell Pepper    | Bacterial Spot, Healthy                                                           |
| 🥔 Potato         | Early Blight, Late Blight, Healthy                                                |
| 🫐 Raspberry      | Healthy                                                                           |
| 🫘 Soybean        | Healthy                                                                           |
| 🎃 Squash         | Powdery Mildew                                                                    |
| 🍓 Strawberry     | Leaf Scorch, Healthy                                                              |
| 🍅 Tomato         | Bacterial Spot, Early Blight, Late Blight, Leaf Mold, Septoria Leaf Spot,        |
|                   | Spider Mites, Target Spot, Yellow Leaf Curl Virus, Mosaic Virus, Healthy          |

---

## 🔧 Troubleshooting

### `RuntimeError: Model is not loaded`
The model is still downloading. Wait a few seconds and retry.

### `Connection refused` in the browser
Make sure the backend is running: `uvicorn main:app --port 8000`

### `ModuleNotFoundError: No module named 'ultralytics'`
Run: `pip install -r requirements.txt` from inside the `backend/` directory.

### Model download fails
- Check your internet connection.
- Try manually downloading from:
  `https://huggingface.co/foduucom/plant-leaf-disease-detection`
  and placing the `best.pt` file at `backend/model_cache/plant_disease_yolov8.pt`.

### `opencv-python` install fails on a server/CI
Use `opencv-python-headless` (already in `requirements.txt`):
```bash
pip install opencv-python-headless
```

---

## ⚡ GPU Acceleration (Optional)

YOLOv8 automatically uses CUDA if a compatible GPU and PyTorch-CUDA are available.

```bash
# Install PyTorch with CUDA 11.8 support
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
```

---

## 📄 License & Attribution

- **Model weights**: `foduucom/plant-leaf-disease-detection` (HuggingFace)
- **Training dataset**: PlantVillage — Hughes & Salathé, 2015 (arXiv:1511.08060)
- **YOLOv8**: Ultralytics — AGPL-3.0 license

> ⚠️ **Disclaimer**: PhytoScan is designed for preliminary diagnostic support only.
> It is not a substitute for professional agricultural advice.
> Always consult a qualified agronomist or plant pathologist for critical decisions.
