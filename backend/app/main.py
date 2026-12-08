from fastapi import FastAPI

from app.core.config import settings
from app.api.v1.router import api_router


def create_app() -> FastAPI:

    app = FastAPI(
        title=settings.APP_NAME,
        version=settings.APP_VERSION,
        debug=settings.DEBUG,
        description=(
            "AI-powered production incident "
            "investigation system"
        )
    )

    app.include_router(
        api_router,
        prefix=settings.API_V1_PREFIX
    )

    @app.get("/", tags=["Root"])
    async def root():
        return {
            "message": "Welcome to TraceLens API",
            "version": settings.APP_VERSION
        }

    return app


app = create_app()