from fastapi import APIRouter, HTTPException
import logging

from app.schemas.report_schema import (
    ReportRequest,
    ReportResponse
)

from app.services.report_service import generate_report


router = APIRouter()
logger = logging.getLogger(__name__)

@router.post("/generate", response_model=ReportResponse)
async def create_report(request: ReportRequest):

    try:
        logger.info("/generate API Triggered by the Node Server")
        report = await generate_report(
            report_type=request.report_type,
            data=request.data
        )

        logger.info("RESULT is ready to returned to the Node Server")
        return ReportResponse(
            status="success",
            report=report
        )

    except Exception:

        logger.exception("Report generation failed")

        raise HTTPException(
            status_code=502,
            detail="Unable to generate report"
        )