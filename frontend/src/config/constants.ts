import type { TumorClass } from '../types/analysis'

export const UPLOAD_RULES = {
  MAX_SIZE_MB: 10,
  MAX_SIZE_BYTES: 10 * 1024 * 1024,
  ALLOWED_TYPES: ['image/jpeg', 'image/png'] as readonly string[],
  ACCEPT_ATTR: 'image/jpeg,image/png,.jpg,.jpeg,.png',
} as const

export const REQUEST_TIMEOUT_MS = 120_000

export interface ClassMeta {
  label: string
  shortDescription: string
  badgeClass: string
  barClass: string
  accentText: string
}

export const TUMOR_CLASS_META: Record<TumorClass, ClassMeta> = {
  glioma: {
    label: 'Glioma',
    shortDescription: 'Tumor arising from glial cells inside the brain or spinal cord.',
    badgeClass: 'bg-rose-50 text-rose-700 border-rose-200',
    barClass: 'bg-rose-500',
    accentText: 'text-rose-700',
  },
  meningioma: {
    label: 'Meningioma',
    shortDescription: 'Tumor developing in the meninges (protective layers around the brain).',
    badgeClass: 'bg-amber-50 text-amber-700 border-amber-200',
    barClass: 'bg-amber-500',
    accentText: 'text-amber-700',
  },
  pituitary: {
    label: 'Pituitary Tumor',
    shortDescription: 'Abnormal growth located in the pituitary gland at the brain base.',
    badgeClass: 'bg-violet-50 text-violet-700 border-violet-200',
    barClass: 'bg-violet-500',
    accentText: 'text-violet-700',
  },
  notumor: {
    label: 'No Tumor Detected',
    shortDescription: 'No tumor signature detected by the classification model.',
    badgeClass: 'bg-emerald-50 text-emerald-700 border-emerald-200',
    barClass: 'bg-emerald-500',
    accentText: 'text-emerald-700',
  },
}

export const MODEL_METRICS = {
  accuracy: 77.69,
  precision: 77.77,
  recall: 77.69,
  f1Score: 77.02,
  testSamples: 1600,
  perClass: [
    { key: 'glioma' as TumorClass, precision: 83.5, recall: 67.3, f1: 74.5, support: 400 },
    { key: 'meningioma' as TumorClass, precision: 71.3, recall: 58.5, f1: 64.3, support: 400 },
    { key: 'pituitary' as TumorClass, precision: 82.0, recall: 92.3, f1: 86.8, support: 400 },
    { key: 'notumor' as TumorClass, precision: 74.2, recall: 92.8, f1: 82.4, support: 400 },
  ],
} as const
