
import pytest
from pydantic import ValidationError

from app.schemas.report_schema import (
    ReportRequest,
    ReportResponse
)


# ==========================================
# REPORT REQUEST TESTS
# ==========================================

def test_valid_report_request():

    request = ReportRequest(
        report_type="brain_mri",
        data={
            "prediction": "glioma",
            "confidence": 96.5
        }
    )

    assert request.report_type == "brain_mri"
    assert request.data["prediction"] == "glioma"


def test_missing_report_type():

    with pytest.raises(ValidationError):

        ReportRequest(
            data={"prediction": "glioma"}
        )


def test_missing_data():

    with pytest.raises(ValidationError):

        ReportRequest(
            report_type="brain_mri"
        )


def test_empty_data():

    request = ReportRequest(
        report_type="brain_mri",
        data={}
    )

    assert request.data == {}


def test_nested_report_data():

    request = ReportRequest(
        report_type="brain_mri",
        data={
            "prediction": "glioma",
            "probabilities": {
                "glioma": 96.5,
                "meningioma": 1.2
            }
        }
    )

    assert request.data["probabilities"]["glioma"] == 96.5


# ==========================================
# REPORT RESPONSE TESTS
# ==========================================

def test_valid_report_response():

    response = ReportResponse(
        status="success",
        report="# Brain MRI Report"
    )

    assert response.status == "success"
    assert response.report == "# Brain MRI Report"


def test_missing_status():

    with pytest.raises(ValidationError):

        ReportResponse(
            report="Sample report"
        )


def test_missing_report():

    with pytest.raises(ValidationError):

        ReportResponse(
            status="success"
        )
