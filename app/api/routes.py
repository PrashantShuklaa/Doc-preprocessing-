"""FastAPI endpoints: generic document and ID document preprocessing."""

import base64
from io import BytesIO
from typing import List

import cv2
import numpy as np
from fastapi import APIRouter, File, Form, HTTPException, UploadFile

from app.api.deps import DocumentServiceDep, PipelineDep
from app.api.schemas import PreprocessIDResponse, PreprocessResponse
from app.core.config import settings


router = APIRouter(prefix="/v1", tags=["document-health"])


def _decode_image(file_bytes: bytes) -> np.ndarray:
    arr = np.frombuffer(file_bytes, dtype=np.uint8)
    img = cv2.imdecode(arr, cv2.IMREAD_COLOR)
    if img is None:
        raise HTTPException(status_code=400, detail="Invalid or unsupported image.")
    return img


def _encode_image(image: np.ndarray) -> str:
    buf = BytesIO()
    if image.ndim == 2:
        ok = cv2.imencode(".png", image, buf)
    else:
        ok = cv2.imencode(".png", image, buf)
    if not ok:
        raise HTTPException(status_code=500, detail="Failed to encode result image.")
    return base64.b64encode(buf.getvalue()).decode("ascii")


@router.get("/steps", response_model=List[str])
def list_steps(pipeline: PipelineDep) -> List[str]:
    """Return available preprocessing step names (for request payloads)."""
    return pipeline.available_steps()


@router.post("/preprocess", response_model=PreprocessResponse)
def preprocess_document(
    file: UploadFile = File(..., description="Document image"),
    enabled_steps: str = Form(default="", description="Comma-separated step names; empty = defaults"),
    document_service: DocumentServiceDep,
    pipeline: PipelineDep,
) -> PreprocessResponse:
    """
    Generic document: run preprocessing pipeline only (no ROI detection).
    Toggle steps via form field `enabled_steps` (e.g. skew_correction,grayscale).
    """
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Upload an image file.")
    body = file.file.read()
    image = _decode_image(body)
    steps = [s.strip() for s in enabled_steps.split(",") if s.strip()] or settings.default_steps
    # Validate against available
    available = pipeline.available_steps()
    steps = [s for s in steps if s in available]
    if not steps:
        steps = list(available)
    result = document_service.process_document(image, steps)
    return PreprocessResponse(
        image_base64=_encode_image(result),
        steps_applied=steps,
    )


@router.post("/preprocess/id", response_model=PreprocessIDResponse)
def preprocess_id_document(
    file: UploadFile = File(..., description="Page image containing ID card(s)"),
    enabled_steps: str = Form(default="", description="Comma-separated step names; empty = defaults"),
    document_service: DocumentServiceDep,
    pipeline: PipelineDep,
) -> PreprocessIDResponse:
    """
    ID document: detect ROI(s), crop, then run preprocessing on each crop.
    Toggle steps via form field `enabled_steps`.
    """
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Upload an image file.")
    body = file.file.read()
    image = _decode_image(body)
    steps = [s.strip() for s in enabled_steps.split(",") if s.strip()] or settings.default_steps
    available = pipeline.available_steps()
    steps = [s for s in steps if s in available]
    if not steps:
        steps = list(available)
    results = document_service.process_id_document(image, steps)
    encoded = [_encode_image(img) for img in results]
    return PreprocessIDResponse(
        images_base64=encoded,
        steps_applied=steps,
        rois_detected=len(results),
    )
