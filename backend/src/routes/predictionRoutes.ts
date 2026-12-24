
import { Router } from "express";

import { upload } from "../middlewares/uploadMiddleware";
import { createPrediction } from "../controller/predictionController";

const router = Router();

router.post("/", upload.single("file"), createPrediction);

export default router;
