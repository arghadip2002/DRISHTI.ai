
import { Request, Response, NextFunction } from "express";
import multer from "multer";
import axios from "axios";

export const errorMiddleware = (
  error: any,
  req: Request,
  res: Response,
  next: NextFunction
) => {
  console.error(error);

  if (error instanceof multer.MulterError) {
    return res.status(400).json({
      success: false,
      message: error.message
    });
  }

  if (axios.isAxiosError(error)) {
    return res.status(
      error.response ? 502 : 503
    ).json({
      success: false,
      message: "ML service communication failed"
    });
  }

  return res.status(500).json({
    success: false,
    message: error.message || "Internal server error"
  });
};
