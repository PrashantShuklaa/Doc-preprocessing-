"""Domain interfaces for document preprocessing and ROI detection.

Design: Strategy-style abstractions so pipeline steps and ROI models
are swappable without touching core logic.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any

import numpy as np

# Type alias for image data (H, W) or (H, W, C); uint8
ImageArray = np.ndarray


@dataclass(frozen=True)
class BoundingBox:
    """Axis-aligned ROI box: (x_min, y_min, x_max, y_max) in pixel coords."""

    x_min: int
    y_min: int
    x_max: int
    y_max: int

    @property
    def width(self) -> int:
        return max(0, self.x_max - self.x_min)

    @property
    def height(self) -> int:
        return max(0, self.y_max - self.y_min)


class IPreprocessingStep(ABC):
    """Abstract preprocessing step (Chain of Responsibility / Pipeline step)."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Unique step identifier for toggling and logging."""
        ...

    @abstractmethod
    def process(self, image: ImageArray, context: dict[str, Any] | None = None) -> ImageArray:
        """Apply this step; returns new image. Context is optional pipeline state."""
        ...


class IROIDetector(ABC):
    """Pluggable ROI detector (Strategy). Implementations: YOLO, other models."""

    @abstractmethod
    def detect(self, image: ImageArray) -> list[BoundingBox]:
        """Detect document/card ROIs; returns list of bounding boxes (e.g. one per ID card)."""
        ...
