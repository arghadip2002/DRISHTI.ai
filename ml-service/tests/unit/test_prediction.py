
import pytest
import torch
import torch.nn as nn

from PIL import Image

from src.components import model_predictor


# ==========================================
# DUMMY MODEL
# ==========================================

class DummyPredictionModel(nn.Module):

    def __init__(self):

        super().__init__()

        self.input_shape = None
        self.grad_enabled = None

    def forward(self, inputs):

        self.input_shape = inputs.shape

        self.grad_enabled = torch.is_grad_enabled()

        batch_size = inputs.shape[0]

        logits = torch.tensor(
            [[1.0, 2.0, 5.0, 0.5]],
            device=inputs.device
        )

        return logits.repeat(batch_size, 1)


# ==========================================
# FIXTURES
# ==========================================

@pytest.fixture
def class_mapping():

    return {
        0: "glioma",
        1: "meningioma",
        2: "pituitary",
        3: "notumor"
    }


@pytest.fixture
def dummy_model():

    return DummyPredictionModel()


@pytest.fixture
def predictor(
    dummy_model,
    class_mapping,
    monkeypatch
):

    monkeypatch.setattr(
        model_predictor,
        "load_trained_model",
        lambda path: (
            dummy_model,
            torch.device("cpu"),
            class_mapping
        )
    )

    return model_predictor.ModelPredictor(
        "dummy_model.pth"
    )


@pytest.fixture
def sample_image(tmp_path):

    image_path = tmp_path / "sample.png"

    image = Image.new(
        "RGB",
        (128, 128),
        color=(100, 150, 200)
    )

    image.save(image_path)

    return image_path


# ==========================================
# TEST MODEL INITIALIZATION
# ==========================================

def test_predictor_initialization(predictor):

    assert isinstance(
        predictor.model,
        nn.Module
    )

    assert predictor.device == torch.device("cpu")

    assert isinstance(
        predictor.idx_to_class,
        dict
    )

    assert predictor.idx_to_class[2] == "pituitary"


# ==========================================
# TEST PREDICTION
# ==========================================

def test_predict_returns_dictionary(
    predictor,
    sample_image
):

    result = predictor.predict(sample_image)

    assert isinstance(result, dict)

    expected_keys = {
        "image_path",
        "predicted_class",
        "confidence",
        "class_probabilities"
    }

    assert set(result.keys()) == expected_keys


def test_correct_predicted_class(
    predictor,
    sample_image
):

    result = predictor.predict(sample_image)

    assert result["predicted_class"] == "pituitary"


def test_prediction_confidence(
    predictor,
    sample_image
):

    result = predictor.predict(sample_image)

    assert isinstance(
        result["confidence"],
        float
    )

    assert 0 <= result["confidence"] <= 100


# ==========================================
# TEST CLASS PROBABILITIES
# ==========================================

def test_class_probabilities(
    predictor,
    sample_image
):

    result = predictor.predict(sample_image)

    probabilities = result["class_probabilities"]

    assert set(probabilities.keys()) == {
        "glioma",
        "meningioma",
        "pituitary",
        "notumor"
    }

    assert len(probabilities) == 4

    assert all(
        0 <= probability <= 100
        for probability in probabilities.values()
    )

    assert sum(probabilities.values()) == pytest.approx(
        100.0,
        abs=0.001
    )


def test_predicted_class_has_highest_probability(
    predictor,
    sample_image
):

    result = predictor.predict(sample_image)

    probabilities = result["class_probabilities"]

    highest_class = max(
        probabilities,
        key=probabilities.get
    )

    assert highest_class == result["predicted_class"]


# ==========================================
# TEST IMAGE PREPROCESSING
# ==========================================

def test_image_is_resized_and_batched(
    predictor,
    sample_image
):

    predictor.predict(sample_image)

    assert predictor.model.input_shape == (
        1, 3, 224, 224
    )


def test_grayscale_image_prediction(
    predictor,
    tmp_path
):

    image_path = tmp_path / "grayscale.png"

    image = Image.new(
        "L",
        (128, 128),
        color=120
    )

    image.save(image_path)

    result = predictor.predict(image_path)

    assert result["predicted_class"] == "pituitary"

    assert predictor.model.input_shape == (
        1, 3, 224, 224
    )


# ==========================================
# TEST INFERENCE MODE
# ==========================================

def test_prediction_uses_inference_mode(
    predictor,
    sample_image
):

    predictor.predict(sample_image)

    assert predictor.model.grad_enabled is False


# ==========================================
# TEST IMAGE PATH
# ==========================================

def test_prediction_returns_image_path(
    predictor,
    sample_image
):

    result = predictor.predict(sample_image)

    assert result["image_path"] == str(sample_image)
