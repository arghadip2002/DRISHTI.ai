
import pytest
import torch

from PIL import Image

from src.dataset.classification_dataset import ClassificationDataset


CLASSES = {
    "glioma": 0,
    "meningioma": 1,
    "pituitary": 2,
    "notumor": 3
}


@pytest.fixture
def dataset_dir(tmp_path):

    for class_name in CLASSES:

        class_dir = tmp_path / class_name
        class_dir.mkdir()

        # Create two sample images per class
        for i in range(2):

            image = Image.new(
                "RGB",
                (64, 64),
                color=(i * 50, 100, 150)
            )

            image.save(class_dir / f"image_{i}.jpg")

    return tmp_path


@pytest.fixture
def dataset(dataset_dir):

    return ClassificationDataset(
        root_dir=str(dataset_dir)
    )


def test_dataset_initialization(dataset):

    assert len(dataset.images) == 8
    assert len(dataset.labels) == 8


def test_dataset_length(dataset):

    assert len(dataset) == 8


def test_class_mapping(dataset):

    assert dataset.class_to_idx == CLASSES


def test_correct_labels(dataset):

    expected_labels = [
        0, 0,
        1, 1,
        2, 2,
        3, 3
    ]

    assert dataset.labels == expected_labels


def test_getitem_returns_image_and_label(dataset):

    image, label = dataset[0]

    assert isinstance(image, Image.Image)
    assert label == 0


def test_image_rgb_conversion(dataset_dir):

    class_dir = dataset_dir / "glioma"

    grayscale_image = Image.new(
        "L",
        (64, 64),
        color=120
    )

    grayscale_image.save(class_dir / "gray.png")

    dataset = ClassificationDataset(
        root_dir=str(dataset_dir)
    )

    gray_index = dataset.images.index(
        str(class_dir / "gray.png")
    )

    image, label = dataset[gray_index]

    assert image.mode == "RGB"
    assert label == 0


def test_transform_is_applied(dataset_dir):

    def transform(image):
        return torch.zeros(3, 64, 64)

    dataset = ClassificationDataset(
        root_dir=str(dataset_dir),
        transform=transform
    )

    image, label = dataset[0]

    assert isinstance(image, torch.Tensor)
    assert image.shape == (3, 64, 64)


def test_unsupported_extensions_are_ignored(dataset_dir):

    class_dir = dataset_dir / "glioma"

    (class_dir / "document.txt").write_text("Not an image")

    dataset = ClassificationDataset(
        root_dir=str(dataset_dir)
    )

    assert len(dataset) == 8


def test_subdirectories_are_ignored(dataset_dir):

    class_dir = dataset_dir / "glioma"
    (class_dir / "nested").mkdir()

    dataset = ClassificationDataset(
        root_dir=str(dataset_dir)
    )

    assert len(dataset) == 8


def test_missing_class_directory_raises_error(dataset_dir):

    missing_dir = dataset_dir / "notumor"

    for file in missing_dir.iterdir():
        file.unlink()

    missing_dir.rmdir()

    with pytest.raises(FileNotFoundError):
        ClassificationDataset(
            root_dir=str(dataset_dir)
        )


def test_invalid_index_raises_error(dataset):

    with pytest.raises(IndexError):
        dataset[100]
