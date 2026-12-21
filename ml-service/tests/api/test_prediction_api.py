
import io
import os

from PIL import Image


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

    def failing_predict(image_path):
        raise RuntimeError("Model inference failed")

    monkeypatch.setattr(
        "app.api.routes.prediction.prediction_service.predict",
        failing_predict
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


# TEST 5: Temporary file cleanup
def test_temporary_file_cleanup(client, monkeypatch):

    captured_paths = []

    def fake_predict(image_path):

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

    monkeypatch.setattr(
        "app.api.routes.prediction.prediction_service.predict",
        fake_predict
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
