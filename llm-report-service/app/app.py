from fastapi import FastAPI
from app.logger import setup_logging
from app.api.report import router as report_router

setup_logging(log_level="INFO")

app = FastAPI(
    title="LLM Report Generation Service",
    version="1.0.0"
)


app.include_router(
    report_router,
    prefix="/api/reports",
    tags=["Reports"]
)


@app.get("/")
async def root():

    return {
        "message": "LLM Report Service is running"
    }