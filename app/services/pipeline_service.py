"""Preprocessing pipeline: run only enabled steps in order (Chain of Responsibility)."""

from typing import Any

import numpy as np

from app.domain.interfaces import IPreprocessingStep, ImageArray
from app.preprocessing import STEP_REGISTRY


class PipelineService:
    """Runs a configurable sequence of preprocessing steps. Steps are toggled per request."""

    def __init__(self, step_registry: dict[str, type[IPreprocessingStep]] | None = None) -> None:
        self._registry = step_registry or STEP_REGISTRY

    def run(
        self,
        image: ImageArray,
        enabled_steps: list[str],
        context: dict[str, Any] | None = None,
    ) -> ImageArray:
        """Apply only enabled_steps in registry order. Unknown step names are skipped."""
        order = list(self._registry.keys())
        current = np.asarray(image, dtype=np.uint8)
        ctx = context or {}
        for name in order:
            if name not in enabled_steps:
                continue
            step_cls = self._registry.get(name)
            if step_cls is None:
                continue
            step = step_cls()
            current = step.process(current, ctx)
        return current

    def available_steps(self) -> list[str]:
        return list(self._registry.keys())
