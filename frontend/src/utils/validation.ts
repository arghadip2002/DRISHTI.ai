import { UPLOAD_RULES } from '../config/constants'
import type { PatientFormValues, ValidationErrors } from '../types/analysis'

export function validateMriFile(file: File | null): string | undefined {
  if (!file) {
    return 'Please upload a brain MRI image (JPG or PNG).'
  }
  if (!UPLOAD_RULES.ALLOWED_TYPES.includes(file.type)) {
    return 'Only JPG and PNG images are allowed.'
  }
  if (file.size === 0) {
    return 'The selected file is empty.'
  }
  if (file.size > UPLOAD_RULES.MAX_SIZE_BYTES) {
    return `File is too large. Maximum allowed size is ${UPLOAD_RULES.MAX_SIZE_MB} MB.`
  }
  return undefined
}

export function validateAnalysisForm(
  patient: PatientFormValues,
  file: File | null,
): ValidationErrors {
  const errors: ValidationErrors = {}

  if (!patient.patientId.trim()) {
    errors.patientId = 'Patient ID is required.'
  }

  const ageNumber = Number(patient.age)
  if (!patient.age.trim()) {
    errors.age = 'Age is required.'
  } else if (!Number.isInteger(ageNumber) || ageNumber < 0 || ageNumber > 120) {
    errors.age = 'Enter a valid whole number between 0 and 120.'
  }

  if (!patient.gender) {
    errors.gender = 'Please select a gender.'
  }

  const fileError = validateMriFile(file)
  if (fileError) {
    errors.file = fileError
  }

  return errors
}
