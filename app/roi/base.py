"""Base ROI detector (implements domain IROIDetector)."""

from app.domain.interfaces import IROIDetector, ImageArray, BoundingBox


class ROIDetectorBase(IROIDetector):
    """Base for concrete ROI detectors; implement detect()."""

    def detect(self, image: ImageArray) -> list[BoundingBox]:
        raise NotImplementedError("Subclasses must implement detect()")
