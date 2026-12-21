
import pytest
import torch
import torch.nn as nn

from src.utils import save_checkpoint


# ==========================================
# FIXTURES
# ==========================================

@pytest.fixture
def dummy_model():

    return nn.Linear(4, 4)


@pytest.fixture
def dummy_optimizer(dummy_model):

    return torch.optim.Adam(
        dummy_model.parameters(),
        lr=0.001
    )


# ==========================================
# SAVE CHECKPOINT TESTS
# ==========================================

def test_save_checkpoint_creates_file(
    dummy_model,
    dummy_optimizer,
    tmp_path
):

    checkpoint_path = tmp_path / "model" / "best_model.pth"

    save_checkpoint(
        model=dummy_model,
        optimizer=dummy_optimizer,
        epoch=5,
        best_val_loss=0.25,
        checkpoint_path=checkpoint_path
    )

    assert checkpoint_path.exists()


def test_save_checkpoint_creates_directory(
    dummy_model,
    dummy_optimizer,
    tmp_path
):

    checkpoint_path = (
        tmp_path / "new_folder" / "nested" / "model.pth"
    )

    save_checkpoint(
        dummy_model,
        dummy_optimizer,
        epoch=3,
        best_val_loss=0.35,
        checkpoint_path=checkpoint_path
    )

    assert checkpoint_path.parent.exists()
    assert checkpoint_path.exists()


def test_save_checkpoint_contents(
    dummy_model,
    dummy_optimizer,
    tmp_path
):

    checkpoint_path = tmp_path / "checkpoint.pth"

    save_checkpoint(
        dummy_model,
        dummy_optimizer,
        epoch=10,
        best_val_loss=0.15,
        checkpoint_path=checkpoint_path
    )

    checkpoint = torch.load(
        checkpoint_path,
        weights_only=True
    )

    assert checkpoint["epoch"] == 10

    assert checkpoint["best_val_loss"] == 0.15

    assert "model_state_dict" in checkpoint

    assert "optimizer_state_dict" in checkpoint

    for key, value in dummy_model.state_dict().items():

        assert torch.equal(
            checkpoint["model_state_dict"][key],
            value
        )
