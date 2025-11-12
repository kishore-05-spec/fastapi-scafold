from fastapi import FastAPI

from .authentication import KeycloakAuthenticationMiddleware
from .cors import cors


def setup_middleware(app: FastAPI) -> FastAPI:
    """
    Register middleware
    """
    app = cors.init_app(app)
    app.add_middleware(KeycloakAuthenticationMiddleware)

    return app


__all__ = ["setup_middleware"]
