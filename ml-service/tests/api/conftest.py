import pytest
from fastapi.testclient import TestClient

from app.app import create_app
from app.api.routes.prediction import get_prediction_service


@pytest.fixture
def mock_prediction():

    class FakePredictionService:

        def predict(self, image_path):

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

    return FakePredictionService()


@pytest.fixture
def client(mock_prediction):

    app = create_app()

    app.dependency_overrides[get_prediction_service] = (
        lambda: mock_prediction
    )

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
