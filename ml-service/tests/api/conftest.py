
import pytest
from fastapi.testclient import TestClient

from app.app import create_app
from app.api.routes import prediction as prediction_routes


@pytest.fixture
def client():
    app = create_app()

    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture
def mock_prediction(monkeypatch):

    def fake_predict(image_path):

        return {
            "predicted_class": "glioma",
            "confidence": 0.98,
            "class_probabilities": {
                "glioma": 0.98,
                "meningioma": 0.01,
                "notumor": 0.005,
                "pituitary": 0.005
            }
        }

    monkeypatch.setattr(
        prediction_routes.prediction_service,
        "predict",
        fake_predict
    )
