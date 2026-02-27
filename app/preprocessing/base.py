"""Base class for preprocessing steps (single responsibility, consistent interface)."""

from typing import Any

from app.domain.interfaces import IPreprocessingStep, ImageArray


class PreprocessingStepBase(IPreprocessingStep):
    """Base implementation; subclasses set name and implement process()."""

    name: str = "base"

    def process(self, image: ImageArray, context: dict[str, Any] | None = None) -> ImageArray:
        raise NotImplementedError("Subclasses must implement process()")
