"use client";

import { Activity, BarChart3, FileText, RefreshCw, ShieldAlert } from "lucide-react";
import { useCallback, useEffect, useState } from "react";

import { fetchAdminEvents, fetchAdminOverview } from "@/lib/api";
import type {
  AdminOverviewResponse,
  EventRecordResponse,
  ProductSummary,
} from "@/lib/types";

interface AdminDashboardClientProps {
  initialOverview: AdminOverviewResponse;
  initialEvents: EventRecordResponse[];
  products: ProductSummary[];
}

export function AdminDashboardClient({
  initialOverview,
  initialEvents,
  products,
}: AdminDashboardClientProps) {
  const [overview, setOverview] = useState(initialOverview);
  const [events, setEvents] = useState(initialEvents);
  const [selectedProductId, setSelectedProductId] = useState("");
  const [days, setDays] = useState(30);
  const [loading, setLoading] = useState(false);

  const refreshData = useCallback(async (nextProductId: string, nextDays: number) => {
    setLoading(true);
    try {
      const [ov, ev] = await Promise.all([
        fetchAdminOverview({
          days: nextDays,
          product_id: nextProductId || undefined,
        }),
        fetchAdminEvents({
          product_id: nextProductId || undefined,
          limit: 20,
        }),
      ]);
      setOverview(ov);
      setEvents(ev);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    void refreshData(selectedProductId, days);
  }, [selectedProductId, days, refreshData]);

  const maxFunnelCount = Math.max(1, ...overview.funnel.map((s) => s.count));

  return (
    <main className="mx-auto max-w-5xl space-y-6 px-4 py-6 pb-16">
      <div className="flex flex-col gap-4 sm:flex-row sm:items-end sm:justify-between">
        <div>
          <p className="text-xs font-semibold uppercase tracking-wider text-leaf-text">
            Read-Only Demo Analytics
          </p>
          <h1 className="mt-1 font-display text-3xl text-ink">QR Engagement Dashboard</h1>
        </div>

        {/* P1 Filters */}
        <div className="grid grid-cols-1 gap-2 min-[400px]:grid-cols-[1fr_auto_auto] sm:flex sm:flex-wrap sm:items-center sm:gap-2.5">
          <div className="min-w-0">
            <label htmlFor="admin-product-filter" className="sr-only">
              Filter by product
            </label>
            <select
              id="admin-product-filter"
              value={selectedProductId}
              onChange={(e) => setSelectedProductId(e.target.value)}
              className="min-h-[44px] w-full min-w-0 rounded-xl border border-border bg-paper px-3 text-base sm:text-sm text-ink"
            >
              <option value="">All synthetic products</option>
              {products.map((p) => (
                <option key={p.id} value={p.id}>
                  {p.name}
                </option>
              ))}
            </select>
          </div>

          <div className="flex gap-2">
            <div className="flex-1 sm:flex-none">
              <label htmlFor="admin-days-filter" className="sr-only">
                Date range
              </label>
              <select
                id="admin-days-filter"
                value={days}
                onChange={(e) => setDays(Number(e.target.value))}
                className="min-h-[44px] w-full rounded-xl border border-border bg-paper px-3 text-base sm:text-sm text-ink"
              >
                <option value={7}>Last 7 days</option>
                <option value={30}>Last 30 days</option>
                <option value={90}>Last 90 days</option>
              </select>
            </div>

            <button
              type="button"
              onClick={() => refreshData(selectedProductId, days)}
              disabled={loading}
              className="inline-flex min-h-[44px] items-center justify-center gap-1.5 rounded-xl border border-border bg-paper px-3.5 text-sm font-medium text-ink hover:bg-oat shrink-0"
            >
              <RefreshCw className={`h-4 w-4 ${loading ? "animate-spin" : ""}`} aria-hidden="true" />
              Refresh
            </button>
          </div>
        </div>
      </div>

      <div className="rounded-2xl border border-clay/40 bg-paper px-4 py-3 text-xs leading-relaxed text-ink">
        <p className="flex items-start gap-2">
          <ShieldAlert className="mt-0.5 h-4 w-4 shrink-0 text-clay-text" aria-hidden="true" />
          <span>
            <strong className="text-clay-text">Illustrative Demo Metrics:</strong>{" "}
            {overview.methodology_notice}
          </span>
        </p>
      </div>

      {/* KPI Summary Cards */}
      <section aria-label="Engagement summary KPIs" className="grid grid-cols-2 gap-3 sm:grid-cols-4">
        <div className="rounded-2xl border border-border bg-paper p-4">
          <p className="text-xs text-muted">QR Landings</p>
          <p className="mt-1 font-display text-3xl text-ink">{overview.kpis.qr_landings}</p>
        </div>
        <div className="rounded-2xl border border-border bg-paper p-4">
          <p className="text-xs text-muted">Report Opens</p>
          <p className="mt-1 font-display text-3xl text-forest">{overview.kpis.report_opens}</p>
        </div>
        <div className="rounded-2xl border border-border bg-paper p-4">
          <p className="text-xs text-muted">WhatsApp Opt-ins</p>
          <p className="mt-1 font-display text-3xl text-ink">{overview.kpis.whatsapp_opt_ins}</p>
        </div>
        <div className="rounded-2xl border border-border bg-paper p-4">
          <p className="text-xs text-muted">Simulated Checkouts</p>
          <p className="mt-1 font-display text-3xl text-ink">
            {overview.kpis.simulated_checkouts}
          </p>
        </div>
      </section>

      {/* Funnel & Product Breakdown */}
      <div className="grid grid-cols-1 gap-5 lg:grid-cols-2">
        <section
          aria-labelledby="funnel-heading"
          className="rounded-2xl border border-border bg-paper p-5 space-y-4"
        >
          <div className="flex items-center justify-between">
            <h2 id="funnel-heading" className="font-display text-xl text-ink">
              QR-to-Engagement Funnel
            </h2>
            <BarChart3 className="h-5 w-5 text-forest" aria-hidden="true" />
          </div>

          <div className="space-y-3">
            {overview.funnel.map((step) => {
              const pct = Math.max(4, Math.round((step.count / maxFunnelCount) * 100));
              return (
                <div key={step.event_name} className="space-y-1">
                  <div className="flex items-center justify-between text-sm">
                    <span className="text-ink">{step.label}</span>
                    <span className="font-mono font-semibold text-ink">{step.count}</span>
                  </div>
                  <div className="h-2.5 w-full overflow-hidden rounded-full bg-oat">
                    <div
                      className="h-full rounded-full bg-forest transition-all duration-300"
                      style={{ width: `${step.count === 0 ? 0 : pct}%` }}
                    />
                  </div>
                </div>
              );
            })}
          </div>
        </section>

        <section
          aria-labelledby="product-perf-heading"
          className="rounded-2xl border border-border bg-paper p-5 space-y-4"
        >
          <div className="flex items-center justify-between">
            <h2 id="product-perf-heading" className="font-display text-xl text-ink">
              Product &amp; Batch Activity
            </h2>
            <FileText className="h-5 w-5 text-forest" aria-hidden="true" />
          </div>

          {/* Mobile stacked cards (<640px) — avoids horizontal table scrolling on phones */}
          <div className="space-y-3 sm:hidden">
            {overview.products.map((row) => (
              <div
                key={row.product_id}
                className="rounded-xl border border-border bg-oat/55 p-3.5 space-y-2.5"
              >
                <div>
                  <p className="font-medium text-ink">{row.product_name}</p>
                  <p className="font-mono text-xs text-muted">{row.batch_codes.join(", ")}</p>
                </div>
                <dl className="grid grid-cols-2 gap-2 text-xs">
                  <div className="flex items-center justify-between rounded-lg bg-paper px-2.5 py-1.5 border border-border/70">
                    <dt className="text-muted">Scans</dt>
                    <dd className="font-mono font-semibold text-ink">{row.qr_sessions}</dd>
                  </div>
                  <div className="flex items-center justify-between rounded-lg bg-paper px-2.5 py-1.5 border border-border/70">
                    <dt className="text-muted">Reports</dt>
                    <dd className="font-mono font-semibold text-ink">{row.report_opens}</dd>
                  </div>
                  <div className="flex items-center justify-between rounded-lg bg-paper px-2.5 py-1.5 border border-border/70">
                    <dt className="text-muted">Opt-ins</dt>
                    <dd className="font-mono font-semibold text-ink">{row.opt_ins}</dd>
                  </div>
                  <div className="flex items-center justify-between rounded-lg bg-paper px-2.5 py-1.5 border border-border/70">
                    <dt className="text-muted">Sim. Orders</dt>
                    <dd className="font-mono font-semibold text-ink">
                      {row.demo_reorders + row.demo_subscriptions}
                    </dd>
                  </div>
                </dl>
              </div>
            ))}
          </div>

          {/* Desktop/Tablet table (>=640px) */}
          <div className="hidden sm:block overflow-x-auto">
            <table className="w-full text-left text-sm">
              <thead>
                <tr className="border-b border-border text-xs text-muted">
                  <th className="pb-2 font-medium">Product</th>
                  <th className="pb-2 font-medium text-right">Scans</th>
                  <th className="pb-2 font-medium text-right">Reports</th>
                  <th className="pb-2 font-medium text-right">Opt-ins</th>
                  <th className="pb-2 font-medium text-right">Sim. Orders</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-border">
                {overview.products.map((row) => (
                  <tr key={row.product_id}>
                    <td className="py-2.5 pr-3">
                      <p className="font-medium text-ink">{row.product_name}</p>
                      <p className="font-mono text-xs text-muted">{row.batch_codes.join(", ")}</p>
                    </td>
                    <td className="py-2.5 text-right font-mono">{row.qr_sessions}</td>
                    <td className="py-2.5 text-right font-mono">{row.report_opens}</td>
                    <td className="py-2.5 text-right font-mono">{row.opt_ins}</td>
                    <td className="py-2.5 text-right font-mono">
                      {row.demo_reorders + row.demo_subscriptions}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>
      </div>

      {/* Recent Event Feed */}
      <section
        aria-labelledby="recent-events-heading"
        className="rounded-2xl border border-border bg-paper p-5 space-y-3"
      >
        <div className="flex items-center justify-between">
          <h2 id="recent-events-heading" className="font-display text-xl text-ink">
            Recent Event Activity (PII-Free)
          </h2>
          <Activity className="h-5 w-5 text-forest" aria-hidden="true" />
        </div>

        <div className="divide-y divide-border">
          {events.map((ev) => (
            <div
              key={ev.id}
              className="flex flex-col gap-1 py-2.5 text-xs sm:flex-row sm:items-center sm:justify-between"
            >
              <div className="flex flex-wrap items-center gap-2 min-w-0">
                <span className="rounded-md bg-oat px-2 py-0.5 font-mono font-medium text-forest break-all">
                  {ev.event_name}
                </span>
                <span className="text-muted break-all">session: {ev.session_id.slice(0, 18)}</span>
              </div>
              <span className="font-mono text-muted">
                {new Date(ev.occurred_at).toLocaleString()}
              </span>
            </div>
          ))}
        </div>
      </section>
    </main>
  );
}
