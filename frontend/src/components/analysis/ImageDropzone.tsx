import { useRef, useState, type DragEvent } from 'react'
import { ImageUp, Trash2, UploadCloud } from 'lucide-react'
import { UPLOAD_RULES } from '../../config/constants'
import { formatFileSize } from '../../utils/format'
import { Card } from '../ui/Card'

interface ImageDropzoneProps {
  file: File | null
  previewUrl: string | null
  error?: string
  disabled?: boolean
  onSelectFile: (file: File | null) => void
}

export function ImageDropzone({
  file,
  previewUrl,
  error,
  disabled = false,
  onSelectFile,
}: ImageDropzoneProps) {
  const inputRef = useRef<HTMLInputElement>(null)
  const [isDragging, setIsDragging] = useState(false)

  const handleDrop = (event: DragEvent<HTMLDivElement>) => {
    event.preventDefault()
    setIsDragging(false)
    if (disabled) return
    const dropped = event.dataTransfer.files?.[0] ?? null
    if (dropped) onSelectFile(dropped)
  }

  const openPicker = () => {
    if (!disabled) inputRef.current?.click()
  }

  return (
    <Card>
      <div className="mb-4 flex items-center gap-2.5">
        <span className="flex h-8 w-8 items-center justify-center rounded-lg bg-sky-50 text-sky-700">
          <ImageUp className="h-4 w-4" />
        </span>
        <div>
          <h2 className="text-base font-semibold text-slate-900">
            Brain MRI Scan
          </h2>
          <p className="text-xs text-slate-500">
            Upload a clear JPG or PNG image (max {UPLOAD_RULES.MAX_SIZE_MB} MB).
          </p>
        </div>
      </div>

      <input
        ref={inputRef}
        type="file"
        accept={UPLOAD_RULES.ACCEPT_ATTR}
        disabled={disabled}
        className="hidden"
        onChange={(e) => {
          onSelectFile(e.target.files?.[0] ?? null)
          e.target.value = ''
        }}
      />

      {!file || !previewUrl ? (
        <div
          role="button"
          tabIndex={0}
          onClick={openPicker}
          onKeyDown={(e) => {
            if (e.key === 'Enter' || e.key === ' ') openPicker()
          }}
          onDragOver={(e) => {
            e.preventDefault()
            if (!disabled) setIsDragging(true)
          }}
          onDragLeave={() => setIsDragging(false)}
          onDrop={handleDrop}
          className={`flex cursor-pointer flex-col items-center justify-center rounded-xl border-2 border-dashed px-6 py-12 text-center transition-colors ${
            isDragging
              ? 'border-sky-500 bg-sky-50'
              : error
                ? 'border-rose-300 bg-rose-50/40'
                : 'border-slate-300 bg-slate-50/70 hover:border-sky-400 hover:bg-sky-50/40'
          }`}
        >
          <span className="mb-3 flex h-12 w-12 items-center justify-center rounded-full bg-white text-sky-700 shadow-xs">
            <UploadCloud className="h-6 w-6" />
          </span>
          <p className="text-sm font-medium text-slate-800">
            Drop your MRI image here, or{' '}
            <span className="text-sky-700 underline underline-offset-2">
              browse files
            </span>
          </p>
          <p className="mt-1 text-xs text-slate-500">
            Supported formats: JPG, JPEG, PNG — up to {UPLOAD_RULES.MAX_SIZE_MB} MB
          </p>
        </div>
      ) : (
        <div className="flex flex-col gap-4 rounded-xl border border-slate-200 bg-slate-50 p-4 sm:flex-row sm:items-center">
          <div className="h-40 w-full shrink-0 overflow-hidden rounded-lg border border-slate-200 bg-slate-900 sm:h-32 sm:w-32">
            <img
              src={previewUrl}
              alt="Selected MRI scan preview"
              className="h-full w-full object-contain"
            />
          </div>

          <div className="min-w-0 flex-1">
            <p className="truncate text-sm font-semibold text-slate-900">
              {file.name}
            </p>
            <p className="mt-0.5 text-xs text-slate-500">
              {formatFileSize(file.size)} · {file.type.replace('image/', '').toUpperCase()}
            </p>

            <div className="mt-4 flex flex-wrap gap-2">
              <button
                type="button"
                disabled={disabled}
                onClick={openPicker}
                className="cursor-pointer rounded-lg border border-slate-300 bg-white px-3 py-1.5 text-xs font-medium text-slate-700 transition-colors hover:bg-slate-100 disabled:opacity-50"
              >
                Replace Image
              </button>
              <button
                type="button"
                disabled={disabled}
                onClick={() => onSelectFile(null)}
                className="inline-flex cursor-pointer items-center gap-1 rounded-lg border border-rose-200 bg-white px-3 py-1.5 text-xs font-medium text-rose-600 transition-colors hover:bg-rose-50 disabled:opacity-50"
              >
                <Trash2 className="h-3.5 w-3.5" />
                Remove
              </button>
            </div>
          </div>
        </div>
      )}

      {error && <p className="mt-2 text-xs text-rose-600">{error}</p>}
    </Card>
  )
}
