import { Request, Response, NextFunction } from "express";
import { runAnalysis } from "../workflow/analysisWorkflow";


export const analyzeMRI = async (
    req: Request,
    res: Response,
    next: NextFunction
) => {
    try {
        // Check MRI upload
        if (!req.file) {
            return res.status(400).json({
                success: false,
                message: "MRI image is required"
            });
        }

        // Extract patient information
        const patientInfo = {
            patient_id: req.body.patient_id,
            age: Number(req.body.age),
            gender: req.body.gender
        };

        // Execute workflow
        const result = await runAnalysis({
            file: req.file,
            patientInfo
        });

        // Send response
        return res.status(200).json({
            success: true,
            message: "Analysis completed successfully",
            data: result
        });

    } catch (error) {
        next(error);
    }
};