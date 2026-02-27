"""FastAPI dependencies: inject pipeline and document service."""

from typing import Annotated

from fastapi import Depends

from app.core.config import settings
from app.domain.interfaces import IROIDetector
from app.roi.factory import ROIDetectorFactory
from app.services.document_service import DocumentService
from app.services.pipeline_service import PipelineService


def get_pipeline() -> PipelineService:
    return PipelineService()


def get_roi_detector() -> IROIDetector:
    return ROIDetectorFactory.create(
        detector_type=settings.roi_detector_type,
        model_path=settings.roi_model_path or None,
        confidence_threshold=settings.roi_confidence,
    )


def get_document_service(
    pipeline: Annotated[PipelineService, Depends(get_pipeline)],
    roi_detector: Annotated[IROIDetector, Depends(get_roi_detector)],
) -> DocumentService:
    return DocumentService(pipeline=pipeline, roi_detector=roi_detector)


PipelineDep = Annotated[PipelineService, Depends(get_pipeline)]
DocumentServiceDep = Annotated[DocumentService, Depends(get_document_service)]
