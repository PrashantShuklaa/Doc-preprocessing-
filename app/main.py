"""Document Health Improvement Service — FastAPI application."""

from fastapi import FastAPI

from app.api.routes import router

app = FastAPI(
    title="Document Health Improvement Service",
    description="Preprocessing pipeline and ID ROI extraction for OCR/VLM upstream.",
    version="1.0.0",
)

app.include_router(router)


@app.get("/health")
def health():
    return {"status": "ok"}
