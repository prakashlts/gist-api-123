from fastapi import FastAPI
from src.routes.gist_api import router as gist_router


app = FastAPI(
    title="GitHub Gists API"
)


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


app.include_router(gist_router)

