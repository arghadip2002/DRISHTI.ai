from pathlib import Path
from src.components.model_predictor import ModelPredictor
from src.logger import logging
import os



class PredictionPipeline:

    def __init__(self):

        # self.model_path = Path(
        #     "artifacts/model_saved/best_model.pth"
        # )

        self.model_path = Path(
            os.getenv(
                "MODEL_PATH",
                "artifacts/model_saved/best_model.pth"
            )
        )

        self.predictor = ModelPredictor(
            self.model_path
        )

    def run_prediction(self, image_path):

        logging.info("Starting Brain Tumor Prediction Pipeline")

        image_path = Path(image_path)

        if not image_path.exists():
            raise FileNotFoundError(
                f"Input image not found: {image_path}"
            )

        prediction = self.predictor.predict(image_path)

        logging.info(
            f"Predicted Class: {prediction['predicted_class']}"
        )
        print(f"Predicted Class: {prediction['predicted_class']}")

        logging.info(
            f"Confidence: {prediction['confidence']}%"
        )
        print( f"Confidence: {prediction['confidence']}%")

        logging.info(
            f"class probablities: {prediction['class_probabilities']}%"
        )
        print( f"class probablities: {prediction['class_probabilities']}%")

        return prediction
