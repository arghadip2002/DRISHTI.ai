
import dotenv from "dotenv";

dotenv.config();

export const env = {
  PORT: Number(process.env.PORT) || 5000,

  NODE_ENV: process.env.NODE_ENV || "development",

  ML_SERVICE_URL:
    process.env.ML_SERVICE_URL || "http://localhost:8001",

  LLM_SERVICE_URL:
    process.env.LLM_SERVICE_URL || "http://localhost:8000",

  FRONTEND_URL:
    process.env.FRONTEND_URL || "http://localhost:5173"
};
