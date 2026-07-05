"""
Placeholder — FastAPI main application entry point
TODO (Kritik): Wire routes and startup events

POST /analyze       → run LangGraph pipeline, return verdict + audit trail
POST /batch-analyze → process multiple numbers (background task)
GET  /health        → { status: "ok", model: "loaded" }
"""
from fastapi import FastAPI

app = FastAPI(
    title="SurakshaNet ML Service",
    description="LangGraph-orchestrated fraud detection pipeline",
    version="0.1.0",
)

@app.get("/health")
async def health():
    return {"status": "ok", "model": "not_loaded"}

# TODO: add /analyze and /batch-analyze routes
