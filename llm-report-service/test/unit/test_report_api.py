
from fastapi.testclient import TestClient
from unittest.mock import AsyncMock, patch

from app.app import app


client = TestClient(app)


def test_root_endpoint():

    response = client.get("/")

    assert response.status_code == 200

    assert response.json() == {
        "message": "LLM Report Service is running"
    }


def test_successful_report_generation():

    with patch(
        "app.api.report.generate_report",
        new_callable=AsyncMock
    ) as mock_generate:

        mock_generate.return_value = "# Brain MRI Report"

        response = client.post(
            "/api/reports/generate",
            json={
                "report_type": "brain_mri",
                "data": {
                    "prediction": "glioma",
                    "confidence": 0.96
                }
            }
        )

    assert response.status_code == 200

    assert response.json() == {
        "status": "success",
        "report": "# Brain MRI Report"
    }

    mock_generate.assert_awaited_once()


def test_missing_report_type():

    response = client.post(
        "/api/reports/generate",
        json={
            "data": {
                "prediction": "glioma"
            }
        }
    )

    assert response.status_code == 422


def test_missing_data():

    response = client.post(
        "/api/reports/generate",
        json={
            "report_type": "brain_mri"
        }
    )

    assert response.status_code == 422


def test_empty_data():

    with patch(
        "app.api.report.generate_report",
        new_callable=AsyncMock
    ) as mock_generate:

        mock_generate.return_value = "# Empty Data Report"

        response = client.post(
            "/api/reports/generate",
            json={
                "report_type": "brain_mri",
                "data": {}
            }
        )

    assert response.status_code == 200


def test_llm_failure():

    with patch(
        "app.api.report.generate_report",
        new_callable=AsyncMock
    ) as mock_generate:

        mock_generate.side_effect = RuntimeError("Gemini API failed")

        response = client.post(
            "/api/reports/generate",
            json={
                "report_type": "brain_mri",
                "data": {
                    "prediction": "glioma"
                }
            }
        )

    assert response.status_code == 502

    assert response.json() == {
        "detail": "Unable to generate report"
    }


def test_unexpected_exception():

    with patch(
        "app.api.report.generate_report",
        new_callable=AsyncMock
    ) as mock_generate:

        mock_generate.side_effect = Exception("Unexpected error")

        response = client.post(
            "/api/reports/generate",
            json={
                "report_type": "brain_mri",
                "data": {
                    "prediction": "glioma"
                }
            }
        )

    assert response.status_code == 502
