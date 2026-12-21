
import os

from PIL import Image
from torch.utils.data import Dataset


class ClassificationDataset(Dataset):

    def __init__(
        self,
        root_dir,
        transform=None,
        class_to_idx=None
    ):

        self.root_dir = root_dir
        self.transform = transform

        self.class_to_idx = {
            "glioma": 0,
            "meningioma": 1,
            "pituitary": 2,
            "notumor": 3
        }

        self.images = []
        self.labels = []

        # Collect image paths and labels
        for class_name, label in self.class_to_idx.items():

            class_dir = os.path.join(
                root_dir,
                class_name
            )

            if not os.path.isdir(class_dir):
                raise FileNotFoundError(class_dir)

            for img_name in sorted(os.listdir(class_dir)):

                img_path = os.path.join(
                    class_dir,
                    img_name
                )

                if not os.path.isfile(img_path):
                    continue

                if os.path.splitext(img_name)[1].lower() not in {
                    ".jpg", ".jpeg", ".png"
                }:
                    continue

                self.images.append(img_path)
                self.labels.append(label)

    def __len__(self):

        return len(self.images)

    def __getitem__(self, idx):

        img_path = self.images[idx]
        label = self.labels[idx]

        with Image.open(img_path) as image:
            image = image.convert("RGB")

        if self.transform:
            image = self.transform(image)

        return image, label
