
import axios from "axios";
import { env } from "../config/env";

interface ReportRequest {
  report_type: string;
  data: Record<string, unknown>;
}

export const generateReport = async (
  payload: ReportRequest
) => {
  const response = await axios.post(
    `${env.LLM_SERVICE_URL}/api/reports/generate`,
    payload,
    {
      headers: {
        "Content-Type": "application/json"
      },
      timeout: 120000
    }
  );

  return response.data;
};
