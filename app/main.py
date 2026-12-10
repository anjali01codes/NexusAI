
from fastapi import FastAPI

app = FastAPI(
    title="NexusAI",
    description="Intelligent Knowledge and Research Platform",
    version="0.1.0",
)


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "NexusAI",
        "version": "0.1.0",
    }
