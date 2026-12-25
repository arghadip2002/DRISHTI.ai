import { ArrowRight, BrainCircuit, FileCheck2, ShieldAlert, Upload } from 'lucide-react'
import { Link } from 'react-router-dom'
import { TUMOR_CLASS_META } from '../config/constants'
import type { TumorClass } from '../types/analysis'
import { Card } from '../components/ui/Card'

const WORKFLOW_STEPS = [
  {
    icon: Upload,
    title: '1. Upload MRI & Info',
    description:
      'Add a brain MRI scan (JPG/PNG) along with basic patient ID, age, and gender.',
  },
  {
    icon: BrainCircuit,
    title: '2. AI Classification',
    description:
      'The PyTorch model scores the scan across glioma, meningioma, pituitary, and no tumor.',
  },
  {
    icon: FileCheck2,
    title: '3. Structured Report',
    description:
      'The LLM service turns the prediction into a clear, readable report you can copy or print.',
  },
]

const CLASSES: TumorClass[] = ['glioma', 'meningioma', 'pituitary', 'notumor']

export function HomePage() {
  return (
    <div className="space-y-14">
      {/* Hero */}
      <section className="rounded-2xl border border-slate-200 bg-white px-6 py-12 text-center shadow-xs sm:px-10 sm:py-16">
        <span className="inline-flex items-center rounded-full border border-sky-200 bg-sky-50 px-3 py-1 text-xs font-semibold text-sky-700">
          Deep Residual-Inception Brain MRI System
        </span>
        <h1 className="mx-auto mt-5 max-w-3xl text-3xl font-bold tracking-tight text-slate-900 sm:text-5xl">
          Fast, Clear Brain Tumor Analysis &amp; AI Reporting
        </h1>
        <p className="mx-auto mt-4 max-w-2xl text-base leading-relaxed text-slate-600">
          Upload a brain MRI scan to classify it into four categories and generate
          an organized clinical summary — powered by FastAPI, PyTorch, and Gemini.
        </p>

        <div className="mt-8 flex flex-wrap items-center justify-center gap-3">
          <Link
            to="/analyze"
            className="inline-flex items-center gap-2 rounded-lg bg-sky-700 px-6 py-3 text-sm font-semibold text-white shadow-xs transition-colors hover:bg-sky-800"
          >
            Start MRI Analysis
            <ArrowRight className="h-4 w-4" />
          </Link>
          <Link
            to="/about"
            className="inline-flex items-center rounded-lg border border-slate-300 bg-white px-6 py-3 text-sm font-semibold text-slate-700 transition-colors hover:bg-slate-50"
          >
            How It Works
          </Link>
        </div>
      </section>

      {/* How It Works */}
      <section>
        <div className="mb-6">
          <h2 className="text-xl font-bold text-slate-900">How DRISHTI.ai Works</h2>
          <p className="mt-1 text-sm text-slate-600">
            Three simple steps from MRI upload to structured report.
          </p>
        </div>

        <div className="grid gap-5 md:grid-cols-3">
          {WORKFLOW_STEPS.map(({ icon: Icon, title, description }) => (
            <Card key={title}>
              <span className="mb-4 flex h-10 w-10 items-center justify-center rounded-lg bg-sky-50 text-sky-700">
                <Icon className="h-5 w-5" />
              </span>
              <h3 className="text-base font-semibold text-slate-900">{title}</h3>
              <p className="mt-1.5 text-sm leading-relaxed text-slate-600">
                {description}
              </p>
            </Card>
          ))}
        </div>
      </section>

      {/* Supported Classes */}
      <section>
        <div className="mb-6">
          <h2 className="text-xl font-bold text-slate-900">Supported Classifications</h2>
          <p className="mt-1 text-sm text-slate-600">
            The model outputs confidence percentages for all four MRI categories.
          </p>
        </div>

        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
          {CLASSES.map((key) => {
            const meta = TUMOR_CLASS_META[key]
            return (
              <Card key={key} className="p-5">
                <span
                  className={`inline-flex rounded-full border px-2.5 py-0.5 text-xs font-semibold ${meta.badgeClass}`}
                >
                  {meta.label}
                </span>
                <p className="mt-3 text-sm leading-relaxed text-slate-600">
                  {meta.shortDescription}
                </p>
              </Card>
            )
          })}
        </div>
      </section>

      {/* Disclaimer */}
      <div className="flex items-start gap-3 rounded-xl border border-amber-200 bg-amber-50 px-4 py-3.5 text-sm text-amber-900">
        <ShieldAlert className="mt-0.5 h-5 w-5 shrink-0 text-amber-600" />
        <p>
          <strong>Research Tool Only:</strong> DRISHTI.ai assists with learning and
          research workflows. It is <em>not</em> a medical device and must not replace
          a qualified doctor&apos;s diagnosis.
        </p>
      </div>
    </div>
  )
}
