
import { Router } from "express";

import { createReport } from "../controller/reportController";

const reportRoutes = Router();

reportRoutes.post("/", createReport);

export default reportRoutes;
