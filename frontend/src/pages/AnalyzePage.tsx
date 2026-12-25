import { RotateCcw, Sparkles } from 'lucide-react'
import { ImageDropzone } from '../components/analysis/ImageDropzone'
import { PatientForm } from '../components/analysis/PatientForm'
import { PredictionCard } from '../components/analysis/PredictionCard'
import { ProbabilityBars } from '../components/analysis/ProbabilityBars'
import { ReportViewer } from '../components/analysis/ReportViewer'
import { Button } from '../components/ui/Button'
import { ErrorBanner } from '../components/ui/ErrorBanner'
import { Loader } from '../components/ui/Loader'
import { useAnalysis } from '../hooks/useAnalysis'

export function AnalyzePage() {
  const {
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
  } = useAnalysis()

  if (result) {
    return (
      <div className="space-y-6">
        <div className="flex flex-wrap items-center justify-between gap-3 print:hidden">
          <div>
            <h1 className="text-2xl font-bold tracking-tight text-slate-900">
              Analysis Results
            </h1>
            <p className="mt-0.5 text-sm text-slate-600">
              Review the tumor prediction, class probabilities, and AI report.
            </p>
          </div>
          <Button variant="secondary" onClick={reset}>
            <RotateCcw className="h-4 w-4" />
            Analyze Another Scan
          </Button>
        </div>

        <PredictionCard
          patient={result.patient}
          prediction={result.prediction}
          previewUrl={previewUrl}
        />

        <div className="grid gap-6 lg:grid-cols-3">
          <div className="lg:col-span-1">
            <ProbabilityBars
              probabilities={result.prediction.class_probabilities}
              predictedClass={result.prediction.predicted_class}
            />
          </div>
          <div className="lg:col-span-2">
            <ReportViewer
              report={result.report.report}
              patientId={result.patient.patient_id}
            />
          </div>
        </div>
      </div>
    )
  }

  return (
    <div className="mx-auto max-w-3xl space-y-6">
      <div>
        <h1 className="text-2xl font-bold tracking-tight text-slate-900">
          Analyze Brain MRI
        </h1>
        <p className="mt-1 text-sm text-slate-600">
          Fill in patient details and upload a brain MRI image to generate a
          classification and structured report.
        </p>
      </div>

      {apiError && <ErrorBanner message={apiError} />}

      {isLoading ? (
        <Loader stage={stage} />
      ) : (
        <form
          className="space-y-6"
          onSubmit={(e) => {
            e.preventDefault()
            void submit()
          }}
        >
          <PatientForm
            values={patient}
            errors={fieldErrors}
            onChange={updatePatientField}
          />

          <ImageDropzone
            file={file}
            previewUrl={previewUrl}
            error={fieldErrors.file}
            onSelectFile={selectFile}
          />

          <div className="flex flex-wrap items-center justify-end gap-3">
            <Button type="button" variant="ghost" onClick={reset}>
              Clear Form
            </Button>
            <Button type="submit" size="lg">
              <Sparkles className="h-4 w-4" />
              Run Analysis &amp; Generate Report
            </Button>
          </div>
        </form>
      )}
    </div>
  )
}
