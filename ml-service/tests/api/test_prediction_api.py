
import io
import os

from PIL import Image
from app.api.routes.prediction import get_prediction_service



def create_test_image():

    image = Image.new(
        "RGB",
        (224, 224),
        color="white"
    )

    image_bytes = io.BytesIO()

    image.save(image_bytes, format="JPEG")

    image_bytes.seek(0)

    return image_bytes


# TEST 1: Successful prediction
def test_successful_prediction(client, mock_prediction):

    image = create_test_image()

    response = client.post(
        "/api/v1/predict",
        files={
            "file": (
                "brain_mri.jpg",
                image,
                "image/jpeg"
            )
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["success"] is True
    assert data["predicted_class"] == "glioma"
    assert data["confidence"] == 0.98

    assert "class_probabilities" in data
    assert data["message"] == "Prediction completed successfully"


# TEST 2: Unsupported file extension
def test_unsupported_extension(client):

    response = client.post(
        "/api/v1/predict",
        files={
            "file": (
                "document.pdf",
                b"fake pdf content",
                "application/pdf"
            )
        }
    )

    assert response.status_code == 400


# TEST 3: Empty file upload
def test_empty_file(client):

    response = client.post(
        "/api/v1/predict",
        files={
            "file": (
                "empty.jpg",
                b"",
                "image/jpeg"
            )
        }
    )

    assert response.status_code == 400


# TEST 4: Prediction service failure
def test_prediction_service_failure(client, monkeypatch):

    class MockPredictionService:

        def predict(self, image_path):
            raise RuntimeError("Model inference failed")


    client.app.dependency_overrides[get_prediction_service] = (
        lambda: MockPredictionService()
    )

    image = create_test_image()

    response = client.post(
        "/api/v1/predict",
        files={
            "file": (
                "brain_mri.jpg",
                image,
                "image/jpeg"
            )
        }
    )

    assert response.status_code == 500

    assert response.json()["detail"] == (
        "An internal error occurred during prediction."
    )

    client.app.dependency_overrides.clear()


# TEST 5: Temporary file cleanup
def test_temporary_file_cleanup(client):

    captured_paths = []

    class MockPredictionService:

        def predict(self, image_path):

            captured_paths.append(image_path)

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

    from app.api.routes.prediction import get_prediction_service

    client.app.dependency_overrides[get_prediction_service] = (
        lambda: MockPredictionService()
    )

    image = create_test_image()

    response = client.post(
        "/api/v1/predict",
        files={
            "file": (
                "brain_mri.jpg",
                image,
                "image/jpeg"
            )
        }
    )

    assert response.status_code == 200

    assert len(captured_paths) == 1

    assert not os.path.exists(captured_paths[0])

    client.app.dependency_overrides.clear()