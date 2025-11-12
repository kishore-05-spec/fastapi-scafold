from fastapi import APIRouter

from .health_check import router as health_check_router
from .project import router as project_router
from .user import router as user_router

api_v1_router = APIRouter(prefix="/api/v1")

api_v1_router.include_router(health_check_router)
api_v1_router.include_router(project_router)
api_v1_router.include_router(user_router)
