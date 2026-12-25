import { BarChart3 } from 'lucide-react'
import { TUMOR_CLASS_META } from '../../config/constants'
import type { TumorClass } from '../../types/analysis'
import { capitalize, formatPercent } from '../../utils/format'
import { Card } from '../ui/Card'

interface ProbabilityBarsProps {
  probabilities: Record<string, number>
  predictedClass: TumorClass
}

export function ProbabilityBars({
  probabilities,
  predictedClass,
}: ProbabilityBarsProps) {
  const sorted = Object.entries(probabilities).sort(([, a], [, b]) => b - a)

  return (
    <Card>
      <div className="mb-4 flex items-center gap-2">
        <BarChart3 className="h-4 w-4 text-sky-700" />
        <h3 className="text-base font-semibold text-slate-900">
          Class Probabilities
        </h3>
      </div>

      <div className="space-y-3.5">
        {sorted.map(([key, value]) => {
          const meta = TUMOR_CLASS_META[key as TumorClass]
          const isTop = key === predictedClass
          const widthPercent = Math.max(0, Math.min(100, value))

          return (
            <div key={key}>
              <div className="mb-1 flex items-center justify-between text-sm">
                <span
                  className={
                    isTop ? 'font-semibold text-slate-900' : 'text-slate-600'
                  }
                >
                  {meta ? meta.label : capitalize(key)}
                </span>
                <span
                  className={`tabular-nums ${
                    isTop ? 'font-semibold text-slate-900' : 'text-slate-500'
                  }`}
                >
                  {formatPercent(value)}
                </span>
              </div>
              <div className="h-2.5 w-full overflow-hidden rounded-full bg-slate-100">
                <div
                  className={`h-full rounded-full transition-all duration-500 ${
                    meta ? meta.barClass : 'bg-sky-600'
                  }`}
                  style={{ width: `${widthPercent}%` }}
                />
              </div>
            </div>
          )
        })}
      </div>
    </Card>
  )
}
