
import pytest
import torch

from pathlib import Path
from PIL import Image
from torch.utils.data import Dataset, RandomSampler, SequentialSampler

from src.components.data_transformation import DataTransformation


# ==========================================
# 1. HELPER CLASS: DUMMY DATASET
# ==========================================

class DummyClassificationDataset(Dataset):

    def __init__(self, root_dir, transform=None):

        self.root_dir = Path(root_dir)
        self.transform = transform

        self.image = Image.new(
            "RGB",
            (256, 256),
            color=(255, 0, 0)
        )

        self.labels = [0, 1, 2, 3, 0]

    def __len__(self):
        return len(self.labels)

    def __getitem__(self, index):

        image = self.image.copy()

        if self.transform:
            image = self.transform(image)

        label = self.labels[index]

        return image, label


# ==========================================
# 2. HELPER FUNCTION: CONFIGURE DATASET
# ==========================================

def configure_dummy_dataset(monkeypatch):

    monkeypatch.setattr(
        "src.components.data_transformation.ClassificationDataset",
        DummyClassificationDataset
    )


# ==========================================
# 3. TEST TRANSFORM CREATION
# ==========================================

def test_get_transforms():

    transformation = DataTransformation()

    transform = transformation.get_transforms()

    assert transform is not None

    # Verify that the transformation returns a tensor
    image = Image.new(
        "RGB",
        (256, 256),
        color=(255, 0, 0)
    )

    transformed_image = transform(image)

    assert isinstance(transformed_image, torch.Tensor)


# ==========================================
# 4. TEST IMAGE RESIZING
# ==========================================

def test_image_resize():

    transformation = DataTransformation()

    transform = transformation.get_transforms()

    image = Image.new(
        "RGB",
        (256, 256),
        color=(100, 150, 200)
    )

    transformed_image = transform(image)

    assert transformed_image.shape == (3, 224, 224)


# ==========================================
# 5. TEST IMAGE NORMALIZATION
# ==========================================

def test_image_normalization():

    transformation = DataTransformation()

    transform = transformation.get_transforms()

    image = Image.new(
        "RGB",
        (256, 256),
        color=(255, 0, 0)
    )

    transformed_image = transform(image)

    expected_red = (1.0 - 0.485) / 0.229
    expected_green = (0.0 - 0.456) / 0.224
    expected_blue = (0.0 - 0.406) / 0.225

    assert torch.isclose(
        transformed_image[0, 0, 0],
        torch.tensor(expected_red),
        atol=1e-5
    )

    assert torch.isclose(
        transformed_image[1, 0, 0],
        torch.tensor(expected_green),
        atol=1e-5
    )

    assert torch.isclose(
        transformed_image[2, 0, 0],
        torch.tensor(expected_blue),
        atol=1e-5
    )


# ==========================================
# 6. TEST DATASET AND DATALOADER CREATION
# ==========================================

def test_dataloader_creation(tmp_path, monkeypatch):

    configure_dummy_dataset(monkeypatch)

    split_dirs = {
        "train": tmp_path / "train",
        "validation": tmp_path / "validation",
        "test": tmp_path / "test"
    }

    transformation = DataTransformation()

    loaders = transformation.initiate_data_transformation(
        split_dirs
    )

    assert set(loaders.keys()) == {
        "train",
        "validation",
        "test"
    }

    for split_name, loader in loaders.items():

        assert loader.dataset.root_dir == split_dirs[split_name]


# ==========================================
# 7. TEST DATALOADER BATCH SIZE
# ==========================================

def test_dataloader_batch_size(tmp_path, monkeypatch):

    configure_dummy_dataset(monkeypatch)

    split_dirs = {
        "train": tmp_path / "train",
        "validation": tmp_path / "validation",
        "test": tmp_path / "test"
    }

    transformation = DataTransformation()

    loaders = transformation.initiate_data_transformation(
        split_dirs
    )

    for loader in loaders.values():

        assert loader.batch_size == 64


# ==========================================
# 8. TEST DATALOADER SHUFFLE
# ==========================================

def test_dataloader_shuffle(tmp_path, monkeypatch):

    configure_dummy_dataset(monkeypatch)

    split_dirs = {
        "train": tmp_path / "train",
        "validation": tmp_path / "validation",
        "test": tmp_path / "test"
    }

    transformation = DataTransformation()

    loaders = transformation.initiate_data_transformation(
        split_dirs
    )

    assert isinstance(
        loaders["train"].sampler,
        RandomSampler
    )

    assert isinstance(
        loaders["validation"].sampler,
        SequentialSampler
    )

    assert isinstance(
        loaders["test"].sampler,
        SequentialSampler
    )


# ==========================================
# 9. TEST DATALOADER OUTPUT
# ==========================================

def test_dataloader_output(tmp_path, monkeypatch):

    configure_dummy_dataset(monkeypatch)

    split_dirs = {
        "train": tmp_path / "train",
        "validation": tmp_path / "validation",
        "test": tmp_path / "test"
    }

    transformation = DataTransformation()

    loaders = transformation.initiate_data_transformation(
        split_dirs
    )

    for loader in loaders.values():

        images, labels = next(iter(loader))

        assert isinstance(images, torch.Tensor)
        assert isinstance(labels, torch.Tensor)

        assert images.shape == (5, 3, 224, 224)
        assert labels.shape == (5,)
