
import json
import pytest
import pandas as pd

from unittest.mock import Mock

from src.pipelines import evaluation_pipeline


# ==========================================
# FIXTURES
# ==========================================

@pytest.fixture
def dummy_metrics():

    return {
        "accuracy": 0.90,
        "precision": 0.88,
        "recall": 0.89,
        "f1_score": 0.885,

        "confusion_matrix": [
            [2, 0, 0, 0],
            [0, 2, 0, 0],
            [0, 0, 2, 0],
            [0, 0, 0, 2]
        ],

        "classification_report": {
            "glioma": {
                "precision": 0.90,
                "recall": 0.90,
                "f1-score": 0.90
            },
            "meningioma": {
                "precision": 0.88,
                "recall": 0.88,
                "f1-score": 0.88
            }
        },

        "predictions": pd.DataFrame({
            "actual_class": ["glioma", "meningioma"],
            "predicted_class": ["glioma", "meningioma"],
            "correct": [True, True],
            "confidence": [95.5, 92.3]
        })
    }


# ==========================================
# INITIALIZATION TEST
# ==========================================

def test_evaluation_pipeline_initialization(
    tmp_path,
    monkeypatch
):

    monkeypatch.setattr(
        evaluation_pipeline,
        "Path",
        lambda path: tmp_path / path
    )

    pipeline = evaluation_pipeline.EvaluationPipeline()

    assert pipeline.output_dir.exists()
    assert pipeline.plots_dir.exists()


# ==========================================
# SUCCESSFUL EVALUATION TEST
# ==========================================

def test_evaluation_pipeline_success(
    tmp_path,
    monkeypatch,
    dummy_metrics
):

    # --------------------------------------
    # PATCH DIRECTORIES
    # --------------------------------------

    output_dir = tmp_path / "evaluation"
    plots_dir = tmp_path / "plotting"
    model_path = tmp_path / "best_model.pth"

    monkeypatch.setattr(
        evaluation_pipeline,
        "Path",
        lambda path: (
            model_path if path == "artifacts/model_saved/best_model.pth"
            else output_dir if path == "artifacts/evaluation"
            else plots_dir
        )
    )

    # --------------------------------------
    # MOCK MODEL EVALUATION
    # --------------------------------------

    evaluator = Mock()

    evaluator.idx_to_class = {
        0: "glioma",
        1: "meningioma",
        2: "notumor",
        3: "pituitary"
    }

    evaluator.initiate_model_evaluation.return_value = dummy_metrics

    monkeypatch.setattr(
        evaluation_pipeline,
        "ModelEvaluation",
        lambda path: evaluator
    )

    # --------------------------------------
    # MOCK CONFUSION MATRIX SAVING
    # --------------------------------------

    confusion_matrix_mock = Mock()

    monkeypatch.setattr(
        evaluation_pipeline,
        "save_confusion_matrix",
        confusion_matrix_mock
    )

    # --------------------------------------
    # EXECUTE PIPELINE
    # --------------------------------------

    pipeline = evaluation_pipeline.EvaluationPipeline()

    dummy_loader = Mock()

    result = pipeline.run_evaluation(dummy_loader)

    # --------------------------------------
    # ASSERTIONS
    # --------------------------------------

    evaluator.initiate_model_evaluation.assert_called_once_with(
        dummy_loader
    )

    assert result == dummy_metrics

    # Check JSON files

    metrics_path = output_dir / "evaluation_metrics.json"
    report_path = output_dir / "classification_report.json"
    predictions_path = output_dir / "predictions.csv"

    assert metrics_path.exists()
    assert report_path.exists()
    assert predictions_path.exists()

    # Check metrics JSON

    with open(metrics_path, "r") as file:
        saved_metrics = json.load(file)

    assert saved_metrics["accuracy"] == 0.90
    assert saved_metrics["precision"] == 0.88
    assert saved_metrics["recall"] == 0.89
    assert saved_metrics["f1_score"] == 0.885

    # Check classification report

    with open(report_path, "r") as file:
        saved_report = json.load(file)

    assert saved_report == dummy_metrics["classification_report"]

    # Check predictions CSV

    saved_predictions = pd.read_csv(predictions_path)

    assert len(saved_predictions) == 2

    assert list(saved_predictions.columns) == [
        "actual_class",
        "predicted_class",
        "correct",
        "confidence"
    ]

    # Check confusion matrix function

    confusion_matrix_mock.assert_called_once()


# ==========================================
# EVALUATION FAILURE TEST
# ==========================================

def test_evaluation_pipeline_failure(
    tmp_path,
    monkeypatch
):

    evaluator = Mock()

    evaluator.initiate_model_evaluation.side_effect = (
        RuntimeError("Evaluation failed")
    )

    monkeypatch.setattr(
        evaluation_pipeline,
        "ModelEvaluation",
        lambda path: evaluator
    )

    pipeline = evaluation_pipeline.EvaluationPipeline()

    with pytest.raises(
        RuntimeError,
        match="Evaluation failed"
    ):

        pipeline.run_evaluation(Mock())

