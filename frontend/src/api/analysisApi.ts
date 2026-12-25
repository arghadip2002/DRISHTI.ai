import { apiRequest } from './client'
import type {
  AnalysisResult,
  ApiResponse,
  HealthResponse,
  PatientInfo,
} from '../types/analysis'

export function checkBackendHealth(): Promise<HealthResponse> {
  return apiRequest<HealthResponse>('/api/health', { timeoutMs: 8000 })
}

export async function submitMriAnalysis(
  file: File,
  patient: PatientInfo,
): Promise<AnalysisResult> {
  const formData = new FormData()
  formData.append('file', file)
  formData.append('patient_id', patient.patient_id)
  formData.append('age', String(patient.age))
  formData.append('gender', patient.gender)

  const response = await apiRequest<ApiResponse<AnalysisResult>>(
    '/api/analysis_report',
    {
      method: 'POST',
      body: formData,
    },
  )

  return response.data
}
