
import pytest
from pathlib import Path

from src.components.data_ingestion import DataIngestion
from src.exception import CustomException


# ==========================================
# 1. HELPER FUNCTION: CREATE DUMMY DATASET
# ==========================================

def create_dummy_dataset(root_dir):

    training_dir = root_dir / "Training"
    testing_dir = root_dir / "Testing"

    classes = [
        "glioma",
        "meningioma",
        "notumor",
        "pituitary"
    ]

    for class_name in classes:

        train_class_dir = training_dir / class_name
        test_class_dir = testing_dir / class_name

        train_class_dir.mkdir(parents=True, exist_ok=True)
        test_class_dir.mkdir(parents=True, exist_ok=True)

        # Create 5 dummy training images
        for i in range(5):

            image_path = train_class_dir / f"train_{i}.jpg"
            image_path.write_bytes(b"dummy image data")

        # Create 2 dummy testing images
        for i in range(2):

            image_path = test_class_dir / f"test_{i}.jpg"
            image_path.write_bytes(b"dummy image data")

    return training_dir, testing_dir


# ==========================================
# 2. HELPER FUNCTION: CONFIGURE INGESTION
# ==========================================

def configure_ingestion(tmp_path):

    ingestion = DataIngestion()

    ingestion.raw_data_dir = tmp_path / "data"

    ingestion.artifact_dir = tmp_path / "artifacts"

    ingestion.train_dir = ingestion.artifact_dir / "train"

    ingestion.val_dir = ingestion.artifact_dir / "validation"

    ingestion.test_dir = ingestion.artifact_dir / "test"

    return ingestion


# ==========================================
# 3. TEST DATA INGESTION INITIALIZATION
# ==========================================

def test_data_ingestion_initialization():

    ingestion = DataIngestion()

    assert isinstance(ingestion, DataIngestion)

    assert len(ingestion.classes) == 4

    assert ".jpg" in ingestion.image_extensions

    assert ".png" in ingestion.image_extensions


# ==========================================
# 4. TEST SUCCESSFUL DATA INGESTION
# ==========================================

def test_successful_data_ingestion(tmp_path):

    ingestion = configure_ingestion(tmp_path)

    create_dummy_dataset(ingestion.raw_data_dir)

    result = ingestion.initiate_data_ingestion()

    assert isinstance(result, dict)

    assert "train" in result
    assert "validation" in result
    assert "test" in result

    assert ingestion.train_dir.exists()
    assert ingestion.val_dir.exists()
    assert ingestion.test_dir.exists()


# ==========================================
# 5. TEST TRAIN / VALIDATION / TEST SPLIT
# ==========================================

def test_data_split_counts(tmp_path):

    ingestion = configure_ingestion(tmp_path)

    create_dummy_dataset(ingestion.raw_data_dir)

    ingestion.initiate_data_ingestion()

    for class_name in ingestion.classes:

        train_images = list(
            (ingestion.train_dir / class_name).iterdir()
        )

        val_images = list(
            (ingestion.val_dir / class_name).iterdir()
        )

        test_images = list(
            (ingestion.test_dir / class_name).iterdir()
        )

        assert len(train_images) == 4

        assert len(val_images) == 1

        assert len(test_images) == 2


# ==========================================
# 6. TEST MISSING TRAINING / TESTING DIRECTORIES
# ==========================================

def test_missing_raw_directories(tmp_path):

    ingestion = configure_ingestion(tmp_path)

    with pytest.raises(CustomException):

        ingestion.initiate_data_ingestion()


# ==========================================
# 7. TEST MISSING CLASS DIRECTORY
# ==========================================

def test_missing_class_directory(tmp_path):

    ingestion = configure_ingestion(tmp_path)

    training_dir = ingestion.raw_data_dir / "Training"
    testing_dir = ingestion.raw_data_dir / "Testing"

    # Create only the main directories
    training_dir.mkdir(parents=True)
    testing_dir.mkdir(parents=True)

    # Create all classes except glioma
    for class_name in ingestion.classes[1:]:

        (training_dir / class_name).mkdir()
        (testing_dir / class_name).mkdir()

    with pytest.raises(CustomException):

        ingestion.initiate_data_ingestion()


# ==========================================
# 8. TEST EMPTY CLASS DIRECTORY
# ==========================================

def test_empty_class_directory(tmp_path):

    ingestion = configure_ingestion(tmp_path)

    training_dir = ingestion.raw_data_dir / "Training"
    testing_dir = ingestion.raw_data_dir / "Testing"

    for class_name in ingestion.classes:

        train_class_dir = training_dir / class_name
        test_class_dir = testing_dir / class_name

        train_class_dir.mkdir(parents=True)
        test_class_dir.mkdir(parents=True)

        # Add images to every class except glioma
        if class_name != "glioma":

            for i in range(5):

                (train_class_dir / f"train_{i}.jpg").write_bytes(
                    b"dummy image"
                )

                (test_class_dir / f"test_{i}.jpg").write_bytes(
                    b"dummy image"
                )

    with pytest.raises(CustomException):

        ingestion.initiate_data_ingestion()


# ==========================================
# 9. TEST IMAGE EXTENSION FILTERING
# ==========================================

def test_image_extension_filtering(tmp_path):

    ingestion = configure_ingestion(tmp_path)

    create_dummy_dataset(ingestion.raw_data_dir)

    # Add a non-image file
    extra_file = (
        ingestion.raw_data_dir
        / "Training"
        / "glioma"
        / "notes.txt"
    )

    extra_file.write_text("This is not an image")

    ingestion.initiate_data_ingestion()

    train_images = list(
        (ingestion.train_dir / "glioma").iterdir()
    )

    val_images = list(
        (ingestion.val_dir / "glioma").iterdir()
    )

    # The text file should not be copied
    copied_files = train_images + val_images

    assert all(
        image.suffix.lower() in ingestion.image_extensions
        for image in copied_files
    )


# ==========================================
# 10. TEST STATIC IMAGE COPYING METHOD
# ==========================================

def test_copy_images(tmp_path):

    source_dir = tmp_path / "source"
    destination_dir = tmp_path / "destination"

    source_dir.mkdir()

    image1 = source_dir / "image1.jpg"
    image2 = source_dir / "image2.png"

    image1.write_bytes(b"image one")
    image2.write_bytes(b"image two")

    DataIngestion._copy_images(
        [image1, image2],
        destination_dir
    )

    assert (destination_dir / "image1.jpg").exists()

    assert (destination_dir / "image2.png").exists()

    assert (
        (destination_dir / "image1.jpg").read_bytes()
        == b"image one"
    )
