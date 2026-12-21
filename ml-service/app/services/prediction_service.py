
from src.pipelines.prediction_pipeline import PredictionPipeline

class PredictionService:

    def __init__(self):

        self.prediction_pipeline = PredictionPipeline()

    def predict(self, image_path: str):

        prediction = self.prediction_pipeline.run_prediction(image_path)

        return prediction
