from fastapi import APIRouter

router = APIRouter(tags=["health check"], prefix="/health-check")


@router.get("/")
def get_app_health() -> dict[str, str]:
    return {"status": "Application is up and running!"}
