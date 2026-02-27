"""Request/response schemas for document preprocessing API."""

from typing import List

from pydantic import BaseModel, Field


class PipelineOptions(BaseModel):
    """Per-request toggles for preprocessing steps."""

    enabled_steps: List[str] = Field(
        default_factory=lambda: ["skew_correction", "orientation_correction", "grayscale"],
        description="List of step names to run (order follows pipeline). Omit or empty = use defaults.",
    )


class PreprocessResponse(BaseModel):
    """Single improved image (base64)."""

    image_base64: str = Field(..., description="Processed image as base64 (PNG).")
    steps_applied: List[str] = Field(default_factory=list, description="Steps that were run.")


class PreprocessIDResponse(BaseModel):
    """Multiple improved images (one per detected ID ROI)."""

    images_base64: List[str] = Field(..., description="Processed crops as base64 PNGs.")
    steps_applied: List[str] = Field(default_factory=list, description="Steps that were run.")
    rois_detected: int = Field(..., description="Number of ROIs detected.")
