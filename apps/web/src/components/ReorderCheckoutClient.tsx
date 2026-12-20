"use client";

import { AlertCircle, CheckCircle2, Minus, Plus, ShieldAlert } from "lucide-react";
import Link from "next/link";
import { useEffect, useState } from "react";

import {
  formatCurrencyMinor,
  submitDemoReorder,
  submitDemoSubscription,
  trackEvent,
} from "@/lib/api";
import { getDemoSessionId } from "@/lib/session";
import type {
  DemoReorderResponse,
  DemoSubscriptionResponse,
  ProductSummary,
} from "@/lib/types";

interface ReorderCheckoutClientProps {
  products: ProductSummary[];
  initialProductId: string;
  defaultMode: "one_time" | "subscription";
  qrCodeId?: string | null;
  batchId?: string | null;
}

export function ReorderCheckoutClient({
  products,
  initialProductId,
  defaultMode,
  qrCodeId = null,
  batchId = null,
}: ReorderCheckoutClientProps) {
  const [selectedProductId, setSelectedProductId] = useState(
    products.find((p) => p.id === initialProductId)?.id ?? products[0]?.id ?? ""
  );
  const [mode, setMode] = useState<"one_time" | "subscription">(defaultMode);
  const [quantity, setQuantity] = useState(1);
  const [frequencyDays, setFrequencyDays] = useState<15 | 30 | 45>(30);
  const [sessionId, setSessionId] = useState("ssr-demo-session");
  const [submitting, setSubmitting] = useState(false);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);
  const [orderResult, setOrderResult] = useState<DemoReorderResponse | null>(null);
  const [subResult, setSubResult] = useState<DemoSubscriptionResponse | null>(null);

  useEffect(() => {
    setSessionId(getDemoSessionId());
  }, []);

  const selectedProduct = products.find((p) => p.id === selectedProductId) ?? products[0];
  const estimatedTotalMinor = (selectedProduct?.unit_price_minor ?? 0) * quantity;

  function handleModeSwitch(nextMode: "one_time" | "subscription") {
    setMode(nextMode);
    setOrderResult(null);
    setSubResult(null);
    if (nextMode === "subscription" && selectedProduct) {
      void trackEvent({
        event_name: "subscription_option_selected",
        session_id: sessionId,
        qr_code_id: qrCodeId,
        product_id: selectedProduct.id,
        batch_id: batchId,
        properties: { frequency_days: frequencyDays },
      });
    }
  }

  async function handleConfirmDemo() {
    if (!selectedProduct) return;
    setErrorMsg(null);
    setSubmitting(true);
    try {
      if (mode === "one_time") {
        const res = await submitDemoReorder({
          product_id: selectedProduct.id,
          batch_id: batchId,
          qr_code_id: qrCodeId,
          session_id: sessionId,
          quantity,
        });
        setOrderResult(res);
        setSubResult(null);
      } else {
        const res = await submitDemoSubscription({
          product_id: selectedProduct.id,
          batch_id: batchId,
          qr_code_id: qrCodeId,
          session_id: sessionId,
          quantity,
          frequency_days: frequencyDays,
        });
        setSubResult(res);
        setOrderResult(null);
      }
    } catch (err) {
      setErrorMsg(err instanceof Error ? err.message : "Could not complete demo checkout.");
    } finally {
      setSubmitting(false);
    }
  }

  if (!selectedProduct) {
    return (
      <main className="mx-auto max-w-xl px-4 py-10">
        <div className="rounded-2xl border border-border bg-paper p-6 text-center">
          <p className="text-muted">No synthetic demo products are available.</p>
        </div>
      </main>
    );
  }

  return (
    <main className="mx-auto max-w-xl space-y-5 px-4 py-6 pb-14">
      <div className="rounded-2xl border border-clay/40 bg-paper p-4 text-sm text-ink">
        <p className="flex items-start gap-2 font-medium text-clay-text">
          <ShieldAlert className="mt-0.5 h-4 w-4 shrink-0" aria-hidden="true" />
          <span>
            Demo checkout only — synthetic pricing, zero payment fields collected, and no real
            commerce order or subscription will be placed.
          </span>
        </p>
      </div>

      <section
        aria-labelledby="checkout-heading"
        className="space-y-5 rounded-2xl border border-border bg-paper p-5 sm:p-6"
      >
        <div>
          <p className="text-xs font-semibold uppercase tracking-wider text-leaf-text">
            Simulated Reorder &amp; Refill
          </p>
          <h1 id="checkout-heading" className="mt-1 font-display text-2xl text-ink">
            {mode === "subscription" ? "Set up a demo refill plan" : "Reorder your staple"}
          </h1>
        </div>

        {/* Product selector */}
        <div>
          <label htmlFor="demo-product-select" className="block text-sm font-medium text-ink">
            Product
          </label>
          <select
            id="demo-product-select"
            value={selectedProduct.id}
            onChange={(e) => {
              setSelectedProductId(e.target.value);
              setOrderResult(null);
              setSubResult(null);
            }}
            className="mt-1.5 min-h-[44px] w-full max-w-full min-w-0 rounded-xl border border-border bg-oat/70 px-3.5 text-base sm:text-sm text-ink"
          >
            {products.map((p) => (
              <option key={p.id} value={p.id}>
                {p.name} — {p.pack_size_label} (
                {formatCurrencyMinor(p.unit_price_minor, p.currency)})
              </option>
            ))}
          </select>
        </div>

        {/* Mode toggle */}
        <div role="group" aria-label="Purchase type" className="grid grid-cols-2 gap-2.5">
          <button
            type="button"
            aria-pressed={mode === "one_time"}
            onClick={() => handleModeSwitch("one_time")}
            className={`min-h-[44px] rounded-xl border px-3 py-2 text-sm font-semibold transition-colors ${
              mode === "one_time"
                ? "border-forest bg-forest text-paper"
                : "border-border bg-paper text-ink hover:bg-oat"
            }`}
          >
            One-time reorder
          </button>
          <button
            type="button"
            aria-pressed={mode === "subscription"}
            onClick={() => handleModeSwitch("subscription")}
            className={`min-h-[44px] rounded-xl border px-3 py-2 text-sm font-semibold transition-colors ${
              mode === "subscription"
                ? "border-forest bg-forest text-paper"
                : "border-border bg-paper text-ink hover:bg-oat"
            }`}
          >
            Recurring refill
          </button>
        </div>

        {/* Quantity selector */}
        <div className="flex items-center justify-between rounded-xl border border-border bg-oat/60 px-4 py-3">
          <div>
            <p className="text-sm font-medium text-ink">Quantity</p>
            <p className="text-xs text-muted">{selectedProduct.pack_size_label}</p>
          </div>
          <div className="flex items-center gap-2">
            <button
              type="button"
              aria-label="Decrease quantity"
              onClick={() => setQuantity((q) => Math.max(1, q - 1))}
              className="inline-flex h-11 w-11 items-center justify-center rounded-lg border border-border bg-paper text-ink hover:bg-oat"
            >
              <Minus className="h-4 w-4" aria-hidden="true" />
            </button>
            <span className="w-8 text-center font-mono text-base font-semibold text-ink">
              {quantity}
            </span>
            <button
              type="button"
              aria-label="Increase quantity"
              onClick={() => setQuantity((q) => Math.min(20, q + 1))}
              className="inline-flex h-11 w-11 items-center justify-center rounded-lg border border-border bg-paper text-ink hover:bg-oat"
            >
              <Plus className="h-4 w-4" aria-hidden="true" />
            </button>
          </div>
        </div>

        {/* Frequency selection */}
        {mode === "subscription" && (
          <div className="space-y-2">
            <p className="text-sm font-medium text-ink">Delivery cadence (simulated)</p>
            <div className="grid grid-cols-3 gap-2">
              {([15, 30, 45] as const).map((days) => (
                <button
                  key={days}
                  type="button"
                  aria-pressed={frequencyDays === days}
                  onClick={() => setFrequencyDays(days)}
                  className={`min-h-[44px] rounded-xl border px-1.5 py-2 text-center text-xs sm:text-sm leading-tight font-medium transition-colors ${
                    frequencyDays === days
                      ? "border-forest bg-oat font-semibold text-forest"
                      : "border-border bg-paper text-muted hover:text-ink"
                  }`}
                >
                  Every {days} days
                </button>
              ))}
            </div>
          </div>
        )}

        {/* Summary */}
        <div className="rounded-xl border border-border bg-oat/70 p-4 text-sm">
          <div className="flex items-center justify-between">
            <span className="text-muted">Synthetic Demo Total</span>
            <span className="font-display text-xl font-semibold text-ink">
              {formatCurrencyMinor(estimatedTotalMinor, selectedProduct.currency)}
            </span>
          </div>
          <p className="mt-1 text-xs text-muted">
            Zero payment details requested. Confirmation records a simulated event for analytics.
          </p>
        </div>

        <button
          type="button"
          disabled={submitting}
          onClick={handleConfirmDemo}
          className="inline-flex min-h-[48px] w-full items-center justify-center rounded-xl bg-forest px-5 py-3 text-base font-semibold text-paper hover:bg-forest-hover disabled:opacity-60 transition-colors"
        >
          {submitting
            ? "Recording demo action…"
            : mode === "subscription"
              ? "Confirm simulated subscription"
              : "Confirm simulated reorder"}
        </button>

        {errorMsg && (
          <div role="alert" className="flex items-start gap-2 text-sm text-clay-text">
            <AlertCircle className="mt-0.5 h-4 w-4 shrink-0" aria-hidden="true" />
            <span>{errorMsg}</span>
          </div>
        )}

        {(orderResult || subResult) && (
          <div
            aria-live="polite"
            className="space-y-3 rounded-xl border border-leaf/50 bg-oat p-4 text-sm text-ink"
          >
            <div className="flex items-start gap-2">
              <CheckCircle2 className="mt-0.5 h-5 w-5 shrink-0 text-forest" aria-hidden="true" />
              <div>
                <p className="font-semibold text-forest">
                  {orderResult
                    ? `Simulated reorder confirmed (${orderResult.quantity}x ${orderResult.product_name})`
                    : `Simulated subscription confirmed (every ${subResult?.frequency_days} days)`}
                </p>
                <p className="mt-1 text-xs text-muted">
                  {orderResult?.notice ?? subResult?.notice}
                </p>
                {subResult && (
                  <p className="mt-1 text-xs text-ink">
                    Simulated next delivery date: {subResult.next_delivery_on}
                  </p>
                )}
              </div>
            </div>
            <div className="flex flex-col gap-2 pt-1 sm:flex-row">
              <Link
                href="/admin"
                className="inline-flex min-h-[44px] items-center justify-center rounded-lg bg-forest px-3.5 py-2 text-xs font-semibold text-paper hover:bg-forest-hover"
              >
                View event in Admin Dashboard
              </Link>
              <Link
                href="/"
                className="inline-flex min-h-[44px] items-center justify-center rounded-lg border border-border bg-paper px-3.5 py-2 text-xs font-medium text-ink hover:bg-oat"
              >
                Back to demo launcher
              </Link>
            </div>
          </div>
        )}
      </section>
    </main>
  );
}
