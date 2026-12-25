import { UserRound } from 'lucide-react'
import type { Gender, PatientFormValues, ValidationErrors } from '../../types/analysis'
import { Card } from '../ui/Card'

interface PatientFormProps {
  values: PatientFormValues
  errors: ValidationErrors
  disabled?: boolean
  onChange: <K extends keyof PatientFormValues>(
    key: K,
    value: PatientFormValues[K],
  ) => void
}

const INPUT_BASE =
  'w-full rounded-lg border bg-white px-3.5 py-2.5 text-sm text-slate-900 placeholder:text-slate-400 transition-colors focus:ring-2 focus:ring-sky-600/25 focus:border-sky-600 focus:outline-none disabled:bg-slate-50 disabled:text-slate-500'

export function PatientForm({
  values,
  errors,
  disabled = false,
  onChange,
}: PatientFormProps) {
  return (
    <Card>
      <div className="mb-4 flex items-center gap-2.5">
        <span className="flex h-8 w-8 items-center justify-center rounded-lg bg-sky-50 text-sky-700">
          <UserRound className="h-4 w-4" />
        </span>
        <div>
          <h2 className="text-base font-semibold text-slate-900">
            Patient Information
          </h2>
          <p className="text-xs text-slate-500">
            Included in the generated AI report context.
          </p>
        </div>
      </div>

      <div className="grid gap-4 sm:grid-cols-3">
        <div>
          <label
            htmlFor="patient-id"
            className="mb-1.5 block text-xs font-medium text-slate-700"
          >
            Patient ID
          </label>
          <input
            id="patient-id"
            type="text"
            placeholder="e.g. P-1042"
            value={values.patientId}
            disabled={disabled}
            onChange={(e) => onChange('patientId', e.target.value)}
            className={`${INPUT_BASE} ${
              errors.patientId ? 'border-rose-400' : 'border-slate-300'
            }`}
          />
          {errors.patientId && (
            <p className="mt-1 text-xs text-rose-600">{errors.patientId}</p>
          )}
        </div>

        <div>
          <label
            htmlFor="patient-age"
            className="mb-1.5 block text-xs font-medium text-slate-700"
          >
            Age (years)
          </label>
          <input
            id="patient-age"
            type="number"
            min={0}
            max={120}
            step={1}
            placeholder="e.g. 42"
            value={values.age}
            disabled={disabled}
            onChange={(e) => onChange('age', e.target.value)}
            className={`${INPUT_BASE} ${
              errors.age ? 'border-rose-400' : 'border-slate-300'
            }`}
          />
          {errors.age && (
            <p className="mt-1 text-xs text-rose-600">{errors.age}</p>
          )}
        </div>

        <div>
          <label
            htmlFor="patient-gender"
            className="mb-1.5 block text-xs font-medium text-slate-700"
          >
            Gender
          </label>
          <select
            id="patient-gender"
            value={values.gender}
            disabled={disabled}
            onChange={(e) => onChange('gender', e.target.value as Gender | '')}
            className={`${INPUT_BASE} ${
              errors.gender ? 'border-rose-400' : 'border-slate-300'
            }`}
          >
            <option value="">Select gender</option>
            <option value="male">Male</option>
            <option value="female">Female</option>
            <option value="other">Other</option>
          </select>
          {errors.gender && (
            <p className="mt-1 text-xs text-rose-600">{errors.gender}</p>
          )}
        </div>
      </div>
    </Card>
  )
}
