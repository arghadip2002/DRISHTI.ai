import shutil
from pathlib import Path
from src.logger import logging
from sklearn.model_selection import train_test_split
from src.exception import CustomException
import sys

class DataIngestion:

    def __init__(self):

        self.raw_data_dir = Path(
            "data"
        )

        self.artifact_dir = Path("artifacts/data_ingestion")

        self.train_dir = self.artifact_dir / "train"
        self.val_dir = self.artifact_dir / "validation"
        self.test_dir = self.artifact_dir / "test"

        self.classes = [
            "glioma",
            "meningioma",
            "notumor",
            "pituitary"
        ]

        self.image_extensions = {
            ".jpg", ".jpeg", ".png", ".bmp"
        }

    def initiate_data_ingestion(self):

        print("Starting Data Ingestion...")
        logging.info('Starting Data Ingestion...')

        # 1. Validate raw dataset directories
        training_path = self.raw_data_dir / "Training"
        testing_path = self.raw_data_dir / "Testing"

        if not training_path.exists() or not testing_path.exists():
            logging.exception("Training or Testing directory not found!")
            raise CustomException(
                "Training or Testing directory not found!", sys
            )

        # 2. Create artifact directories
        for directory in [
            self.train_dir,
            self.val_dir,
            self.test_dir
        ]:
            directory.mkdir(parents=True, exist_ok=True)

        # 3. Process each class
        for class_name in self.classes:

            train_class_path = training_path / class_name
            test_class_path = testing_path / class_name

            if not train_class_path.is_dir() or not test_class_path.is_dir():
                logging.exception(f"Missing Class Directory: {class_name}")
                raise CustomException(
                    f"Missing class directory: {class_name}", sys
                )

            # Collect training images
            images = [
                image for image in train_class_path.iterdir()
                if image.is_file()
                and image.suffix.lower() in self.image_extensions
            ]

            # Collect testing images
            test_images = [
                image for image in test_class_path.iterdir()
                if image.is_file()
                and image.suffix.lower() in self.image_extensions
            ]

            if not images or not test_images:
                logging.exception( f"No images found for class: {class_name}")
                raise CustomException(
                    f"No images found for class: {class_name}", sys
                )

            # 4. Split training data into train and validation
            train_images, val_images = train_test_split(
                images,
                test_size=0.20,
                random_state=42
            )

            # 5. Copy training images
            self._copy_images(
                train_images,
                self.train_dir / class_name
            )

            # 6. Copy validation images
            self._copy_images(
                val_images,
                self.val_dir / class_name
            )

            # 7. Copy original testing images
            self._copy_images(
                test_images,
                self.test_dir / class_name
            )

            print(
                f"{class_name}: "
                f"Train={len(train_images)}, "
                f"Validation={len(val_images)}, "
                f"Test={len(test_images)}"
            )

            logging.info(
                f"{class_name}: "
                f"Train={len(train_images)}, "
                f"Validation={len(val_images)}, "
                f"Test={len(test_images)}"
            )

        print("Data Ingestion Completed Successfully!")
        logging.info("Data Ingestion Completed Successfully!")

        return {
            "train": str(self.train_dir),
            "validation": str(self.val_dir),
            "test": str(self.test_dir)
        }

    @staticmethod
    def _copy_images(images, destination):

        destination.mkdir(parents=True, exist_ok=True)

        for image in images:
            shutil.copy2(
                image,
                destination / image.name
            )


if __name__ == "__main__":

    ingestion = DataIngestion()
    result = ingestion.initiate_data_ingestion()
    print(result)
