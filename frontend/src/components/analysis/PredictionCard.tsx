import { Activity, UserRound } from 'lucide-react'
import { TUMOR_CLASS_META } from '../../config/constants'
import type { PatientInfo, PredictionData } from '../../types/analysis'
import { capitalize, formatPercent } from '../../utils/format'
import { Card } from '../ui/Card'

interface PredictionCardProps {
  patient: PatientInfo
  prediction: PredictionData
  previewUrl: string | null
}

export function PredictionCard({
  patient,
  prediction,
  previewUrl,
}: PredictionCardProps) {
  const meta = TUMOR_CLASS_META[prediction.predicted_class]

  return (
    <Card>
      <div className="flex flex-col gap-5 sm:flex-row sm:items-center">
        {previewUrl && (
          <div className="h-36 w-full shrink-0 overflow-hidden rounded-xl border border-slate-200 bg-slate-900 sm:h-32 sm:w-32">
            <img
              src={previewUrl}
              alt="Analyzed brain MRI scan"
              className="h-full w-full object-contain"
            />
          </div>
        )}

        <div className="flex-1">
          <div className="flex flex-wrap items-center gap-2">
            <span className="inline-flex items-center gap-1.5 text-xs font-medium tracking-wide text-slate-500 uppercase">
              <Activity className="h-3.5 w-3.5 text-sky-700" />
              Predicted Classification
            </span>
          </div>

          <div className="mt-2 flex flex-wrap items-baseline gap-3">
            <span
              className={`inline-flex items-center rounded-full border px-3.5 py-1 text-sm font-semibold ${meta.badgeClass}`}
            >
              {meta.label}
            </span>
            <span className="text-2xl font-bold text-slate-900 tabular-nums">
              {formatPercent(prediction.confidence)}
            </span>
            <span className="text-xs font-medium text-slate-500">confidence</span>
          </div>

          <p className="mt-2 text-sm text-slate-600">{meta.shortDescription}</p>

          <div className="mt-4 flex flex-wrap items-center gap-x-5 gap-y-1 border-t border-slate-100 pt-3 text-xs text-slate-600">
            <span className="inline-flex items-center gap-1.5">
              <UserRound className="h-3.5 w-3.5 text-slate-400" />
              <strong className="font-semibold text-slate-800">ID:</strong>{' '}
              {patient.patient_id}
            </span>
            <span>
              <strong className="font-semibold text-slate-800">Age:</strong>{' '}
              {patient.age}
            </span>
            <span>
              <strong className="font-semibold text-slate-800">Gender:</strong>{' '}
              {capitalize(patient.gender)}
            </span>
          </div>
        </div>
      </div>
    </Card>
  )
}
