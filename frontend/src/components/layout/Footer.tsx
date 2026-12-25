export function Footer() {
  return (
    <footer className="border-t border-slate-200 bg-white print:hidden">
      <div className="mx-auto flex max-w-6xl flex-col items-center justify-between gap-2 px-4 py-5 text-center text-xs text-slate-500 sm:flex-row sm:px-6 sm:text-left">
        <p>
          <span className="font-semibold text-slate-700">DRISHTI.ai</span> — Deep
          Residual-Inception System for Heatmap-guided Tumor Identification
        </p>
        <p>For research &amp; educational support only. Not a medical diagnosis.</p>
      </div>
    </footer>
  )
}
