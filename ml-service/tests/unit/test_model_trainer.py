
import pytest
import torch
import torch.nn as nn

from torch.utils.data import DataLoader, TensorDataset

from src.components import model_trainer


# ==========================================
# FIXTURES
# ==========================================

@pytest.fixture
def dummy_model():

    return nn.Sequential(
        nn.Flatten(),
        nn.Linear(4, 4)
    )


@pytest.fixture
def dummy_loader():

    inputs = torch.randn(8, 1, 2, 2)

    targets = torch.tensor([
        0, 1, 2, 3,
        0, 1, 2, 3
    ])

    dataset = TensorDataset(inputs, targets)

    return DataLoader(
        dataset,
        batch_size=4,
        shuffle=False
    )


@pytest.fixture
def trainer(dummy_model):

    return model_trainer.ModelTrainer(dummy_model)


# ==========================================
# TEST MODEL INITIALIZATION
# ==========================================

def test_model_trainer_initialization(trainer):

    assert isinstance(trainer.model, nn.Module)

    assert trainer.device in [
        torch.device("cpu"),
        torch.device("cuda:0")
    ]

    assert isinstance(
        trainer.criterion,
        nn.CrossEntropyLoss
    )

    assert isinstance(
        trainer.optimizer,
        torch.optim.Adam
    )


# ==========================================
# TEST TRAIN ONE EPOCH
# ==========================================

def test_train_one_epoch(trainer, dummy_loader):

    loss, accuracy = trainer.train_one_epoch(
        dummy_loader
    )

    assert isinstance(loss, float)
    assert isinstance(accuracy, float)

    assert loss >= 0
    assert 0 <= accuracy <= 1

    assert trainer.model.training is True


def test_training_updates_model_parameters(
    trainer,
    dummy_loader
):

    before_training = [
        parameter.detach().clone()
        for parameter in trainer.model.parameters()
    ]

    trainer.train_one_epoch(dummy_loader)

    after_training = list(
        trainer.model.parameters()
    )

    updated = any(
        not torch.equal(before, after.detach())
        for before, after in zip(
            before_training,
            after_training
        )
    )

    assert updated


# ==========================================
# TEST VALIDATION ONE EPOCH
# ==========================================

def test_validate_one_epoch(trainer, dummy_loader):

    loss, accuracy = trainer.validate_one_epoch(
        dummy_loader
    )

    assert isinstance(loss, float)
    assert isinstance(accuracy, float)

    assert loss >= 0
    assert 0 <= accuracy <= 1

    assert trainer.model.training is False


def test_validation_does_not_update_parameters(
    trainer,
    dummy_loader
):

    before_validation = [
        parameter.detach().clone()
        for parameter in trainer.model.parameters()
    ]

    trainer.validate_one_epoch(dummy_loader)

    after_validation = list(
        trainer.model.parameters()
    )

    for before, after in zip(
        before_validation,
        after_validation
    ):

        assert torch.equal(before, after)


# ==========================================
# TEST COMPLETE MODEL TRAINING
# ==========================================

def test_initiate_model_training(
    trainer,
    dummy_loader,
    tmp_path,
    monkeypatch
):

    # Reduce epochs to make testing faster
    monkeypatch.setattr(
        model_trainer,
        "NUM_EPOCHS",
        2
    )

    # Use temporary model directory
    monkeypatch.setattr(
        model_trainer,
        "MODEL_PATH",
        tmp_path
    )

    saved_checkpoints = []

    def mock_save_checkpoint(
        model,
        optimizer,
        epoch,
        loss,
        path
    ):

        saved_checkpoints.append({
            "epoch": epoch,
            "loss": loss,
            "path": path
        })

    monkeypatch.setattr(
        model_trainer,
        "save_checkpoint",
        mock_save_checkpoint
    )

    result = trainer.initiate_model_training(
        dummy_loader,
        dummy_loader
    )

    assert "history" in result
    assert "best_model_path" in result

    history = result["history"]

    assert len(history["train_loss"]) == 2
    assert len(history["train_accuracy"]) == 2

    assert len(history["validation_loss"]) == 2
    assert len(history["validation_accuracy"]) == 2

    assert result["best_model_path"].name == "best_model.pth"

    assert result["best_model_path"].parent == tmp_path

    assert len(saved_checkpoints) == 4

    assert (
        tmp_path / "last_model.pth"
    ) == saved_checkpoints[-1]["path"]


def test_best_checkpoint_saved_only_on_improvement(
    trainer,
    dummy_loader,
    tmp_path,
    monkeypatch
):

    monkeypatch.setattr(
        model_trainer,
        "NUM_EPOCHS",
        3
    )

    monkeypatch.setattr(
        model_trainer,
        "MODEL_PATH",
        tmp_path
    )

    # Simulate validation losses:
    # Epoch 1: 0.8
    # Epoch 2: 0.9
    # Epoch 3: 0.5

    validation_losses = iter([
        (0.8, 0.7),
        (0.9, 0.6),
        (0.5, 0.8)
    ])

    monkeypatch.setattr(
        trainer,
        "train_one_epoch",
        lambda loader: (0.6, 0.8)
    )

    monkeypatch.setattr(
        trainer,
        "validate_one_epoch",
        lambda loader: next(validation_losses)
    )

    saved_checkpoints = []

    def mock_save_checkpoint(
        model,
        optimizer,
        epoch,
        loss,
        path
    ):

        saved_checkpoints.append(
            (epoch, loss, path.name)
        )

    monkeypatch.setattr(
        model_trainer,
        "save_checkpoint",
        mock_save_checkpoint
    )

    trainer.initiate_model_training(
        dummy_loader,
        dummy_loader
    )

    best_saves = [
        item for item in saved_checkpoints
        if item[2] == "best_model.pth"
    ]

    last_saves = [
        item for item in saved_checkpoints
        if item[2] == "last_model.pth"
    ]

    assert [item[0] for item in best_saves] == [1, 3]

    assert len(last_saves) == 3

    assert best_saves[-1][1] == 0.5
