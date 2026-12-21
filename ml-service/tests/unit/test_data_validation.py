
import pytest
from pathlib import Path
from PIL import Image

from src.components.data_validation import DataValidation
from src.exception import CustomException


# ==========================================
# 1. HELPER FUNCTION: CREATE DUMMY DATASET
# ==========================================

def create_dummy_dataset(root_dir, split_names=None):

    if split_names is None:
        split_names = ["train"]

    classes = [
        "glioma",
        "meningioma",
        "notumor",
        "pituitary"
    ]

    split_dirs = {}

    for split_name in split_names:

        split_dir = root_dir / split_name
        split_dirs[split_name] = split_dir

        for class_name in classes:

            class_dir = split_dir / class_name
            class_dir.mkdir(parents=True, exist_ok=True)

            # Create a valid dummy MRI image
            image_path = class_dir / "image_0.jpg"

            image = Image.new(
                "RGB",
                (32, 32),
                color=(100, 150, 200)
            )

            image.save(image_path)

    return split_dirs


# ==========================================
# 2. TEST SUCCESSFUL DATA VALIDATION
# ==========================================

def test_successful_data_validation(tmp_path):

    split_dirs = create_dummy_dataset(
        tmp_path,
        split_names=["train", "validation", "test"]
    )

    validator = DataValidation()

    result = validator.initiate_data_validation(split_dirs)

    assert result is True


# ==========================================
# 3. TEST MISSING SPLIT DIRECTORY
# ==========================================

def test_missing_split_directory(tmp_path):

    split_dirs = {
        "train": tmp_path / "missing_train"
    }

    validator = DataValidation()

    with pytest.raises(CustomException):
        validator.initiate_data_validation(split_dirs)


# ==========================================
# 4. TEST MISSING CLASS DIRECTORY
# ==========================================

def test_missing_class_directory(tmp_path):

    split_dirs = create_dummy_dataset(tmp_path)

    missing_class = split_dirs["train"] / "glioma"

    # Remove the glioma directory
    for image_path in missing_class.iterdir():
        image_path.unlink()

    missing_class.rmdir()

    validator = DataValidation()

    with pytest.raises(CustomException):
        validator.initiate_data_validation(split_dirs)


# ==========================================
# 5. TEST EMPTY CLASS DIRECTORY
# ==========================================

def test_empty_class_directory(tmp_path):

    split_dirs = create_dummy_dataset(tmp_path)

    empty_class = split_dirs["train"] / "glioma"

    # Remove all images from glioma
    for image_path in empty_class.iterdir():
        image_path.unlink()

    validator = DataValidation()

    with pytest.raises(CustomException):
        validator.initiate_data_validation(split_dirs)


# ==========================================
# 6. TEST CORRUPTED IMAGE
# ==========================================

def test_corrupted_image(tmp_path):

    split_dirs = create_dummy_dataset(tmp_path)

    corrupted_image = (
        split_dirs["train"] / "glioma" / "image_0.jpg"
    )

    # Replace valid image with corrupted content
    corrupted_image.write_bytes(b"This is not a valid image")

    validator = DataValidation()

    with pytest.raises(CustomException):
        validator.initiate_data_validation(split_dirs)


# ==========================================
# 7. TEST UNSUPPORTED FILE EXTENSION
# ==========================================

def test_unsupported_file_extension_ignored(tmp_path):

    split_dirs = create_dummy_dataset(tmp_path)

    glioma_dir = split_dirs["train"] / "glioma"

    # Add an invalid text file
    unsupported_file = glioma_dir / "notes.txt"
    unsupported_file.write_text("This is not an image")

    validator = DataValidation()

    # Validation should pass because .txt is ignored
    result = validator.initiate_data_validation(split_dirs)

    assert result is True


# ==========================================
# 8. TEST MULTIPLE VALID IMAGES
# ==========================================

def test_multiple_valid_images(tmp_path):

    split_dirs = create_dummy_dataset(tmp_path)

    glioma_dir = split_dirs["train"] / "glioma"

    # Create additional valid images
    for i in range(1, 4):

        image_path = glioma_dir / f"image_{i}.png"

        image = Image.new(
            "RGB",
            (32, 32),
            color=(50, 100, 150)
        )

        image.save(image_path)

    validator = DataValidation()

    result = validator.initiate_data_validation(split_dirs)

    assert result is True
