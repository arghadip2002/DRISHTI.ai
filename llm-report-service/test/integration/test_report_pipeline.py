
from unittest.mock import AsyncMock, patch

from fastapi.testclient import TestClient
from langchain_core.messages import AIMessage
from langchain_core.runnables import RunnableLambda

from app.app import app

client = TestClient(app)


def test_complete_report_generation_pipeline():

    mock_model = AsyncMock(
        return_value=AIMessage(
            content="# Brain MRI Report\n\nPrediction: Glioma"
        )
    )

    async def fake_llm(prompt_value):
        return await mock_model(prompt_value)

    fake_runnable = RunnableLambda(fake_llm)

    with patch(
        "app.services.report_service.llm",
        fake_runnable
    ):
        response = client.post(
            "/api/reports/generate",
            json={
                "report_type": "brain_mri",
                "data": {
                    "prediction": "glioma",
                    "confidence": 0.96,
                    "probabilities": {
                        "glioma": 0.96,
                        "meningioma": 0.02,
                        "pituitary": 0.01,
                        "notumor": 0.01
                    }
                }
            }
        )

    assert response.status_code == 200

    response_data = response.json()

    assert response_data["status"] == "success"
    assert "# Brain MRI Report" in response_data["report"]
    assert "Glioma" in response_data["report"]

    mock_model.assert_awaited_once()


def test_pipeline_handles_llm_failure():

    async def failing_llm(prompt_value):
        raise RuntimeError("Gemini API unavailable")

    fake_runnable = RunnableLambda(failing_llm)

    with patch(
        "app.services.report_service.llm",
        fake_runnable
    ):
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
    assert response.json()["detail"] == "Unable to generate report"
