from src.pipelines.training_pipeline import TrainingPipeline
from src.pipelines.prediction_pipeline import PredictionPipeline

from src.logger import logging
from src.exception import CustomException

import sys


def run_training():
    logging.info("Starting ML Service - TRAINING MODE")
    pipeline = TrainingPipeline()
    pipeline.run_pipeline()

def run_prediction():
    logging.info("Starting ML Service - PREDICTION MODE")
    image_path = input("\nEnter MRI Image Path: ")

    pipeline = PredictionPipeline()
    pipeline.run_prediction(image_path)


def main():

    try:

        logging.info("Starting ML Service")

        print("\n================================")
        print("       NEUROGUARD AI")
        print("================================")

        print("1. Train Model")
        print("2. Predict Brain Tumor")
        print("3. Exit")

        choice = input("\nSelect an option: ")

        if choice == "1":
            run_training()

        elif choice == "2":
            run_prediction()

        elif choice == "3":
            print("Exiting ML Service...")

        else:
            print("Invalid Option!")

    except Exception as error:

        logging.error("ML Service Pipeline Failed")
        raise CustomException(
            "ML Service Pipeline Failed", sys
        ) from error


if __name__ == "__main__":

    main()

