
import { Request, Response, NextFunction } from "express";

import { predictMRI } from "../services/mlService";

export const createPrediction = async (
  req: Request,
  res: Response,
  next: NextFunction
) => {
  try {
    if (!req.file) {
      return res.status(400).json({
        success: false,
        message: "MRI image is required"
      });
    }

    const prediction = await predictMRI(req.file);

    return res.status(200).json({
      success: true,
      message: "MRI prediction completed successfully",
      data: prediction
    });

  } catch (error) {
    next(error);
  }
};
