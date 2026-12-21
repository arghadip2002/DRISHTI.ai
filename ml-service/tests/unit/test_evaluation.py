
import pytest
import torch
import torch.nn as nn

import numpy as np
import pandas as pd

from torch.utils.data import DataLoader, TensorDataset

from src.components import model_evaluation


# ==========================================
# DUMMY MODEL
# ==========================================

class DummyEvaluationModel(nn.Module):

    def __init__(self):

        super().__init__()

        self.prediction_ids = torch.tensor([
            0, 1, 2, 3
        ])

        self.grad_enabled = None

    def forward(self, inputs):

        self.grad_enabled = torch.is_grad_enabled()

        predictions = self.prediction_ids[
            inputs[:, 0].long()
        ]

        logits = torch.full(
            (len(inputs), 4),
            -10.0,
            device=inputs.device
        )

        logits.scatter_(
            1,
            predictions.unsqueeze(1),
            10.0
        )

        return logits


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

    return DummyEvaluationModel()


@pytest.fixture
def dummy_loader():

    inputs = torch.tensor([
        [0.0],
        [1.0],
        [2.0],
        [3.0]
    ])

    targets = torch.tensor([
        0, 2, 2, 1
    ])

    dataset = TensorDataset(
        inputs,
        targets
    )

    return DataLoader(
        dataset,
        batch_size=2,
        shuffle=False
    )


@pytest.fixture
def evaluator(
    dummy_model,
    class_mapping,
    monkeypatch
):

    monkeypatch.setattr(
        model_evaluation,
        "load_trained_model",
        lambda path: (
            dummy_model,
            torch.device("cpu"),
            class_mapping
        )
    )

    return model_evaluation.ModelEvaluation(
        "dummy_model.pth"
    )


# ==========================================
# TEST MODEL INITIALIZATION
# ==========================================

def test_model_evaluation_initialization(evaluator):

    assert isinstance(
        evaluator.model,
        nn.Module
    )

    assert evaluator.device == torch.device("cpu")

    assert evaluator.idx_to_class[0] == "glioma"


# ==========================================
# TEST MODEL EVALUATION
# ==========================================

def test_initiate_model_evaluation(
    evaluator,
    dummy_loader
):

    result = evaluator.initiate_model_evaluation(
        dummy_loader
    )

    assert isinstance(result, dict)

    expected_keys = {
        "accuracy",
        "precision",
        "recall",
        "f1_score",
        "confusion_matrix",
        "classification_report",
        "predictions"
    }

    assert set(result.keys()) == expected_keys


# ==========================================
# TEST CLASSIFICATION METRICS
# ==========================================

def test_evaluation_metrics(
    evaluator,
    dummy_loader
):

    result = evaluator.initiate_model_evaluation(
        dummy_loader
    )

    # Two correct predictions out of four
    assert result["accuracy"] == pytest.approx(0.5)
    assert result["precision"] == pytest.approx(0.75)
    assert result["recall"] == pytest.approx(0.5)
    assert result["f1_score"] == pytest.approx(0.5833333)

# ==========================================
# TEST CONFUSION MATRIX
# ==========================================

def test_confusion_matrix(
    evaluator,
    dummy_loader
):

    result = evaluator.initiate_model_evaluation(
        dummy_loader
    )

    cm = result["confusion_matrix"]

    expected_cm = np.array([
        [1, 0, 0, 0],
        [0, 0, 0, 1],
        [0, 1, 1, 0],
        [0, 0, 0, 0]
    ])

    np.testing.assert_array_equal(
        cm,
        expected_cm
    )


# ==========================================
# TEST CLASSIFICATION REPORT
# ==========================================

def test_classification_report(
    evaluator,
    dummy_loader
):

    result = evaluator.initiate_model_evaluation(
        dummy_loader
    )

    report = result["classification_report"]

    assert isinstance(report, dict)

    for class_name in [
        "glioma",
        "meningioma",
        "pituitary",
        "notumor"
    ]:

        assert class_name in report

        assert "precision" in report[class_name]
        assert "recall" in report[class_name]
        assert "f1-score" in report[class_name]
        assert "support" in report[class_name]


# ==========================================
# TEST PREDICTION DATAFRAME
# ==========================================

def test_prediction_dataframe(
    evaluator,
    dummy_loader
):

    result = evaluator.initiate_model_evaluation(
        dummy_loader
    )

    predictions = result["predictions"]

    assert isinstance(
        predictions,
        pd.DataFrame
    )

    expected_columns = [
        "actual_class",
        "predicted_class",
        "correct",
        "confidence"
    ]

    assert list(predictions.columns) == expected_columns

    assert len(predictions) == 4

    assert predictions["correct"].tolist() == [
        True, False, True, False
    ]


# ==========================================
# TEST CONFIDENCE VALUES
# ==========================================

def test_prediction_confidence(
    evaluator,
    dummy_loader
):

    result = evaluator.initiate_model_evaluation(
        dummy_loader
    )

    confidence = result["predictions"]["confidence"]

    assert len(confidence) == 4

    assert all(
        0 <= value <= 100
        for value in confidence
    )


# ==========================================
# TEST MODEL EVALUATION MODE
# ==========================================

def test_model_is_in_evaluation_mode(
    evaluator,
    dummy_loader
):

    evaluator.initiate_model_evaluation(
        dummy_loader
    )

    assert evaluator.model.training is False


# ==========================================
# TEST INFERENCE MODE
# ==========================================

def test_evaluation_runs_without_gradients(
    evaluator,
    dummy_loader
):

    evaluator.initiate_model_evaluation(
        dummy_loader
    )

    assert evaluator.model.grad_enabled is False
