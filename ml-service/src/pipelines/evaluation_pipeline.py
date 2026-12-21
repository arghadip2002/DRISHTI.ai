
import json
import numpy as np

from pathlib import Path

from src.components.model_evaluation import ModelEvaluation
from src.utils import save_confusion_matrix
from src.logger import logging


class EvaluationPipeline:

    def __init__(self):

        self.model_path = Path(
            "artifacts/model_saved/best_model.pth"
        )

        self.output_dir = Path(
            "artifacts/evaluation"
        )

        self.plots_dir = Path(
            "artifacts/plotting"
        )

        self.output_dir.mkdir(
            parents=True, exist_ok=True
        )

        self.plots_dir.mkdir(
            parents=True, exist_ok=True
        )

    def run_evaluation(self, test_loader):

        logging.info("Starting Evaluation Pipeline")

        evaluator = ModelEvaluation(
            self.model_path
        )

        metrics = evaluator.initiate_model_evaluation(
            test_loader
        )

        # ====================================
        # SAVE EVALUATION METRICS
        # ====================================

        summary = {

            "accuracy": metrics["accuracy"],

            "precision": metrics["precision"],

            "recall": metrics["recall"],

            "f1_score": metrics["f1_score"]

        }

        metrics_path = (
            self.output_dir / "evaluation_metrics.json"
        )

        with open(metrics_path, "w") as file:

            json.dump(summary, file, indent=4)

        # ====================================
        # SAVE CLASSIFICATION REPORT
        # ====================================

        report_path = (
            self.output_dir / "classification_report.json"
        )

        with open(report_path, "w") as file:

            json.dump(
                metrics["classification_report"],
                file,
                indent=4
            )

        # ====================================
        # SAVE PREDICTIONS CSV
        # ====================================

        predictions_path = (
            self.output_dir / "predictions.csv"
        )

        metrics["predictions"].to_csv(
            predictions_path,
            index=False
        )

        # ====================================
        # SAVE CONFUSION MATRIX
        # ====================================

        class_names = list(
            evaluator.idx_to_class.values()
        )

        save_confusion_matrix(
            metrics["confusion_matrix"],
            class_names,
            self.plots_dir / "confusion_matrix.png"
        )

        logging.info("Evaluation Pipeline Completed")

        print("\n========== MODEL EVALUATION ==========")

        print(f"Accuracy  : {metrics['accuracy']:.4f}")
        print(f"Precision : {metrics['precision']:.4f}")
        print(f"Recall    : {metrics['recall']:.4f}")
        print(f"F1 Score  : {metrics['f1_score']:.4f}")

        print("\nClassification Report:")

        for class_name, values in (
            metrics["classification_report"].items()
        ):

            if isinstance(values, dict):

                print(
                    f"{class_name}: "
                    f"Precision={values.get('precision', 0):.4f}, "
                    f"Recall={values.get('recall', 0):.4f}, "
                    f"F1={values.get('f1-score', 0):.4f}"
                )

        print("\nEvaluation Pipeline Executed Successfully")

        return metrics
