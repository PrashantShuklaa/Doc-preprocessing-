# Document Health Improvement Service

Single microservice for document preprocessing (quality, skew, orientation, grayscale) and ID ROI extraction before OCR/VLM.

## Architecture

- **Domain** (`app/domain`): `IPreprocessingStep`, `IROIDetector` — swappable strategies.
- **Preprocessing** (`app/preprocessing`): Pipeline steps (skew, orientation, grayscale). Add a new step by implementing `PreprocessingStepBase` and registering in `STEP_REGISTRY`.
- **ROI** (`app/roi`): Pluggable detectors (fallback, YOLO). Swap via `ROIDetectorFactory` and config `DOC_ROI_DETECTOR_TYPE`, `DOC_ROI_MODEL_PATH`.
- **Services** (`app/services`): `PipelineService` runs enabled steps; `DocumentService` orchestrates ROI + pipeline.
- **API** (`app/api`): FastAPI routes and DI.

## Endpoints

- `GET /v1/steps` — list available step names.
- `POST /v1/preprocess` — generic document (image + `enabled_steps` form).
- `POST /v1/preprocess/id` — ID document (ROI detection + pipeline per crop).

## Add a new preprocessing step

1. Create `app/preprocessing/denoise.py` (or similar).
2. Subclass `PreprocessingStepBase`, set `name = "denoise"`, implement `process(image, context) -> image`.
3. In `app/preprocessing/__init__.py`, import the step and add to `STEP_REGISTRY`: `STEP_REGISTRY["denoise"] = DenoiseStep`.
4. Clients can then pass `enabled_steps=...,denoise` (or use defaults).

## Swap ROI model

1. Implement `IROIDetector` (e.g. in `app/roi/custom_detector.py`).
2. Register: `ROIDetectorFactory.register("custom", CustomROIDetector)`.
3. Set env `DOC_ROI_DETECTOR_TYPE=custom` and any model path/options.

## Run

From the project root:

```bash
cd document_Health_improver
python3 -m venv .venv   # if you need a fresh venv
.venv/bin/pip install -r requirements.txt
.venv/bin/uvicorn app.main:app --reload
```

Or with the run script (uses `python3 -m uvicorn`):

```bash
./run.sh
```

- Health: **http://127.0.0.1:8000/health**
- API docs: **http://127.0.0.1:8000/docs**

Optional YOLO: add `ultralytics` to requirements and set `DOC_ROI_DETECTOR_TYPE=yolo`, `DOC_ROI_MODEL_PATH=/path/to/model.pt`.
