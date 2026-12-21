
import pytest
import torch.nn as nn
import torch

from src.models.classification_model import (
    DeeperDetectionModel,
    create_detection_model
)


def test_model_initialization():

    model = DeeperDetectionModel()

    assert isinstance(model, nn.Module)


def test_model_output_classes():

    model = DeeperDetectionModel(num_classes=4)

    assert model.fc.out_features == 4
    assert model.fc.in_features == 2048


def test_create_detection_model():

    model = create_detection_model(num_classes=4)

    assert isinstance(model, DeeperDetectionModel)


def test_model_forward_pass():

    model = DeeperDetectionModel()

    model.eval()

    input_tensor = torch.randn(2, 3, 224, 224)

    with torch.no_grad():

        output = model(input_tensor)

    assert output.shape == (2, 4)

@pytest.mark.parametrize("batch_size", [1, 2, 4])
def test_different_batch_sizes(batch_size):

    model = DeeperDetectionModel()
    model.eval()

    input_tensor = torch.randn(batch_size, 3, 224, 224)

    with torch.no_grad():
        output = model(input_tensor)

    assert output.shape == (batch_size, 4)


def test_custom_num_classes():

    model = DeeperDetectionModel(num_classes=2)

    assert model.fc.out_features == 2


def test_model_output_is_finite():

    model = DeeperDetectionModel()
    model.eval()

    input_tensor = torch.randn(1, 3, 224, 224)

    with torch.no_grad():
        output = model(input_tensor)

    assert torch.isfinite(output).all()


def test_model_rejects_grayscale_input():

    model = DeeperDetectionModel()
    model.eval()

    input_tensor = torch.randn(1, 1, 224, 224)

    with torch.no_grad():

        with pytest.raises(RuntimeError):
            model(input_tensor)

