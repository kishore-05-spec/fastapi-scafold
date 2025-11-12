from fastapi import FastAPI
from fastapi.routing import APIRoute

from config.settings import settings
from src.api.routes import setup_routes
from src.middleware import setup_middleware


def custom_generate_unique_id(route: APIRoute) -> str:
    return f"{route.tags[0]}-{route.name}"


def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.PROJECT_NAME,
        openapi_url="/api/v1/openapi.json",
        generate_unique_id_function=custom_generate_unique_id,
    )
    app = setup_middleware(app)

    app = setup_routes(app)

    return app
