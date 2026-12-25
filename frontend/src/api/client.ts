import { ENV } from '../config/env'
import { REQUEST_TIMEOUT_MS } from '../config/constants'

export class ApiError extends Error {
  status: number

  constructor(message: string, status = 0) {
    super(message)
    this.name = 'ApiError'
    this.status = status
  }
}

interface RequestOptions {
  method?: 'GET' | 'POST'
  body?: BodyInit
  headers?: HeadersInit
  timeoutMs?: number
}

export async function apiRequest<T>(
  path: string,
  options: RequestOptions = {},
): Promise<T> {
  const { method = 'GET', body, headers, timeoutMs = REQUEST_TIMEOUT_MS } = options
  const controller = new AbortController()
  const timeoutId = window.setTimeout(() => controller.abort(), timeoutMs)

  try {
    const response = await fetch(`${ENV.API_BASE_URL}${path}`, {
      method,
      body,
      headers,
      signal: controller.signal,
    })

    const payload = await response.json().catch(() => null)

    if (!response.ok) {
      const serverMessage =
        payload && typeof payload === 'object' && 'message' in payload
          ? String(payload.message)
          : `Request failed with status ${response.status}`
      throw new ApiError(serverMessage, response.status)
    }

    return payload as T
  } catch (error) {
    if (error instanceof ApiError) {
      throw error
    }
    if (error instanceof DOMException && error.name === 'AbortError') {
      throw new ApiError('Request timed out. Please try again in a moment.', 408)
    }
    throw new ApiError(
      'Unable to reach the backend server. Make sure it is running on port 5000.',
      0,
    )
  } finally {
    window.clearTimeout(timeoutId)
  }
}
