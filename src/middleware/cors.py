from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from config.settings import settings


class CORS:
    def __init__(self, app: FastAPI | None = None):
        self.app = app

    def init_app(self, app: FastAPI | None) -> FastAPI:
        app = app or self.app
        assert app

        app.add_middleware(
            CORSMiddleware,
            allow_origins=settings.ALLOWED_CORS_ORIGINS,
            allow_credentials=True,
            allow_methods=["*"],
            allow_headers=["*"],
        )
        return app


cors = CORS()
