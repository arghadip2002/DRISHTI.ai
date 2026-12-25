
import express from "express";
import cors from "cors";
import helmet from "helmet";
import morgan from "morgan";

import { env } from "./config/env";

import predictionRoutes from "./routes/predictionRoutes";
import reportRoutes from "./routes/reportRoutes";
import analysisRoutes from "./routes/analysisRoutes"

import { errorMiddleware } from "./middlewares/errorMiddlewares";


const app = express();

// MIDDLEWARES

// Security middleware
app.use(helmet());

// CORS configuration
app.use(
  cors({
    origin: env.FRONTEND_URL,
    credentials: true
  })
);

// Request logging
app.use(morgan("dev"));

// Parse JSON request bodies
app.use(express.json());

// Parse URL-encoded request bodies
app.use(express.urlencoded({ extended: true }));

// routes
app.use("/api/v1/predict", predictionRoutes);
app.use("/api/reports/generate", reportRoutes);
app.use("/api/analysis_report", analysisRoutes)

// error handling
app.use(errorMiddleware);


// Health check
app.get("/api/health", (req, res) => {
  res.status(200).json({
    success: true,
    message: "DRISHTI.ai Backend is running"
  });
});

export default app;
