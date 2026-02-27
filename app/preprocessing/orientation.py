"""Orientation correction step (0/90/180/270)."""

import cv2
import numpy as np

from app.domain.interfaces import ImageArray
from app.preprocessing.base import PreprocessingStepBase


class OrientationStep(PreprocessingStepBase):
    """Correct page orientation to upright (e.g. using OCR or heuristics)."""

    name = "orientation_correction"

    def process(self, image: ImageArray, context: dict | None = None) -> ImageArray:
        # Heuristic: assume portrait is correct; rotate if width > height and looks like landscape doc
        h, w = image.shape[:2]
        if w > h and w / max(h, 1) > 1.2:
            # Rotate 90 CW to get portrait
            return cv2.rotate(image, cv2.ROTATE_90_CLOCKWISE)
        return image
