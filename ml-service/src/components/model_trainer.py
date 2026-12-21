
import torch
import torch.nn as nn

from pathlib import Path
import torch.optim as optim

from src.logger import logging


from src.utils import save_checkpoint

NUM_EPOCHS = 50

ROOT_DIR = Path(__file__).resolve().parents[2]
MODEL_PATH = ROOT_DIR / "artifacts" / "model_saved"
# MODEL_PATH = Path(r"D:\Projects\neuroGuard-ai ML Service\artifacts\model_saved")
# MODEL_PATH = Path(r"D:\Projects\neuroGuard-ai ML Service\artifacts\model_saved")


class ModelTrainer:

    def __init__(self, model):

        self.model = model
        self.device = torch.device("cuda:0" if torch.cuda.is_available() else "cpu")
        self.model = self.model.to(self.device)
        print(self.device)
        logging.info(f"MODEL is loaded on {self.device}")

        # Loss function
        self.criterion = nn.CrossEntropyLoss()

        # Optimizer
        self.optimizer = optim.Adam(self.model.parameters(), lr=1e-4)

    def train_one_epoch(self, train_loader):

        self.model.train()

        running_loss = 0.0
        n_correct = 0
        n_total = 0

        for inputs, targets in train_loader:

            inputs = inputs.to(self.device)
            targets = targets.to(self.device)

            self.optimizer.zero_grad()

            # Forward propagation
            outputs = self.model(inputs)

            loss = self.criterion(
                outputs,
                targets
            )

            # Backpropagation
            loss.backward()

            self.optimizer.step()

            # Predictions
            _, predictions = torch.max(
                outputs,
                dim=1
            )

            running_loss += loss.item() * inputs.size(0)

            n_correct += (
                predictions == targets
            ).sum().item()

            n_total += targets.size(0)

        epoch_loss = running_loss / n_total
        epoch_accuracy = n_correct / n_total

        return epoch_loss, epoch_accuracy

    def validate_one_epoch(self, val_loader):

        self.model.eval()

        running_loss = 0.0
        n_correct = 0
        n_total = 0

        with torch.no_grad():

            for inputs, targets in val_loader:

                inputs = inputs.to(self.device)
                targets = targets.to(self.device)

                outputs = self.model(inputs)

                loss = self.criterion(
                    outputs,
                    targets
                )

                _, predictions = torch.max(
                    outputs,
                    dim=1
                )

                running_loss += loss.item() * inputs.size(0)

                n_correct += (
                    predictions == targets
                ).sum().item()

                n_total += targets.size(0)

        epoch_loss = running_loss / n_total
        epoch_accuracy = n_correct / n_total

        return epoch_loss, epoch_accuracy

    def initiate_model_training(self, train_loader, val_loader):

        best_val_loss = float("inf")

        history = {
            "train_loss": [],
            "train_accuracy": [],
            "validation_loss": [],
            "validation_accuracy": []
        }

        model_dir = MODEL_PATH
        model_dir.mkdir(parents=True, exist_ok=True)

        best_model_path = model_dir / "best_model.pth"
        last_model_path = model_dir / "last_model.pth"


        logging.info(f"MODEL TRAINING STARTED FOR {NUM_EPOCHS} EPOCHS")
        for epoch in range(NUM_EPOCHS):

            train_loss, train_acc = self.train_one_epoch(
                train_loader
            )

            val_loss, val_acc = self.validate_one_epoch(
                val_loader
            )

            history["train_loss"].append(train_loss)
            history["train_accuracy"].append(train_acc)

            history["validation_loss"].append(val_loss)
            history["validation_accuracy"].append(val_acc)

            logging.info(
                "Epoch [%d/%d] | "
                "Train Loss: %.4f | Train Acc: %.4f | "
                "Val Loss: %.4f | Val Acc: %.4f",

                epoch + 1,
                NUM_EPOCHS,
                train_loss,
                train_acc,
                val_loss,
                val_acc
            )

            # Save best validation checkpoint
            if val_loss < best_val_loss:

                best_val_loss = val_loss

                save_checkpoint(
                    self.model,
                    self.optimizer,
                    epoch + 1,
                    best_val_loss,
                    best_model_path
                )

            # Save latest checkpoint
            save_checkpoint(
                self.model,
                self.optimizer,
                epoch + 1,
                best_val_loss,
                last_model_path
            )

        logging.info(f"Model training completed and best model saved in {best_model_path} and last model at epoch {NUM_EPOCHS} saved in {last_model_path}")

        return {
            "history": history,
            "best_model_path": best_model_path
        }
