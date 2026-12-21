
from pathlib import Path
from PIL import Image
from src.logger import logging
from src.exception import CustomException
import sys


class DataValidation:

    def __init__(self):
        self.classes = [
                    "glioma",
                    "meningioma",
                    "notumor",
                    "pituitary"
                ]

        

    def initiate_data_validation(self, split_dirs):

        logging.info("Starting data validation")

        for split_name, split_path in split_dirs.items():

            split_path = Path(split_path)

            if not split_path.exists():
                logging.error(f"{split_name} directory not found")
                raise CustomException(
                    f"{split_name} directory not found", sys
                )

            for class_name in self.classes:

                class_dir = split_path / class_name

                if not class_dir.is_dir():
                    logging.error(f"Missing class: {class_name}")
                    raise CustomException(
                        f"Missing class: {class_name}", sys
                    )

                image_files = [
                    p for p in class_dir.iterdir()
                    if p.suffix.lower() in {
                        ".jpg", ".jpeg", ".png"
                    }
                ]

                if len(image_files) == 0:
                    logging.error(f"No images found in {class_dir}")
                    raise CustomException(
                        f"No images found in {class_dir}", sys
                    )

                for image_path in image_files:

                    try:
                        with Image.open(image_path) as image:
                            image.verify()

                    except Exception as error:
                        logging.error(f"Corrupted image: {image_path}")
                        raise CustomException(
                            f"Corrupted image: {image_path}", sys
                        ) from error

                logging.info(
                    "%s | %s | Images: %d",
                    split_name,
                    class_name,
                    len(image_files)
                )

        logging.info("Data validation completed")

        return True
