"""Grayscale conversion step."""

import cv2
import numpy as np

from app.domain.interfaces import ImageArray
from app.preprocessing.base import PreprocessingStepBase


class GrayscaleStep(PreprocessingStepBase):
    """Convert image to grayscale for consistent OCR/VLM input."""

    name = "grayscale"

    def process(self, image: ImageArray, context: dict | None = None) -> ImageArray:
        if image.ndim == 2:
            return image
        return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
