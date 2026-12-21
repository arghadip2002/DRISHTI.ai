
from pydantic import BaseModel, Field
from typing import Literal, Dict


class PredictionResponse(BaseModel):

    success: bool

    predicted_class: Literal[
        "glioma",
        "meningioma",
        "pituitary",
        "notumor"
    ]

    confidence: float = Field(
        ge=0.0,
        le=100.0,
        description="Prediction confidence between 0 and 100"
    )

    class_probabilities: Dict[str, float]


    message: str
