"""Preprocessing pipeline steps (pluggable, togglable)."""

from app.preprocessing.base import PreprocessingStepBase
from app.preprocessing.grayscale import GrayscaleStep
from app.preprocessing.orientation import OrientationStep
from app.preprocessing.skew import SkewCorrectionStep

# Registry: add new steps here (or via config) to keep pipeline extensible
STEP_REGISTRY: dict[str, type[PreprocessingStepBase]] = {
    GrayscaleStep.name: GrayscaleStep,
    OrientationStep.name: OrientationStep,
    SkewCorrectionStep.name: SkewCorrectionStep,
}

__all__ = [
    "PreprocessingStepBase",
    "GrayscaleStep",
    "OrientationStep",
    "SkewCorrectionStep",
    "STEP_REGISTRY",
]
