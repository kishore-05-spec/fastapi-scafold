from fastapi import APIRouter

router = APIRouter(tags=["projects"], prefix="/projects")


@router.get("/")
def get_project_api() -> dict[str, str]:
    return {"status": "Application is up and running!"}
