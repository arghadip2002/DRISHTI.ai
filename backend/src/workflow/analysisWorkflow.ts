import { predictMRI } from "../services/mlService";
import { generateReport } from "../services/llmService";


interface PatientInfo {
    patient_id: string;
    age: number;
    gender: string;
}


interface AnalysisInput {
    file: Express.Multer.File;
    patientInfo: PatientInfo;
}


export const runAnalysis = async ({
    file,
    patientInfo
}: AnalysisInput) => {

    // STEP 1: Get ML prediction
    const prediction = await predictMRI(file);


    // STEP 2: Prepare LLM payload
    const reportPayload = {
        report_type: "brain_tumor_prediction",
        data: {
            patient: patientInfo,
            prediction: prediction
        }
    };


    // STEP 3: Generate report
    const report = await generateReport(reportPayload);


    // STEP 4: Return combined result
    return {
        patient: patientInfo,
        prediction,
        report
    };
};