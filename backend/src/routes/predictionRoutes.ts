
import { Router } from "express";

import { upload } from "../middlewares/uploadMiddleware";
import { createPrediction } from "../controller/predictionController";

const predictionRoutes = Router();

predictionRoutes.post("/", upload.single("file"), createPrediction);

export default predictionRoutes;
