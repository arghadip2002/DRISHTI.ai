export type TumorClass = 'glioma' | 'meningioma' | 'pituitary' | 'notumor'

export type Gender = 'male' | 'female' | 'other'

export interface PatientInfo {
  patient_id: string
  age: number
  gender: Gender
}

export interface PatientFormValues {
  patientId: string
  age: string
  gender: Gender | ''
}

export interface PredictionData {
  success: boolean
  predicted_class: TumorClass
  confidence: number
  class_probabilities: Record<string, number>
  message: string
}

export interface ReportData {
  status: string
  report: string
}

export interface AnalysisResult {
  patient: PatientInfo
  prediction: PredictionData
  report: ReportData
}

export interface ApiResponse<T> {
  success: boolean
  message: string
  data: T
}

export interface HealthResponse {
  success: boolean
  message: string
}

export type ValidationErrors = Partial<Record<'patientId' | 'age' | 'gender' | 'file', string>>
