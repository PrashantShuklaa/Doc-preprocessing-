"""YOLO-based ROI detector (pluggable; swap model via config)."""

from pathlib import Path
from typing import Any

import numpy as np

from app.domain.interfaces import ImageArray, BoundingBox
from app.roi.base import ROIDetectorBase


class YOLOROIDetector(ROIDetectorBase):
    """Detect document/card ROIs using a YOLO model. Swappable via factory."""

    def __init__(self, model_path: str | Path | None = None, confidence_threshold: float = 0.5, **kwargs: Any) -> None:
        self.model_path = str(model_path) if model_path else ""
        self.confidence_threshold = confidence_threshold
        self._model: Any = None
        self._load_model()

    def _load_model(self) -> None:
        """Lazy-load YOLO (ultralytics or torch). If not installed or path missing, stays None."""
        try:
            from ultralytics import YOLO
            if self.model_path and Path(self.model_path).exists():
                self._model = YOLO(self.model_path)
            else:
                self._model = None
        except ImportError:
            self._model = None

    def detect(self, image: ImageArray) -> list[BoundingBox]:
        if self._model is None:
            h, w = image.shape[:2]
            return [BoundingBox(x_min=0, y_min=0, x_max=w, y_max=h)]
        # YOLO expects BGR or RGB; results in xyxy
        results = self._model(image, conf=self.confidence_threshold, verbose=False)
        boxes: list[BoundingBox] = []
        for r in results:
            if r.boxes is None:
                continue
            for box in r.boxes:
                xyxy = box.xyxy[0].cpu().numpy()
                x_min, y_min, x_max, y_max = int(xyxy[0]), int(xyxy[1]), int(xyxy[2]), int(xyxy[3])
                boxes.append(BoundingBox(x_min=x_min, y_min=y_min, x_max=x_max, y_max=y_max))
        if not boxes:
            h, w = image.shape[:2]
            return [BoundingBox(x_min=0, y_min=0, x_max=w, y_max=h)]
        return boxes
