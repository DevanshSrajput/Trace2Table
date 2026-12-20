import Link from "next/link";
import { ShieldCheck } from "lucide-react";

interface DemoBannerProps {
  compact?: boolean;
  backHref?: string;
  backLabel?: string;
}

export function DemoBanner({
  compact = false,
  backHref = "/",
  backLabel = "All QRs",
}: DemoBannerProps) {
  return (
    <header className="sticky top-0 z-30 border-b border-border bg-paper/95 backdrop-blur-xs">
      <div className="mx-auto flex max-w-5xl items-center justify-between gap-2 px-3 py-2.5 sm:px-4 sm:py-3">
        <div className="flex min-w-0 items-center gap-2">
          <Link
            href="/"
            className="inline-flex shrink-0 items-center gap-1.5 font-display text-base sm:text-lg font-semibold text-forest tracking-tight"
          >
            <ShieldCheck className="h-5 w-5 shrink-0 text-forest" aria-hidden="true" />
            <span>Trace2Table</span>
          </Link>
          <span className="inline-flex shrink-0 items-center rounded-full border border-clay/40 bg-oat px-2 py-0.5 text-[11px] sm:text-xs font-medium text-clay-text whitespace-nowrap">
            <span className="sm:hidden">Demo</span>
            <span className="hidden sm:inline">Illustrative Demo</span>
          </span>
        </div>

        <nav aria-label="Prototype navigation" className="flex shrink-0 items-center gap-1.5 sm:gap-2">
          {!compact && (
            <Link
              href={backHref}
              className="inline-flex min-h-[40px] items-center rounded-lg px-2.5 sm:px-3 py-1.5 text-xs sm:text-sm font-medium text-muted hover:bg-oat hover:text-ink transition-colors whitespace-nowrap"
            >
              {backLabel}
            </Link>
          )}
          <Link
            href="/admin"
            className="inline-flex min-h-[40px] items-center rounded-lg border border-border bg-paper px-2.5 sm:px-3 py-1.5 text-xs sm:text-sm font-medium text-ink hover:bg-oat transition-colors whitespace-nowrap"
          >
            Admin
          </Link>
        </nav>
      </div>
    </header>
  );
}
