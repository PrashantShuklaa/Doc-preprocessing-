"""Skew correction step."""

import cv2
import numpy as np

from app.domain.interfaces import ImageArray
from app.preprocessing.base import PreprocessingStepBase


class SkewCorrectionStep(PreprocessingStepBase):
    """Correct document skew using dominant line angles."""

    name = "skew_correction"

    def process(self, image: ImageArray, context: dict | None = None) -> ImageArray:
        if image.ndim == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        else:
            gray = image
        # Edges and lines
        edges = cv2.Canny(gray, 50, 150)
        lines = cv2.HoughLinesP(
            edges, 1, np.pi / 180, threshold=80, minLineLength=100, maxLineGap=10
        )
        if lines is None or len(lines) == 0:
            return image
        # Median angle (degrees)
        angles = []
        for line in lines:
            x1, y1, x2, y2 = line[0]
            angles.append(np.degrees(np.arctan2(y2 - y1, x2 - x1)))
        angle_deg = np.median(angles)
        # Limit correction to avoid over-rotation
        angle_deg = np.clip(angle_deg, -15, 15)
        if abs(angle_deg) < 0.5:
            return image
        h, w = image.shape[:2]
        M = cv2.getRotationMatrix2D((w / 2, h / 2), angle_deg, 1.0)
        return cv2.warpAffine(
            image, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE
        )
