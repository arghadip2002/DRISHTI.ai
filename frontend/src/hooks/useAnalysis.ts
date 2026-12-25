import { useCallback, useEffect, useRef, useState } from 'react'
import { submitMriAnalysis } from '../api/analysisApi'
import { ApiError } from '../api/client'
import type {
  AnalysisResult,
  Gender,
  PatientFormValues,
  ValidationErrors,
} from '../types/analysis'
import { validateAnalysisForm, validateMriFile } from '../utils/validation'

const INITIAL_PATIENT: PatientFormValues = {
  patientId: '',
  age: '',
  gender: '',
}

export type AnalysisStage = 'idle' | 'uploading' | 'predicting' | 'reporting'

export function useAnalysis() {
  const [patient, setPatient] = useState<PatientFormValues>(INITIAL_PATIENT)
  const [file, setFile] = useState<File | null>(null)
  const [previewUrl, setPreviewUrl] = useState<string | null>(null)
  const [fieldErrors, setFieldErrors] = useState<ValidationErrors>({})
  const [apiError, setApiError] = useState<string | null>(null)
  const [isLoading, setIsLoading] = useState(false)
  const [stage, setStage] = useState<AnalysisStage>('idle')
  const [result, setResult] = useState<AnalysisResult | null>(null)

  const previewUrlRef = useRef<string | null>(null)

  const replacePreviewUrl = useCallback((nextFile: File | null) => {
    if (previewUrlRef.current) {
      URL.revokeObjectURL(previewUrlRef.current)
      previewUrlRef.current = null
    }
    const nextUrl = nextFile ? URL.createObjectURL(nextFile) : null
    previewUrlRef.current = nextUrl
    setPreviewUrl(nextUrl)
  }, [])

  // Revoke any active object URL when the hook unmounts
  useEffect(() => {
    return () => {
      if (previewUrlRef.current) {
        URL.revokeObjectURL(previewUrlRef.current)
      }
    }
  }, [])

  // Advance visual progress steps during the single long-running backend request
  useEffect(() => {
    if (!isLoading) return
    const toPredict = window.setTimeout(() => setStage('predicting'), 800)
    const toReport = window.setTimeout(() => setStage('reporting'), 4500)
    return () => {
      window.clearTimeout(toPredict)
      window.clearTimeout(toReport)
    }
  }, [isLoading])

  const updatePatientField = useCallback(
    <K extends keyof PatientFormValues>(key: K, value: PatientFormValues[K]) => {
      setPatient((prev) => ({ ...prev, [key]: value }))
      setFieldErrors((prev) => ({ ...prev, [key]: undefined }))
    },
    [],
  )

  const selectFile = useCallback(
    (selected: File | null) => {
      const error = validateMriFile(selected)
      if (error && selected !== null) {
        setFieldErrors((prev) => ({ ...prev, file: error }))
        return
      }
      setFile(selected)
      replacePreviewUrl(selected)
      setFieldErrors((prev) => ({ ...prev, file: undefined }))
    },
    [replacePreviewUrl],
  )

  const submit = useCallback(async () => {
    setApiError(null)
    const errors = validateAnalysisForm(patient, file)
    if (Object.keys(errors).length > 0 || !file || !patient.gender) {
      setFieldErrors(errors)
      return
    }

    setIsLoading(true)
    setStage('uploading')
    try {
      const data = await submitMriAnalysis(file, {
        patient_id: patient.patientId.trim(),
        age: Number(patient.age),
        gender: patient.gender as Gender,
      })
      setResult(data)
    } catch (error) {
      if (error instanceof ApiError) {
        setApiError(error.message)
      } else {
        setApiError('Something went wrong while analyzing the scan. Please try again.')
      }
    } finally {
      setIsLoading(false)
      setStage('idle')
    }
  }, [file, patient])

  const reset = useCallback(() => {
    setPatient(INITIAL_PATIENT)
    setFile(null)
    replacePreviewUrl(null)
    setFieldErrors({})
    setApiError(null)
    setResult(null)
  }, [replacePreviewUrl])

  return {
    patient,
    file,
    previewUrl,
    fieldErrors,
    apiError,
    isLoading,
    stage,
    result,
    updatePatientField,
    selectFile,
    submit,
    reset,
  }
}
