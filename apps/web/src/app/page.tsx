import { ArrowRight, BarChart3, QrCode, ShieldAlert } from "lucide-react";
import Link from "next/link";

import { DemoBanner } from "@/components/DemoBanner";
import { fetchProducts } from "@/lib/api";

const DEMO_QR_CARDS = [
  {
    code: "DEMO-QR-TOOR-001",
    batch: "DEMO-BATCH-001",
    slug: "organic-toor-dal",
    title: "Organic Toor Dal (Demo)",
    subtitle: "1 kg Kraft Pouch · Active QR + Illustrative PDF Report",
  },
  {
    code: "DEMO-QR-MOONG-001",
    batch: "DEMO-BATCH-002",
    slug: "organic-moong-dal",
    title: "Organic Moong Dal (Demo)",
    subtitle: "500 g Kraft Pouch · Active QR + Illustrative PDF Report",
  },
  {
    code: "DEMO-QR-RICE-001",
    batch: "DEMO-BATCH-003",
    slug: "organic-brown-rice",
    title: "Organic Brown Rice (Demo)",
    subtitle: "1 kg Kraft Pouch · Active QR + Illustrative PDF Report",
  },
];

export default async function HomePage() {
  let apiOnline = true;
  try {
    await fetchProducts();
  } catch {
    apiOnline = false;
  }

  return (
    <div className="min-h-screen">
      <DemoBanner compact />

      <main className="mx-auto max-w-4xl space-y-6 sm:space-y-8 px-4 py-6 sm:py-12">
        <section className="space-y-3 sm:space-y-4">
          <p className="text-xs font-semibold uppercase tracking-widest text-leaf-text">
            CEO Prototype Launcher · Synthetic Demo Data Only
          </p>
          <h1 className="font-display text-2xl sm:text-4xl text-ink leading-tight">
            Make product transparency the beginning of a useful customer relationship.
          </h1>
          <p className="max-w-2xl text-sm sm:text-base leading-relaxed text-muted">
            Select a synthetic pack QR route below to walk through the mobile-first post-purchase
            experience: immediate batch &amp; report access without consent gating, optional recipe
            discovery, explicit WhatsApp opt-in, simulated reorder, and event-derived analytics.
          </p>
        </section>

        {!apiOnline && (
          <div
            role="alert"
            className="flex items-start gap-3 rounded-2xl border border-clay/50 bg-paper p-4 text-sm text-clay-text"
          >
            <ShieldAlert className="mt-0.5 h-5 w-5 shrink-0" aria-hidden="true" />
            <div>
              <p className="font-semibold">Backend API not reachable at NEXT_PUBLIC_API_BASE_URL</p>
              <p className="mt-0.5 text-muted">
                Start the FastAPI server on port 8000 (`uv run uvicorn app.main:app --reload`) to
                load live demo QR routes and analytics.
              </p>
            </div>
          </div>
        )}

        <section aria-labelledby="qr-routes-heading" className="space-y-4">
          <div className="flex items-center justify-between">
            <h2 id="qr-routes-heading" className="font-display text-2xl text-ink">
              Sample Pack QR Journeys
            </h2>
            <QrCode className="h-5 w-5 text-forest" aria-hidden="true" />
          </div>

          <div className="grid grid-cols-1 gap-4 sm:grid-cols-3">
            {DEMO_QR_CARDS.map((card) => (
              <Link
                key={card.code}
                href={`/q/${card.code}`}
                className="flex flex-col justify-between rounded-2xl border border-border bg-paper p-5 hover:border-forest transition-colors"
              >
                <div>
                  <span className="inline-block rounded-full border border-border bg-oat px-2.5 py-0.5 font-mono text-xs text-ink">
                    {card.code}
                  </span>
                  <h3 className="mt-3 font-display text-xl text-ink">{card.title}</h3>
                  <p className="mt-1 text-xs leading-relaxed text-muted">{card.subtitle}</p>
                </div>
                <span className="mt-5 inline-flex items-center gap-1.5 text-sm font-semibold text-forest">
                  Open QR landing
                  <ArrowRight className="h-4 w-4" aria-hidden="true" />
                </span>
              </Link>
            ))}
          </div>
        </section>

        <section className="grid grid-cols-1 gap-4 sm:grid-cols-2">
          <Link
            href="/q/DEMO-QR-RETIRED-001"
            className="flex items-center justify-between rounded-2xl border border-border bg-paper p-5 hover:border-clay transition-colors"
          >
            <div>
              <p className="font-semibold text-ink">Test Retired / Invalid QR State</p>
              <p className="mt-0.5 text-xs text-muted">
                Verifies calm recovery UI on <span className="font-mono">DEMO-QR-RETIRED-001</span>
              </p>
            </div>
            <ArrowRight className="h-5 w-5 shrink-0 text-muted" aria-hidden="true" />
          </Link>

          <Link
            href="/admin"
            className="flex items-center justify-between rounded-2xl border border-forest/30 bg-paper p-5 hover:border-forest transition-colors"
          >
            <div className="flex items-center gap-3">
              <BarChart3 className="h-6 w-6 shrink-0 text-forest" aria-hidden="true" />
              <div>
                <p className="font-semibold text-ink">Open Engagement Dashboard</p>
                <p className="mt-0.5 text-xs text-muted">
                  Event-derived funnel, product breakdown &amp; recent session feed
                </p>
              </div>
            </div>
            <ArrowRight className="h-5 w-5 shrink-0 text-forest" aria-hidden="true" />
          </Link>
        </section>
      </main>
    </div>
  );
}
