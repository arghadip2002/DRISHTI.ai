
import torch
import torch.nn as nn


class ResidualInceptionBlock(nn.Module):

    def __init__(self, in_channels, out_channels, stride=1):

        # super(ResidualInceptionBlock, self).__init__()
        super().__init__()


        # Branch 1
        self.branch1 = nn.Conv2d(
            in_channels,
            out_channels // 4,
            kernel_size=1,
            stride=stride
        )

        # Branch 2
        self.branch2 = nn.Sequential(

            nn.Conv2d(
                in_channels,
                out_channels // 4,
                kernel_size=1,
                stride=stride
            ),

            nn.BatchNorm2d(out_channels // 4),
            nn.ReLU(inplace=True),

            nn.Conv2d(
                out_channels // 4,
                out_channels // 4,
                kernel_size=3,
                stride=1,
                padding=1
            )
        )

        # Branch 3
        self.branch3 = nn.Sequential(

            nn.Conv2d(
                in_channels,
                out_channels // 4,
                kernel_size=1,
                stride=stride
            ),

            nn.BatchNorm2d(out_channels // 4),
            nn.ReLU(inplace=True),

            nn.Conv2d(
                out_channels // 4,
                out_channels // 4,
                kernel_size=5,
                stride=1,
                padding=2
            )
        )

        # Branch 4: Pooling
        self.branch_pool = nn.Sequential(

            nn.MaxPool2d(
                kernel_size=3,
                stride=stride,
                padding=1
            ),

            nn.Conv2d(
                in_channels,
                out_channels // 4,
                kernel_size=1,
                stride=1,
                padding=0
            )
        )

        # Batch normalization and activation
        self.bn = nn.BatchNorm2d(out_channels)
        self.relu = nn.ReLU(inplace=True)

        # Shortcut connection
        self.shortcut = nn.Sequential()

        if in_channels != out_channels or stride != 1:

            self.shortcut = nn.Sequential(

                nn.Conv2d(
                    in_channels,
                    out_channels,
                    kernel_size=1,
                    stride=stride
                ),

                nn.BatchNorm2d(out_channels)
            )

    def forward(self, x):

        branch1 = self.branch1(x)
        branch2 = self.branch2(x)
        branch3 = self.branch3(x)
        branch4 = self.branch_pool(x)

        # Concatenate all branches
        outputs = torch.cat(
            [branch1, branch2, branch3, branch4],
            dim=1
        )

        outputs = self.bn(outputs)

        # Residual connection
        residual = self.shortcut(x)

        outputs = outputs + residual

        outputs = self.relu(outputs)

        return outputs


def make_layer(
    block,
    in_channels,
    out_channels,
    num_blocks,
    stride=1
):

    layers = []

    layers.append(
        block(
            in_channels,
            out_channels,
            stride=stride
        )
    )

    in_channels = out_channels

    for _ in range(1, num_blocks):

        layers.append(
            block(
                in_channels,
                out_channels,
                stride=1
            )
        )

    return nn.Sequential(*layers)
