
from fastapi import APIRouter, UploadFile, File, HTTPException
from starlette.concurrency import run_in_threadpool

from app.services.prediction_service import PredictionService
from app.schemas.prediction_schema import PredictionResponse

import tempfile
import os


router = APIRouter(
    prefix="/api/v1",
    tags=["Prediction"]
)

from functools import lru_cache
from fastapi import Depends


@lru_cache
def get_prediction_service():
    return PredictionService()
# prediction_service = PredictionService()


@router.post(
    "/predict",
    response_model=PredictionResponse
)

# async def predict_mri(file: UploadFile = File(...)):
async def predict_mri(
    file: UploadFile = File(...),
    prediction_service: PredictionService = Depends(get_prediction_service)
):

    temp_file_path = None

    try:

        # 1. Validate file extension
        allowed_extensions = {".jpg", ".jpeg", ".png"}

        extension = os.path.splitext(file.filename or "")[1].lower()

        if extension not in allowed_extensions:
            raise HTTPException(
                status_code=400,
                detail="Only JPG, JPEG and PNG images are allowed."
            )

        # 2. Read uploaded image
        contents = await file.read()

        if not contents:
            raise HTTPException(
                status_code=400,
                detail="Uploaded file is empty."
            )

        # 3. Save image temporarily
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=extension
        ) as temp_file:

            temp_file.write(contents)
            temp_file_path = temp_file.name

        # 4. Run prediction
        prediction = await run_in_threadpool(
            prediction_service.predict,
            temp_file_path
        )

        # 5. Return successful response
        return PredictionResponse(
            success=True,
            predicted_class=prediction["predicted_class"],
            confidence=prediction["confidence"],
            class_probabilities=prediction["class_probabilities"],
            message="Prediction completed successfully"
        )

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="An internal error occurred during prediction."
        )

    finally:

        # 6. Clean up temporary file
        if temp_file_path and os.path.exists(temp_file_path):
            os.remove(temp_file_path)

        await file.close()
