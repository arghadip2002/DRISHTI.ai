
import torch
import numpy as np
import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

from src.utils import load_trained_model
from src.logger import logging


class ModelEvaluation:

    def __init__(self, model_path):

        self.model, self.device, self.idx_to_class = (
            load_trained_model(model_path)
        )

    def initiate_model_evaluation(self, test_loader):

        logging.info("Starting Model Evaluation")

        self.model.eval()

        all_predictions = []
        all_labels = []
        all_probabilities = []

        with torch.inference_mode():

            for images, labels in test_loader:

                images = images.to(self.device)

                outputs = self.model(images)

                probabilities = torch.softmax(
                    outputs, dim=1
                )

                predictions = torch.argmax(
                    probabilities, dim=1
                )

                all_predictions.extend(
                    predictions.cpu().numpy()
                )

                all_labels.extend(
                    labels.numpy()
                )

                all_probabilities.extend(
                    probabilities.cpu().numpy()
                )

        all_predictions = np.array(all_predictions)
        all_labels = np.array(all_labels)
        all_probabilities = np.array(all_probabilities)

        # ====================================
        # CLASSIFICATION METRICS
        # ====================================

        accuracy = accuracy_score(
            all_labels, all_predictions
        )

        precision = precision_score(
            all_labels,
            all_predictions,
            average="weighted",
            zero_division=0
        )

        recall = recall_score(
            all_labels,
            all_predictions,
            average="weighted",
            zero_division=0
        )

        f1 = f1_score(
            all_labels,
            all_predictions,
            average="weighted",
            zero_division=0
        )

        # ====================================
        # CONFUSION MATRIX
        # ====================================

        class_ids = sorted(self.idx_to_class.keys())

        class_names = [
            self.idx_to_class[idx]
            for idx in class_ids
        ]

        cm = confusion_matrix(
            all_labels,
            all_predictions,
            labels=class_ids
        )

        # ====================================
        # CLASSIFICATION REPORT
        # ====================================

        report = classification_report(
            all_labels,
            all_predictions,
            labels=class_ids,
            target_names=class_names,
            output_dict=True,
            zero_division=0
        )

        # ====================================
        # INDIVIDUAL PREDICTIONS
        # ====================================

        prediction_df = pd.DataFrame({

            "actual_class": [
                self.idx_to_class[int(idx)]
                for idx in all_labels
            ],

            "predicted_class": [
                self.idx_to_class[int(idx)]
                for idx in all_predictions
            ],

            "correct": (
                all_labels == all_predictions
            ),

            "confidence": np.max(
                all_probabilities, axis=1
            ) * 100

        })

        evaluation_metrics = {

            "accuracy": float(accuracy),

            "precision": float(precision),

            "recall": float(recall),

            "f1_score": float(f1),

            "confusion_matrix": cm,

            "classification_report": report,

            "predictions": prediction_df

        }

        logging.info("Model Evaluation Completed")

        return evaluation_metrics
