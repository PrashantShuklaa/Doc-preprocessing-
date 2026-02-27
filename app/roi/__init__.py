"""ROI detection: pluggable detectors (YOLO, etc.) and factory."""

from app.roi.factory import ROIDetectorFactory
from app.roi.base import ROIDetectorBase
from app.roi.yolo_detector import YOLOROIDetector
from app.roi.fallback_detector import FallbackROIDetector

__all__ = [
    "ROIDetectorFactory",
    "ROIDetectorBase",
    "YOLOROIDetector",
    "FallbackROIDetector",
]
