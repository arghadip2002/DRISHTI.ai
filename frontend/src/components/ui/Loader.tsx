import { CheckCircle2, Loader2 } from 'lucide-react'
import type { AnalysisStage } from '../../hooks/useAnalysis'
import { Card } from './Card'

const STEPS: { id: AnalysisStage; label: string; detail: string }[] = [
  {
    id: 'uploading',
    label: 'Uploading MRI scan',
    detail: 'Sending image and patient details securely to backend.',
  },
  {
    id: 'predicting',
    label: 'Running ML classification',
    detail: 'Evaluating MRI with the PyTorch tumor classifier.',
  },
  {
    id: 'reporting',
    label: 'Generating AI report',
    detail: 'Drafting a structured clinical summary via LLM service.',
  },
]

const STAGE_ORDER: Record<AnalysisStage, number> = {
  idle: -1,
  uploading: 0,
  predicting: 1,
  reporting: 2,
}

interface LoaderProps {
  stage: AnalysisStage
}

export function Loader({ stage }: LoaderProps) {
  const currentIndex = STAGE_ORDER[stage]

  return (
    <Card className="mx-auto max-w-xl">
      <div className="mb-5 text-center">
        <div className="mx-auto mb-3 flex h-12 w-12 items-center justify-center rounded-full bg-sky-50 text-sky-700">
          <Loader2 className="h-6 w-6 animate-spin" />
        </div>
        <h2 className="text-lg font-semibold text-slate-900">
          Analyzing Brain MRI
        </h2>
        <p className="mt-1 text-sm text-slate-500">
          This may take 15–60 seconds while ML and LLM services process the scan.
        </p>
      </div>

      <ol className="space-y-3">
        {STEPS.map((step, index) => {
          const isDone = index < currentIndex
          const isActive = index === currentIndex
          return (
            <li
              key={step.id}
              className={`flex items-start gap-3 rounded-lg border px-4 py-3 transition-colors ${
                isActive
                  ? 'border-sky-200 bg-sky-50/70'
                  : isDone
                    ? 'border-emerald-200 bg-emerald-50/40'
                    : 'border-slate-100 bg-slate-50/60'
              }`}
            >
              {isDone ? (
                <CheckCircle2 className="mt-0.5 h-5 w-5 shrink-0 text-emerald-600" />
              ) : isActive ? (
                <Loader2 className="mt-0.5 h-5 w-5 shrink-0 animate-spin text-sky-700" />
              ) : (
                <span className="mt-1 h-4 w-4 shrink-0 rounded-full border-2 border-slate-300" />
              )}
              <div>
                <p
                  className={`text-sm font-medium ${
                    isActive
                      ? 'text-sky-900'
                      : isDone
                        ? 'text-emerald-900'
                        : 'text-slate-500'
                  }`}
                >
                  {step.label}
                </p>
                <p className="text-xs text-slate-500">{step.detail}</p>
              </div>
            </li>
          )
        })}
      </ol>
    </Card>
  )
}
