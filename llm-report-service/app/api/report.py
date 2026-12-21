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

        report = await generate_report(
            report_type=request.report_type,
            data=request.data
        )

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