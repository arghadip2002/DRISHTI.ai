
import pytest
from pathlib import Path
import src.pipelines.prediction_pipeline as prediction_module


# ==================================================
# SUCCESSFUL PREDICTION TEST
# ==================================================

def test_prediction_pipeline_integration(tmp_path, monkeypatch):

    # ==========================================
    # CREATE DUMMY MRI IMAGE
    # ==========================================

    image_path = tmp_path / "brain_mri.jpg"

    image_path.write_bytes(b"fake image content")

    # ==========================================
    # EXPECTED PREDICTION
    # ==========================================

    expected_prediction = {

        "predicted_class": "glioma",

        "confidence": 98.45,

        "class_probabilities": {

            "glioma": 98.45,
            "meningioma": 0.75,
            "notumor": 0.50,
            "pituitary": 0.30
        }
    }

    # ==========================================
    # FAKE MODEL PREDICTOR
    # ==========================================

    class FakeModelPredictor:

        def __init__(self, model_path):

            self.model_path = model_path

        def predict(self, image_path):

            image_path = Path(image_path)

            assert image_path.exists()

            assert image_path.suffix == ".jpg"

            return expected_prediction

    # ==========================================
    # APPLY MONKEYPATCH
    # ==========================================

    monkeypatch.setattr(
        prediction_module,
        "ModelPredictor",
        FakeModelPredictor
    )

    # ==========================================
    # EXECUTE PREDICTION PIPELINE
    # ==========================================

    pipeline = prediction_module.PredictionPipeline()

    result = pipeline.run_prediction(image_path)

    # ==========================================
    # ASSERT PREDICTION RESULTS
    # ==========================================

    assert result == expected_prediction

    assert result["predicted_class"] == "glioma"

    assert result["confidence"] == 98.45

    assert len(result["class_probabilities"]) == 4

    assert "glioma" in result["class_probabilities"]





# ==================================================
# INVALID IMAGE TEST
# ==================================================

def test_prediction_pipeline_invalid_image(tmp_path, monkeypatch):

    # ==========================================
    # FAKE MODEL PREDICTOR
    # ==========================================

    class FakeModelPredictor:

        def __init__(self, model_path):

            self.model_path = model_path

        def predict(self, image_path):

            pytest.fail(
                "Model prediction should not execute "
                "for a missing image."
            )

    monkeypatch.setattr(
        prediction_module,
        "ModelPredictor",
        FakeModelPredictor
    )

    # ==========================================
    # EXECUTE PIPELINE
    # ==========================================

    pipeline = prediction_module.PredictionPipeline()

    missing_image = tmp_path / "missing_image.jpg"

    # ==========================================
    # EXPECT FILE NOT FOUND ERROR
    # ==========================================

    with pytest.raises(FileNotFoundError):

        pipeline.run_prediction(missing_image)
