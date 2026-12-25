import { Router } from "express";

import { analyzeMRI } from "../controller/analysisController";
import { upload } from "../middlewares/uploadMiddleware";

const router = Router();

router.post(
    "/",
    upload.single("file"),
    analyzeMRI
);

export default router;