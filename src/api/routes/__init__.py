from fastapi import FastAPI

from .v1 import api_v1_router


def setup_routes(app: FastAPI) -> FastAPI:
    app.include_router(router=api_v1_router)
    return app


__all__ = ["setup_routes"]
