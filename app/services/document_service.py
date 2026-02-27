"""Document service: ID ROI extraction + preprocessing, or preprocessing only."""

from typing import Any

import cv2
import numpy as np

from app.domain.interfaces import IROIDetector, ImageArray, BoundingBox
from app.services.pipeline_service import PipelineService


class DocumentService:
    """Orchestrates ROI detection (for ID docs) and preprocessing pipeline."""

    def __init__(
        self,
        pipeline: PipelineService,
        roi_detector: IROIDetector | None = None,
    ) -> None:
        self._pipeline = pipeline
        self._roi_detector = roi_detector

    def process_document(
        self,
        image: ImageArray,
        enabled_steps: list[str],
        context: dict[str, Any] | None = None,
    ) -> ImageArray:
        """Generic document: run preprocessing only (no ROI crop)."""
        return self._pipeline.run(image, enabled_steps, context)

    def process_id_document(
        self,
        image: ImageArray,
        enabled_steps: list[str],
        context: dict[str, Any] | None = None,
    ) -> list[ImageArray]:
        """ID document: detect ROIs, crop each, run pipeline on each crop. Returns list of images."""
        detector = self._roi_detector
        if detector is None:
            # No detector: treat whole image as one
            out = self._pipeline.run(image, enabled_steps, context)
            return [out]
        boxes = detector.detect(image)
        results: list[ImageArray] = []
        for box in boxes:
            crop = image[box.y_min:box.y_max, box.x_min:box.x_max]
            if crop.size == 0:
                continue
            processed = self._pipeline.run(crop, enabled_steps, context)
            results.append(processed)
        if not results:
            processed = self._pipeline.run(image, enabled_steps, context)
            return [processed]
        return results
