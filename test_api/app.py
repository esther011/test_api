from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime
import os

app = FastAPI(title="Test API", version="1.0.0")


class HealthCheckResponse(BaseModel):
    status: str
    timestamp: datetime
    version: str
    environment: str


@app.get("/health", response_model=HealthCheckResponse, tags=["Health"])
def health_check():
    """
    Health check endpoint to verify the API is running.
    
    Returns:
        HealthCheckResponse: Status information including timestamp and environment
    """
    return HealthCheckResponse(
        status="healthy",
        timestamp=datetime.utcnow(),
        version="1.0.0",
        environment=os.getenv("ENVIRONMENT", "development")
    )


@app.get("/health/live", tags=["Health"])
def liveness_check():
    """
    Liveness probe for Kubernetes or container orchestration.
    Returns 200 if the service is alive.
    """
    return {"status": "alive"}


@app.get("/health/ready", tags=["Health"])
def readiness_check():
    """
    Readiness probe for Kubernetes or container orchestration.
    Returns 200 if the service is ready to handle requests.
    """
    return {"status": "ready"}


@app.get("/", tags=["Root"])
def read_root():
    """
    Root endpoint providing API information.
    """
    return {
        "message": "Content Manager API",
        "version": "1.0.0",
        "health_check": "/health",
        "docs": "/docs"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
