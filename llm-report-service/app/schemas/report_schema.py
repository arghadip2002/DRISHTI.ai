from pydantic import BaseModel
from typing import Any, Dict


class ReportRequest(BaseModel):
    report_type: str
    data: Dict[str, Any]


class ReportResponse(BaseModel):
    status: str
    report: str