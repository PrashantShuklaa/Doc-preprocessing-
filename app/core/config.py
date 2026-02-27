"""Application config (env-based)."""

from pathlib import Path
from typing import List

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="DOC_", env_file=".env", extra="ignore")

    # ROI detector: "yolo" | "fallback"
    roi_detector_type: str = "fallback"
    roi_model_path: str = ""
    roi_confidence: float = 0.5

    # Default pipeline steps if client omits (all enabled)
    default_steps: List[str] = ["skew_correction", "orientation_correction", "grayscale"]


settings = Settings()
