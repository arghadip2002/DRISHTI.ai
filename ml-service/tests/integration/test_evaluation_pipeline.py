
import json
import numpy as np
import pandas as pd

from pathlib import Path

import src.pipelines.evaluation_pipeline as evaluation_module


def test_evaluation_pipeline_integration(tmp_path, monkeypatch):

    # ==========================================
    # USE TEMPORARY WORKING DIRECTORY
    # ==========================================

    monkeypatch.chdir(tmp_path)

    # ==========================================
    # FAKE EVALUATION RESULTS
    # ==========================================

    predictions = pd.DataFrame({
        "image": ["img1.jpg", "img2.jpg", "img3.jpg"],
        "actual": ["glioma", "meningioma", "notumor"],
        "predicted": ["glioma", "meningioma", "notumor"]
    })

    fake_metrics = {

        "accuracy": 0.95,
        "precision": 0.94,
        "recall": 0.93,
        "f1_score": 0.935,

        "classification_report": {

            "glioma": {
                "precision": 0.95,
                "recall": 0.94,
                "f1-score": 0.945
            },

            "meningioma": {
                "precision": 0.93,
                "recall": 0.92,
                "f1-score": 0.925
            },

            "notumor": {
                "precision": 0.96,
                "recall": 0.95,
                "f1-score": 0.955
            },

            "accuracy": 0.95
        },

        "predictions": predictions,

        "confusion_matrix": np.array([
            [10, 0, 0, 0],
            [0, 9, 1, 0],
            [0, 0, 10, 0],
            [0, 0, 0, 10]
        ])
    }

    # ==========================================
    # FAKE MODEL EVALUATION
    # ==========================================

    class FakeModelEvaluation:

        def __init__(self, model_path):

            self.model_path = model_path

            self.idx_to_class = {
                0: "glioma",
                1: "meningioma",
                2: "notumor",
                3: "pituitary"
            }

        def initiate_model_evaluation(self, test_loader):

            assert test_loader == ["fake_test_data"]

            return fake_metrics

    # ==========================================
    # FAKE CONFUSION MATRIX SAVER
    # ==========================================

    def fake_save_confusion_matrix(
        matrix,
        class_names,
        save_path
    ):

        assert matrix.shape == (4, 4)

        assert len(class_names) == 4

        save_path = Path(save_path)

        save_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        save_path.write_text("Fake confusion matrix")

    # ==========================================
    # APPLY MONKEYPATCH
    # ==========================================

    monkeypatch.setattr(
        evaluation_module,
        "ModelEvaluation",
        FakeModelEvaluation
    )

    monkeypatch.setattr(
        evaluation_module,
        "save_confusion_matrix",
        fake_save_confusion_matrix
    )

    # ==========================================
    # EXECUTE EVALUATION PIPELINE
    # ==========================================

    pipeline = evaluation_module.EvaluationPipeline()

    result = pipeline.run_evaluation(
        test_loader=["fake_test_data"]
    )

    # ==========================================
    # ASSERT RETURNED METRICS
    # ==========================================

    assert result["accuracy"] == 0.95

    assert result["precision"] == 0.94

    assert result["recall"] == 0.93

    assert result["f1_score"] == 0.935

    # ==========================================
    # VERIFY OUTPUT DIRECTORIES
    # ==========================================

    output_dir = (
        tmp_path / "artifacts" / "evaluation"
    )

    plots_dir = (
        tmp_path / "artifacts" / "plotting"
    )

    assert output_dir.exists()

    assert plots_dir.exists()

    # ==========================================
    # VERIFY METRICS JSON
    # ==========================================

    metrics_path = (
        output_dir / "evaluation_metrics.json"
    )

    assert metrics_path.exists()

    with open(metrics_path, "r") as file:

        saved_metrics = json.load(file)

    assert saved_metrics["accuracy"] == 0.95

    assert saved_metrics["precision"] == 0.94

    assert saved_metrics["recall"] == 0.93

    assert saved_metrics["f1_score"] == 0.935

    # ==========================================
    # VERIFY CLASSIFICATION REPORT
    # ==========================================

    report_path = (
        output_dir / "classification_report.json"
    )

    assert report_path.exists()

    with open(report_path, "r") as file:

        saved_report = json.load(file)

    assert "glioma" in saved_report

    assert "meningioma" in saved_report

    assert saved_report["glioma"]["precision"] == 0.95

    # ==========================================
    # VERIFY PREDICTIONS CSV
    # ==========================================

    predictions_path = (
        output_dir / "predictions.csv"
    )

    assert predictions_path.exists()

    saved_predictions = pd.read_csv(
        predictions_path
    )

    assert len(saved_predictions) == 3

    assert "actual" in saved_predictions.columns

    assert "predicted" in saved_predictions.columns

    # ==========================================
    # VERIFY CONFUSION MATRIX
    # ==========================================

    confusion_matrix_path = (
        plots_dir / "confusion_matrix.png"
    )

    assert confusion_matrix_path.exists()
