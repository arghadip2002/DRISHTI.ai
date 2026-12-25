import { useState } from 'react'
import { Brain, Menu, X } from 'lucide-react'
import { Link, NavLink } from 'react-router-dom'
import { useBackendStatus, type BackendStatus } from '../../hooks/useBackendStatus'

const NAV_LINKS = [
  { to: '/', label: 'Home' },
  { to: '/analyze', label: 'Analyze MRI' },
  { to: '/about', label: 'About' },
]

const STATUS_DISPLAY: Record<BackendStatus, { dot: string; text: string }> = {
  checking: { dot: 'bg-slate-400 animate-pulse', text: 'Checking API' },
  online: { dot: 'bg-emerald-500', text: 'API Online' },
  offline: { dot: 'bg-rose-500', text: 'API Offline' },
}

export function Header() {
  const [menuOpen, setMenuOpen] = useState(false)
  const status = useBackendStatus()
  const statusInfo = STATUS_DISPLAY[status]

  const linkClass = ({ isActive }: { isActive: boolean }) =>
    `rounded-lg px-3 py-2 text-sm font-medium transition-colors ${
      isActive
        ? 'bg-sky-50 text-sky-700'
        : 'text-slate-600 hover:bg-slate-100 hover:text-slate-900'
    }`

  return (
    <header className="sticky top-0 z-30 border-b border-slate-200 bg-white/90 backdrop-blur print:hidden">
      <div className="mx-auto flex h-16 max-w-6xl items-center justify-between px-4 sm:px-6">
        <Link to="/" className="flex items-center gap-2.5 text-slate-900">
          <span className="flex h-9 w-9 items-center justify-center rounded-lg bg-sky-700 text-white">
            <Brain className="h-5 w-5" />
          </span>
          <div className="leading-tight">
            <span className="block text-base font-bold tracking-tight">
              DRISHTI<span className="text-sky-700">.ai</span>
            </span>
            <span className="hidden text-[11px] text-slate-500 sm:block">
              Brain MRI Analysis
            </span>
          </div>
        </Link>

        <nav className="hidden items-center gap-1 md:flex" aria-label="Main">
          {NAV_LINKS.map((link) => (
            <NavLink key={link.to} to={link.to} className={linkClass} end={link.to === '/'}>
              {link.label}
            </NavLink>
          ))}
        </nav>

        <div className="flex items-center gap-3">
          <div
            className="hidden items-center gap-2 rounded-full border border-slate-200 bg-slate-50 px-3 py-1 text-xs font-medium text-slate-600 sm:flex"
            title="Node/Express backend health status"
          >
            <span className={`h-2 w-2 rounded-full ${statusInfo.dot}`} />
            {statusInfo.text}
          </div>

          <button
            type="button"
            className="cursor-pointer rounded-lg p-2 text-slate-600 hover:bg-slate-100 md:hidden"
            onClick={() => setMenuOpen((prev) => !prev)}
            aria-label="Toggle navigation menu"
          >
            {menuOpen ? <X className="h-5 w-5" /> : <Menu className="h-5 w-5" />}
          </button>
        </div>
      </div>

      {menuOpen && (
        <nav className="border-t border-slate-200 bg-white px-4 py-3 md:hidden" aria-label="Mobile">
          <div className="flex flex-col gap-1">
            {NAV_LINKS.map((link) => (
              <NavLink
                key={link.to}
                to={link.to}
                end={link.to === '/'}
                className={linkClass}
                onClick={() => setMenuOpen(false)}
              >
                {link.label}
              </NavLink>
            ))}
          </div>
        </nav>
      )}
    </header>
  )
}
