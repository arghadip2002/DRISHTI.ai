
import torch
import torch.nn.functional as F

from PIL import Image
from torchvision import transforms

from src.utils import load_trained_model


class ModelPredictor:

    def __init__(self, model_path):

        self.model, self.device, self.idx_to_class = (
            load_trained_model(model_path)
        )

        self.transform = transforms.Compose([

            transforms.Resize((224, 224)),

            transforms.ToTensor(),

            transforms.Normalize(
                mean=[0.485, 0.456, 0.406],
                std=[0.229, 0.224, 0.225]
            )

        ])

    def predict(self, image_path):

        image = Image.open(image_path).convert("RGB")

        image_tensor = self.transform(image)

        image_tensor = image_tensor.unsqueeze(0)

        image_tensor = image_tensor.to(self.device)

        with torch.inference_mode():

            outputs = self.model(image_tensor)

            probabilities = F.softmax(outputs, dim=1)

            confidence, predicted_idx = torch.max(
                probabilities, dim=1
            )

        predicted_idx = predicted_idx.item()

        predicted_class = self.idx_to_class[predicted_idx]

        confidence = confidence.item() * 100

        class_probabilities = {
            self.idx_to_class[idx]: round(
                prob.item() * 100, 4
            )
            for idx, prob in enumerate(probabilities[0])
        }

        return {

            "image_path": str(image_path),

            "predicted_class": predicted_class,

            "confidence": round(confidence, 4),

            "class_probabilities": class_probabilities

        }
