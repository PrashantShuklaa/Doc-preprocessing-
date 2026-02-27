"""Fallback ROI detector: full image as single ROI (no ML)."""

import numpy as np

from app.domain.interfaces import ImageArray, BoundingBox
from app.roi.base import ROIDetectorBase


class FallbackROIDetector(ROIDetectorBase):
    """Returns one ROI covering the full image. Use when no model is loaded."""

    def detect(self, image: ImageArray) -> list[BoundingBox]:
        h, w = image.shape[:2]
        return [BoundingBox(x_min=0, y_min=0, x_max=w, y_max=h)]
