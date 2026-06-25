# Document Scanner — Square 1 AI starter

**Part of [Square 1 AI](https://square1-tutor.vercel.app) · Computer Vision · Project 5.**

✅ **Data included.** The dataset is committed in [`dataset/`](dataset/) and is the **same standardized dataset every learner uses** — so results are comparable. It is 100% synthetic and Square 1-owned (no third-party or personal data). You can also download it as a single file from the project page on Square 1.

🖼️ **Computer vision, no heavy downloads.** The core task runs on the included images with the libraries in `requirements.txt` — no model weights or internet needed. The named deep-learning tool is a **stretch goal** only.

MIT licensed — fork it, build on it, put it in your portfolio.

---

# Document Scanner — starter

Starter for Square 1 AI **Computer Vision · Project 5**. Find the page in a phone photo and flatten it into a top-down scan — classical CV, numpy core.

## Setup
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Get the data
The dataset ships in `dataset/` (images + `labels.csv`); download it from your project page (Resources → Dataset) if it isn't already beside this starter.

## Your task
Three tests define the contract — they fail until you implement the stubs in `scanner/detect.py` and `scanner/geometry.py`:
```bash
pytest -q
python -m scanner.cli dataset/images/doc_0000.png
```
Pipeline: `load_image_and_corners` → `edge_response` (numpy Sobel) → `find_document_quad` (largest 4-point quad) → `order_corners` (TL,TR,BR,BL) → `four_point_transform` (solve the homography with numpy, warp flat) → `corner_error` + `quad_iou`. The core must run **without OpenCV** — `cv2` is a stretch goal. Then write up the corner error / IoU you achieved and the one image type that fooled the detector.

Full brief, rubric, and references are on your Square 1 project page. MIT licensed.
