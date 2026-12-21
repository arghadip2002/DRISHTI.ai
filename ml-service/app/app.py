
from fastapi import FastAPI
from app.api.routes import health
from app.api.routes.prediction import router as prediction_router


def create_app() -> FastAPI:

    app = FastAPI(
        title="NeuroGuard ML API",
        description="Brain Tumor MRI Classification Service",
        version="1.0.0"
    )

    # Register API routes
    app.include_router(health.router)

    # Register prediction routes
    app.include_router(prediction_router)


    return app


app = create_app()
