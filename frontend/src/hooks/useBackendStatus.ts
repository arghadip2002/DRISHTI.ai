import { useEffect, useState } from 'react'
import { checkBackendHealth } from '../api/analysisApi'

export type BackendStatus = 'checking' | 'online' | 'offline'

export function useBackendStatus() {
  const [status, setStatus] = useState<BackendStatus>('checking')

  useEffect(() => {
    let active = true

    const check = () => {
      checkBackendHealth()
        .then(() => {
          if (active) setStatus('online')
        })
        .catch(() => {
          if (active) setStatus('offline')
        })
    }

    check()
    const intervalId = window.setInterval(check, 30_000)
    return () => {
      active = false
      window.clearInterval(intervalId)
    }
  }, [])

  return status
}
