
from torchvision import transforms
from torch.utils.data import DataLoader
from src.logger import logging

from src.dataset.classification_dataset import ClassificationDataset

BATCH_SIZE = 64

class DataTransformation:

    def get_transforms(self):

        classification_transform = transforms.Compose([

            transforms.Resize((224,224)),
            transforms.ToTensor(),
            transforms.Normalize(
                mean=[0.485, 0.456, 0.406],
                std=[0.229, 0.224, 0.225]
            )
        ])

        return classification_transform

    def initiate_data_transformation(self, split_dirs):

        transform = self.get_transforms()

        logging.info("Creating Dataset")
        # Create datasets
        train_dataset = ClassificationDataset(
            root_dir=split_dirs["train"],
            transform=transform
        )

        val_dataset = ClassificationDataset(
            root_dir=split_dirs["validation"],
            transform=transform
        )

        test_dataset = ClassificationDataset(
            root_dir=split_dirs["test"],
            transform=transform
        )
        logging.info("Dataset Creation Complete")

        logging.info(f"Creating Dataloaders with BATCH: {BATCH_SIZE}")
        # Create DataLoaders
        train_loader = DataLoader(
            train_dataset,
            batch_size=BATCH_SIZE,
            shuffle=True
        )

        val_loader = DataLoader(
            val_dataset,
            batch_size=BATCH_SIZE,
            shuffle=False
        )

        test_loader = DataLoader(
            test_dataset,
            batch_size=BATCH_SIZE,
            shuffle=False
        )

        logging.info("Dataloader Creation Complete")


        return {
            "train": train_loader,
            "validation": val_loader,
            "test": test_loader
        }
