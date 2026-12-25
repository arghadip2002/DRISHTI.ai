
import { Request, Response, NextFunction } from "express";
import { z } from "zod";

import { generateReport } from "../services/llmService";

const reportRequestSchema = z.object({
  report_type: z.string().min(1),
  data: z.record(z.string(), z.unknown())
});

export const createReport = async (
  req: Request,
  res: Response,
  next: NextFunction
) => {
  try {
    const validation = reportRequestSchema.safeParse(req.body);

    if (!validation.success) {
      return res.status(400).json({
        success: false,
        message: "Invalid report request",
        errors: validation.error.issues
      });
    }

    const report = await generateReport(validation.data);

    return res.status(200).json({
      success: true,
      message: "Report generated successfully",
      data: report
    });

  } catch (error) {
    next(error);
  }
};
