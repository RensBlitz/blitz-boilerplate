import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import hello_router

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def create_app() -> FastAPI:
    """Application factory function"""
    app = FastAPI(
        title="FastAPI Boilerplate",
        description="Clean FastAPI project with modular routers",
        version="1.0.0"
    )

    add_middleware(app)
    add_routes(app)

    @app.on_event("startup")
    async def startup_event():
        logger.info("Application started successfully")

    @app.on_event("shutdown")
    async def shutdown_event():
        logger.info("Application shutting down")

    return app


def add_middleware(app: FastAPI) -> None:
    """Configure middleware"""
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )


def add_routes(app: FastAPI) -> None:
    """Register all route handlers"""
    app.include_router(hello_router)
    logger.info("Routes registered successfully")


app = create_app()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
