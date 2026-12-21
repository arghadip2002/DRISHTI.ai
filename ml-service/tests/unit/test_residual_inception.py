
import torch
import torch.nn as nn
import pytest

from src.models.residual_inception import (
    ResidualInceptionBlock,
    make_layer
)


def test_block_initialization():

    block = ResidualInceptionBlock(
        in_channels=64,
        out_channels=256
    )

    assert isinstance(block, nn.Module)
    assert isinstance(block, ResidualInceptionBlock)


def test_block_forward_pass():

    block = ResidualInceptionBlock(
        in_channels=64,
        out_channels=256
    )

    block.eval()

    input_tensor = torch.randn(2, 64, 32, 32)

    with torch.no_grad():
        output = block(input_tensor)

    assert output.shape == (2, 256, 32, 32)



def test_identity_shortcut():

    block = ResidualInceptionBlock(
        in_channels=64,
        out_channels=64,
        stride=1
    )

    assert isinstance(block.shortcut, nn.Sequential)
    assert len(block.shortcut) == 0



def test_projection_shortcut():

    block = ResidualInceptionBlock(
        in_channels=64,
        out_channels=256,
        stride=1
    )

    assert len(block.shortcut) == 2

    assert isinstance(
        block.shortcut[0],
        nn.Conv2d
    )

    assert isinstance(
        block.shortcut[1],
        nn.BatchNorm2d
    )


def test_block_with_stride_2():

    block = ResidualInceptionBlock(
        in_channels=64,
        out_channels=128,
        stride=2
    )

    block.eval()

    input_tensor = torch.randn(2, 64, 32, 32)

    with torch.no_grad():
        output = block(input_tensor)

    assert output.shape == (2, 128, 16, 16)



def test_make_layer_number_of_blocks():

    layer = make_layer(
        ResidualInceptionBlock,
        in_channels=64,
        out_channels=128,
        num_blocks=3,
        stride=2
    )

    assert isinstance(layer, nn.Sequential)
    assert len(layer) == 3



def test_make_layer_forward_pass():

    layer = make_layer(
        ResidualInceptionBlock,
        in_channels=64,
        out_channels=128,
        num_blocks=3,
        stride=2
    )

    layer.eval()

    input_tensor = torch.randn(2, 64, 32, 32)

    with torch.no_grad():
        output = layer(input_tensor)

    assert output.shape == (2, 128, 16, 16)


