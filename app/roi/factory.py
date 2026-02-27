"""Factory for ROI detectors (Strategy selection by config)."""

from typing import Any

from app.domain.interfaces import IROIDetector
from app.roi.fallback_detector import FallbackROIDetector
from app.roi.yolo_detector import YOLOROIDetector


class ROIDetectorFactory:
    """Create ROI detector by type; minimal code change to add or swap models."""

    _registry: dict[str, type] = {
        "yolo": YOLOROIDetector,
        "fallback": FallbackROIDetector,
    }

    @classmethod
    def register(cls, name: str, detector_cls: type) -> None:
        cls._registry[name] = detector_cls

    @classmethod
    def create(cls, detector_type: str = "fallback", **kwargs: Any) -> IROIDetector:
        impl = cls._registry.get(detector_type) or FallbackROIDetector
        return impl(**kwargs)
