
import torch.nn as nn

from src.models.residual_inception import (
    ResidualInceptionBlock,
    make_layer
)


class DeeperDetectionModel(nn.Module):

    def __init__(self, num_classes=4):

        # super(DeeperDetectionModel, self).__init__()
        super().__init__()


        # Initial feature extraction
        self.module1 = nn.Sequential(

            nn.Conv2d(
                3,
                64,
                kernel_size=7,
                stride=2,
                padding=3
            ),

            nn.BatchNorm2d(64),
            nn.ReLU(inplace=True),

            nn.MaxPool2d(
                kernel_size=3,
                stride=2,
                padding=1
            )
        )

        # Layer 1
        self.layer1 = make_layer(
            ResidualInceptionBlock,
            64,
            256,
            num_blocks=3,
            stride=1
        )

        # Layer 2
        self.layer2 = make_layer(
            ResidualInceptionBlock,
            256,
            512,
            num_blocks=4,
            stride=2
        )

        # Layer 3
        self.layer3 = make_layer(
            ResidualInceptionBlock,
            512,
            1024,
            num_blocks=6,
            stride=2
        )

        # Layer 4
        self.layer4 = make_layer(
            ResidualInceptionBlock,
            1024,
            2048,
            num_blocks=3,
            stride=2
        )

        # Classification head
        self.avgpool = nn.AdaptiveAvgPool2d((1, 1))

        self.fc = nn.Linear(
            2048,
            num_classes
        )

    def forward(self, x):

        x = self.module1(x)

        x = self.layer1(x)

        x = self.layer2(x)

        x = self.layer3(x)

        x = self.layer4(x)

        x = self.avgpool(x)

        x = x.view(x.size(0), -1)

        x = self.fc(x)

        return x


def create_detection_model(num_classes=4):

    model = DeeperDetectionModel(
        num_classes=num_classes
    )

    return model
