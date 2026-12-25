import { useState } from 'react'
import { Check, Copy, Download, FileText, Printer } from 'lucide-react'
import ReactMarkdown from 'react-markdown'
import { downloadTextFile } from '../../utils/format'
import { Button } from '../ui/Button'
import { Card } from '../ui/Card'

interface ReportViewerProps {
  report: string
  patientId: string
}

export function ReportViewer({ report, patientId }: ReportViewerProps) {
  const [copied, setCopied] = useState(false)

  const handleCopy = async () => {
    try {
      await navigator.clipboard.writeText(report)
      setCopied(true)
      window.setTimeout(() => setCopied(false), 2000)
    } catch {
      setCopied(false)
    }
  }

  const handleDownload = () => {
    const safeId = patientId.trim().replace(/[^a-zA-Z0-9_-]/g, '_') || 'patient'
    downloadTextFile(`drishti-report-${safeId}.md`, report)
  }

  return (
    <Card>
      <div className="mb-4 flex flex-wrap items-center justify-between gap-3 border-b border-slate-100 pb-4">
        <div className="flex items-center gap-2">
          <FileText className="h-4 w-4 text-sky-700" />
          <h3 className="text-base font-semibold text-slate-900">
            AI-Generated Clinical Report
          </h3>
        </div>

        <div className="flex flex-wrap gap-2 print:hidden">
          <Button variant="secondary" size="sm" onClick={handleCopy}>
            {copied ? (
              <>
                <Check className="h-3.5 w-3.5 text-emerald-600" />
                Copied
              </>
            ) : (
              <>
                <Copy className="h-3.5 w-3.5" />
                Copy
              </>
            )}
          </Button>
          <Button variant="secondary" size="sm" onClick={handleDownload}>
            <Download className="h-3.5 w-3.5" />
            Download
          </Button>
          <Button variant="secondary" size="sm" onClick={() => window.print()}>
            <Printer className="h-3.5 w-3.5" />
            Print
          </Button>
        </div>
      </div>

      <article className="report-prose">
        <ReactMarkdown>{report}</ReactMarkdown>
      </article>

      <p className="mt-6 rounded-lg border border-amber-200 bg-amber-50 px-3.5 py-2.5 text-xs text-amber-800">
        <strong>Medical Disclaimer:</strong> This report is AI-generated for
        research and decision-support purposes only. Always confirm findings
        with a qualified radiologist or neurologist.
      </p>
    </Card>
  )
}
