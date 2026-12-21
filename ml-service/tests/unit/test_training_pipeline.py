
import pytest
from unittest.mock import Mock

from src.pipelines import training_pipeline


# ==========================================
# SUCCESSFUL PIPELINE TEST
# ==========================================

def test_training_pipeline_success(monkeypatch):

    # --------------------------------------
    # DUMMY OBJECTS
    # --------------------------------------

    dummy_model = Mock()

    dummy_train_loader = Mock()
    dummy_val_loader = Mock()
    dummy_test_loader = Mock()

    # --------------------------------------
    # MOCK DATA INGESTION
    # --------------------------------------

    ingestion = Mock()

    ingestion.initiate_data_ingestion.return_value = {
        "train": "train_dir",
        "validation": "validation_dir",
        "test": "test_dir"
    }

    # --------------------------------------
    # MOCK DATA VALIDATION
    # --------------------------------------

    validation = Mock()

    validation.initiate_data_validation.return_value = True

    # --------------------------------------
    # MOCK DATA TRANSFORMATION
    # --------------------------------------

    transformation = Mock()

    transformation.initiate_data_transformation.return_value = {
        "train": dummy_train_loader,
        "validation": dummy_val_loader,
        "test": dummy_test_loader
    }

    # --------------------------------------
    # MOCK MODEL TRAINING
    # --------------------------------------

    trainer = Mock()

    training_result = {
        "history": {
            "train_loss": [0.8],
            "validation_loss": [0.6],
            "train_accuracy": [0.7],
            "validation_accuracy": [0.8]
        },
        "best_model_path": "dummy_model.pth"
    }

    trainer.initiate_model_training.return_value = training_result

    # --------------------------------------
    # MOCK EVALUATION PIPELINE
    # --------------------------------------

    evaluator = Mock()

    evaluator.run_evaluation.return_value = {
        "accuracy": 0.9
    }

    # --------------------------------------
    # MOCK COMPONENTS
    # --------------------------------------

    monkeypatch.setattr(
        training_pipeline,
        "DataIngestion",
        lambda: ingestion
    )

    monkeypatch.setattr(
        training_pipeline,
        "DataValidation",
        lambda: validation
    )

    monkeypatch.setattr(
        training_pipeline,
        "DataTransformation",
        lambda: transformation
    )

    model_factory = Mock(return_value=dummy_model)

    monkeypatch.setattr(
        training_pipeline,
        "create_detection_model",
        model_factory
    )

    monkeypatch.setattr(
        training_pipeline,
        "ModelTrainer",
        lambda model: trainer
    )

    save_curves_mock = Mock()

    monkeypatch.setattr(
        training_pipeline,
        "save_training_curves",
        save_curves_mock
    )

    monkeypatch.setattr(
        training_pipeline,
        "EvaluationPipeline",
        lambda: evaluator
    )

    # --------------------------------------
    # EXECUTE PIPELINE
    # --------------------------------------

    pipeline = training_pipeline.TrainingPipeline()

    result = pipeline.run_pipeline()

    # --------------------------------------
    # ASSERTIONS
    # --------------------------------------

    ingestion.initiate_data_ingestion.assert_called_once()

    validation.initiate_data_validation.assert_called_once_with(
        ingestion.initiate_data_ingestion.return_value
    )

    transformation.initiate_data_transformation.assert_called_once_with(
        ingestion.initiate_data_ingestion.return_value
    )

    model_factory.assert_called_once_with(num_classes=4)

    trainer.initiate_model_training.assert_called_once_with(
        dummy_train_loader,
        dummy_val_loader
    )

    save_curves_mock.assert_called_once_with(
        training_result["history"]
    )

    evaluator.run_evaluation.assert_called_once_with(
        dummy_test_loader
    )

    assert result is None


# ==========================================
# VALIDATION FAILURE TEST
# ==========================================

def test_training_pipeline_validation_failure(monkeypatch):

    # --------------------------------------
    # MOCK DATA INGESTION
    # --------------------------------------

    ingestion = Mock()

    split_dirs = {
        "train": "train_dir",
        "validation": "validation_dir",
        "test": "test_dir"
    }

    ingestion.initiate_data_ingestion.return_value = split_dirs

    # --------------------------------------
    # MOCK DATA VALIDATION
    # --------------------------------------

    validation = Mock()

    validation.initiate_data_validation.return_value = False

    # --------------------------------------
    # MOCK REMAINING COMPONENTS
    # --------------------------------------

    transformation = Mock()
    trainer = Mock()
    evaluator = Mock()

    # --------------------------------------
    # PATCH COMPONENTS
    # --------------------------------------

    monkeypatch.setattr(
        training_pipeline,
        "DataIngestion",
        lambda: ingestion
    )

    monkeypatch.setattr(
        training_pipeline,
        "DataValidation",
        lambda: validation
    )

    monkeypatch.setattr(
        training_pipeline,
        "DataTransformation",
        lambda: transformation
    )

    monkeypatch.setattr(
        training_pipeline,
        "ModelTrainer",
        lambda model: trainer
    )

    monkeypatch.setattr(
        training_pipeline,
        "EvaluationPipeline",
        lambda: evaluator
    )

    # --------------------------------------
    # EXECUTE PIPELINE
    # --------------------------------------

    pipeline = training_pipeline.TrainingPipeline()

    result = pipeline.run_pipeline()

    # --------------------------------------
    # ASSERTIONS
    # --------------------------------------

    ingestion.initiate_data_ingestion.assert_called_once()

    validation.initiate_data_validation.assert_called_once_with(
        split_dirs
    )

    transformation.initiate_data_transformation.assert_not_called()

    trainer.initiate_model_training.assert_not_called()

    evaluator.run_evaluation.assert_not_called()

    assert result is None
