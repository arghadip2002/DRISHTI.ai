
import pytest

import src.pipelines.training_pipeline as training_module


def test_training_pipeline_integration(monkeypatch):

    calls = []

    fake_split_dirs = {
        "train": "fake_train_dir",
        "validation": "fake_validation_dir",
        "test": "fake_test_dir"
    }

    fake_loaders = {
        "train": ["train_batch"],
        "validation": ["validation_batch"],
        "test": ["test_batch"]
    }

    fake_history = {
        "train_loss": [0.8, 0.4],
        "val_loss": [0.9, 0.5]
    }

    fake_training_result = {
        "history": fake_history,
        "best_model_path": "fake_best_model.pth"
    }

    # ==========================================
    # FAKE DATA INGESTION
    # ==========================================

    class FakeDataIngestion:

        def initiate_data_ingestion(self):

            calls.append("ingestion")

            return fake_split_dirs

    # ==========================================
    # FAKE DATA VALIDATION
    # ==========================================

    class FakeDataValidation:

        def initiate_data_validation(self, split_dirs):

            calls.append("validation")

            assert split_dirs == fake_split_dirs

            return True

    # ==========================================
    # FAKE DATA TRANSFORMATION
    # ==========================================

    class FakeDataTransformation:

        def initiate_data_transformation(self, split_dirs):

            calls.append("transformation")

            assert split_dirs == fake_split_dirs

            return fake_loaders

    # ==========================================
    # FAKE MODEL TRAINER
    # ==========================================

    class FakeModelTrainer:

        def __init__(self, model):

            calls.append("trainer_initialization")

            assert model == "fake_model"

        def initiate_model_training(self, train_loader, val_loader):

            calls.append("training")

            assert train_loader == fake_loaders["train"]

            assert val_loader == fake_loaders["validation"]

            return fake_training_result

    # ==========================================
    # FAKE EVALUATION PIPELINE
    # ==========================================

    class FakeEvaluationPipeline:

        def __init__(self, *args, **kwargs):
            pass

        def run_evaluation(self, test_loader):

            calls.append("evaluation")

            assert test_loader == fake_loaders["test"]

            return {"accuracy": 0.95}

    # ==========================================
    # FAKE MODEL CREATION
    # ==========================================

    def fake_create_detection_model(num_classes):

        calls.append("model_creation")

        assert num_classes == 4

        return "fake_model"

    # ==========================================
    # FAKE TRAINING CURVES
    # ==========================================

    def fake_save_training_curves(history):

        calls.append("training_curves")

        assert history == fake_history

    # ==========================================
    # APPLY MONKEYPATCH
    # ==========================================

    monkeypatch.setattr(
        training_module,
        "DataIngestion",
        FakeDataIngestion
    )

    monkeypatch.setattr(
        training_module,
        "DataValidation",
        FakeDataValidation
    )

    monkeypatch.setattr(
        training_module,
        "DataTransformation",
        FakeDataTransformation
    )

    monkeypatch.setattr(
        training_module,
        "ModelTrainer",
        FakeModelTrainer
    )

    monkeypatch.setattr(
        training_module,
        "EvaluationPipeline",
        FakeEvaluationPipeline
    )

    monkeypatch.setattr(
        training_module,
        "create_detection_model",
        fake_create_detection_model
    )

    monkeypatch.setattr(
        training_module,
        "save_training_curves",
        fake_save_training_curves
    )

    # ==========================================
    # EXECUTE PIPELINE
    # ==========================================

    pipeline = training_module.TrainingPipeline()

    pipeline.run_pipeline()

    # ==========================================
    # ASSERTIONS
    # ==========================================

    expected_calls = [
        "ingestion",
        "validation",
        "transformation",
        "model_creation",
        "trainer_initialization",
        "training",
        "training_curves",
        "evaluation"
    ]

    assert calls == expected_calls


# ==================================================
# VALIDATION FAILURE TEST
# ==================================================

def test_training_pipeline_validation_failure(monkeypatch):

    calls = []

    class FakeDataIngestion:

        def initiate_data_ingestion(self):

            calls.append("ingestion")

            return {"train": "fake"}

    class FakeDataValidation:

        def initiate_data_validation(self, split_dirs):

            calls.append("validation")

            return False

    monkeypatch.setattr(
        training_module,
        "DataIngestion",
        FakeDataIngestion
    )

    monkeypatch.setattr(
        training_module,
        "DataValidation",
        FakeDataValidation
    )

    pipeline = training_module.TrainingPipeline()

    pipeline.run_pipeline()

    assert calls == ["ingestion", "validation"]
