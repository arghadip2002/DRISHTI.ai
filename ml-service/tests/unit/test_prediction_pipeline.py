
import pytest

from pathlib import Path
from unittest.mock import Mock

from src.pipelines import prediction_pipeline


# ==========================================
# FIXTURES
# ==========================================

@pytest.fixture
def dummy_prediction():

    return {
        "predicted_class": "glioma",
        "confidence": 95.5,
        "class_probabilities": {
            "glioma": 95.5,
            "meningioma": 2.0,
            "notumor": 1.5,
            "pituitary": 1.0
        }
    }


# ==========================================
# INITIALIZATION TEST
# ==========================================

def test_prediction_pipeline_initialization(monkeypatch):

    predictor = Mock()

    model_predictor_mock = Mock(return_value=predictor)

    monkeypatch.setattr(
        prediction_pipeline,
        "ModelPredictor",
        model_predictor_mock
    )

    pipeline = prediction_pipeline.PredictionPipeline()

    assert pipeline.model_path == Path(
        "artifacts/model_saved/best_model.pth"
    )

    model_predictor_mock.assert_called_once_with(
        pipeline.model_path
    )


# ==========================================
# SUCCESSFUL PREDICTION TEST
# ==========================================

def test_prediction_pipeline_success(
    tmp_path,
    monkeypatch,
    dummy_prediction
):

    # --------------------------------------
    # CREATE DUMMY IMAGE
    # --------------------------------------

    image_path = tmp_path / "test_image.jpg"

    image_path.touch()

    # --------------------------------------
    # MOCK MODEL PREDICTOR
    # --------------------------------------

    predictor = Mock()

    predictor.predict.return_value = dummy_prediction

    monkeypatch.setattr(
        prediction_pipeline,
        "ModelPredictor",
        lambda path: predictor
    )

    # --------------------------------------
    # INITIALIZE PIPELINE
    # --------------------------------------

    pipeline = prediction_pipeline.PredictionPipeline()

    # --------------------------------------
    # EXECUTE PREDICTION
    # --------------------------------------

    result = pipeline.run_prediction(image_path)

    # --------------------------------------
    # ASSERTIONS
    # --------------------------------------

    predictor.predict.assert_called_once_with(
        image_path
    )

    assert result == dummy_prediction

    assert result["predicted_class"] == "glioma"

    assert result["confidence"] == 95.5


# ==========================================
# MISSING IMAGE TEST
# ==========================================

def test_prediction_pipeline_missing_image(
    monkeypatch,
    tmp_path
):

    predictor = Mock()

    monkeypatch.setattr(
        prediction_pipeline,
        "ModelPredictor",
        lambda path: predictor
    )

    pipeline = prediction_pipeline.PredictionPipeline()

    image_path = tmp_path / "missing_image.jpg"

    with pytest.raises(
        FileNotFoundError,
        match="Input image not found"
    ):

        pipeline.run_prediction(image_path)

    predictor.predict.assert_not_called()


# ==========================================
# PREDICTION FAILURE TEST
# ==========================================

def test_prediction_pipeline_failure(
    tmp_path,
    monkeypatch
):

    image_path = tmp_path / "test_image.jpg"

    image_path.touch()

    predictor = Mock()

    predictor.predict.side_effect = RuntimeError(
        "Prediction failed"
    )

    monkeypatch.setattr(
        prediction_pipeline,
        "ModelPredictor",
        lambda path: predictor
    )

    pipeline = prediction_pipeline.PredictionPipeline()

    with pytest.raises(
        RuntimeError,
        match="Prediction failed"
    ):

        pipeline.run_prediction(image_path)

    predictor.predict.assert_called_once_with(
        image_path
    )
