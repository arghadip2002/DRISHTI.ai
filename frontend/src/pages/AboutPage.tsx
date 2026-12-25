import { Cpu, Database, Layers, Server, ShieldAlert } from 'lucide-react'
import { MODEL_METRICS, TUMOR_CLASS_META } from '../config/constants'
import { formatPercent } from '../utils/format'
import { Card } from '../components/ui/Card'

const SERVICES = [
  {
    icon: Layers,
    name: 'React + Tailwind Frontend',
    port: ':5173',
    role: 'Handles patient inputs, MRI upload preview, charts, and report display.',
  },
  {
    icon: Server,
    name: 'Node + Express Gateway',
    port: ':5000',
    role: 'Validates uploads and coordinates both Python microservices in one request.',
  },
  {
    icon: Cpu,
    name: 'ML Service (FastAPI + PyTorch)',
    port: ':8001',
    role: 'Classifies MRI images into 4 classes and returns confidence percentages.',
  },
  {
    icon: Database,
    name: 'LLM Report Service (LangChain + Gemini)',
    port: ':8000',
    role: 'Generates a structured markdown clinical summary from the prediction.',
  },
]

export function AboutPage() {
  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-2xl font-bold tracking-tight text-slate-900">
          About DRISHTI.ai
        </h1>
        <p className="mt-1 max-w-2xl text-sm text-slate-600">
          DRISHTI stands for <strong>Deep Residual-Inception System for Heatmap-guided
          Tumor Identification</strong>. It combines deep learning classification with
          automated report drafting.
        </p>
      </div>

      {/* Architecture */}
      <section>
        <h2 className="mb-4 text-lg font-semibold text-slate-900">
          System Architecture
        </h2>
        <div className="grid gap-4 sm:grid-cols-2">
          {SERVICES.map(({ icon: Icon, name, port, role }) => (
            <Card key={name} className="p-5">
              <div className="flex items-center justify-between gap-2">
                <div className="flex items-center gap-2.5">
                  <span className="flex h-8 w-8 items-center justify-center rounded-lg bg-sky-50 text-sky-700">
                    <Icon className="h-4 w-4" />
                  </span>
                  <h3 className="text-sm font-semibold text-slate-900">{name}</h3>
                </div>
                <code className="rounded bg-slate-100 px-2 py-0.5 text-xs text-slate-600">
                  {port}
                </code>
              </div>
              <p className="mt-2.5 text-sm text-slate-600">{role}</p>
            </Card>
          ))}
        </div>
      </section>

      {/* Model Metrics */}
      <section>
        <h2 className="mb-4 text-lg font-semibold text-slate-900">
          Evaluation Metrics ({MODEL_METRICS.testSamples.toLocaleString()} test MRI scans)
        </h2>

        <div className="grid grid-cols-2 gap-4 sm:grid-cols-4">
          {[
            { label: 'Accuracy', value: MODEL_METRICS.accuracy },
            { label: 'Precision (Macro)', value: MODEL_METRICS.precision },
            { label: 'Recall (Macro)', value: MODEL_METRICS.recall },
            { label: 'F1 Score (Macro)', value: MODEL_METRICS.f1Score },
          ].map((metric) => (
            <Card key={metric.label} className="p-4 text-center">
              <p className="text-xs font-medium text-slate-500">{metric.label}</p>
              <p className="mt-1 text-2xl font-bold text-sky-700 tabular-nums">
                {formatPercent(metric.value)}
              </p>
            </Card>
          ))}
        </div>

        <Card className="mt-4 overflow-x-auto p-0">
          <table className="w-full min-w-[480px] text-left text-sm">
            <thead className="border-b border-slate-200 bg-slate-50 text-xs font-semibold text-slate-600 uppercase">
              <tr>
                <th className="px-5 py-3">Class</th>
                <th className="px-5 py-3">Precision</th>
                <th className="px-5 py-3">Recall</th>
                <th className="px-5 py-3">F1 Score</th>
                <th className="px-5 py-3">Samples</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100">
              {MODEL_METRICS.perClass.map((row) => (
                <tr key={row.key}>
                  <td className="px-5 py-3 font-medium text-slate-900">
                    {TUMOR_CLASS_META[row.key].label}
                  </td>
                  <td className="px-5 py-3 text-slate-700 tabular-nums">
                    {row.precision.toFixed(1)}%
                  </td>
                  <td className="px-5 py-3 text-slate-700 tabular-nums">
                    {row.recall.toFixed(1)}%
                  </td>
                  <td className="px-5 py-3 text-slate-700 tabular-nums">
                    {row.f1.toFixed(1)}%
                  </td>
                  <td className="px-5 py-3 text-slate-500 tabular-nums">
                    {row.support}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </Card>
      </section>

      <div className="flex items-start gap-3 rounded-xl border border-amber-200 bg-amber-50 px-4 py-3.5 text-sm text-amber-900">
        <ShieldAlert className="mt-0.5 h-5 w-5 shrink-0 text-amber-600" />
        <p>
          <strong>Note:</strong> Grad-CAM heatmap visualization is not yet exposed
          by the ML API. Predictions and reports are intended strictly for educational
          and research use.
        </p>
      </div>
    </div>
  )
}
