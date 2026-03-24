from fastapi import APIRouter, FastAPI

from app.api.v1.endpoints.health import router as health_router
from app.core.config import settings

app = FastAPI(title=settings.app_name, version=settings.app_version, debug=settings.debug)

api_v1_router = APIRouter(prefix="/api/v1")
api_v1_router.include_router(health_router)

app.include_router(api_v1_router)


@app.get("/", tags=["root"])
def read_root() -> dict[str, str]:
    return {
        "message": f"Welcome to {settings.app_name}",
        "docs": "/docs",
    }
