"""Domain layer: interfaces and value types."""

from app.domain.interfaces import (
    IPreprocessingStep,
    IROIDetector,
    ImageArray,
    BoundingBox,
)

__all__ = [
    "IPreprocessingStep",
    "IROIDetector",
    "ImageArray",
    "BoundingBox",
]
