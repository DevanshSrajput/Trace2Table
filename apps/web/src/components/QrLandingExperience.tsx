"use client";

import {
  ArrowRight,
  BookOpen,
  Calendar,
  CheckCircle2,
  ChevronDown,
  FileCheck2,
  Package,
  RefreshCw,
} from "lucide-react";
import Link from "next/link";
import { useEffect, useState } from "react";

import { ReportViewerModal } from "@/components/ReportViewerModal";
import { FadeRise } from "@/components/ui/MotionPrimitives";
import { WhatsAppOptInSection } from "@/components/WhatsAppOptInSection";
import { formatCurrencyMinor, trackEvent } from "@/lib/api";
import { getDemoSessionId } from "@/lib/session";
import type { QrResolutionResponse } from "@/lib/types";

interface QrLandingExperienceProps {
  data: QrResolutionResponse;
}

export function QrLandingExperience({ data }: QrLandingExperienceProps) {
  const [sessionId, setSessionId] = useState("ssr-demo-session");
  const [isReportOpen, setIsReportOpen] = useState(false);
  const [openRecipeId, setOpenRecipeId] = useState<string | null>(null);

  useEffect(() => {
    const sid = getDemoSessionId();
    setSessionId(sid);
    void trackEvent({
      event_name: "qr_landing_viewed",
      session_id: sid,
      qr_code_id: data.qr_code_id,
      product_id: data.product.id,
      batch_id: data.batch.id,
      properties: { code: data.code },
    });
  }, [data.batch.id, data.code, data.product.id, data.qr_code_id]);

  function handleOpenReport() {
    setIsReportOpen(true);
    void trackEvent({
      event_name: "report_opened",
      session_id: sessionId,
      qr_code_id: data.qr_code_id,
      product_id: data.product.id,
      batch_id: data.batch.id,
      properties: { batch_code: data.batch.batch_code },
    });
  }

  function handleToggleRecipe(recipeId: string) {
    const nextOpen = openRecipeId === recipeId ? null : recipeId;
    setOpenRecipeId(nextOpen);
    if (nextOpen) {
      void trackEvent({
        event_name: "recipe_opened",
        session_id: sessionId,
        qr_code_id: data.qr_code_id,
        product_id: data.product.id,
        batch_id: data.batch.id,
        properties: { recipe_id: recipeId },
      });
    }
  }

  const { product, batch, report, recipes, related_products: relatedProducts } = data;

  return (
    <main className="mx-auto max-w-xl space-y-5 px-4 py-6 pb-14">
      <FadeRise>
        <div className="rounded-2xl border border-clay/35 bg-paper px-4 py-3 text-xs text-clay-text">
          <span className="font-semibold uppercase tracking-wide">Synthetic Demo Record: </span>
          {data.demo_notice}
        </div>
      </FadeRise>

      {/* Hero Product & Batch Verification Card — Report CTA stays dominant */}
      <FadeRise delay={0.04}>
        <section
          aria-labelledby="product-heading"
          className="overflow-hidden rounded-2xl border border-border bg-paper shadow-xs"
        >
          {product.image_url && (
            <div className="aspect-[4/3] w-full overflow-hidden bg-oat">
              <img
                src={product.image_url}
                alt={`${product.name} packaging and grain`}
                className="h-full w-full object-cover"
              />
            </div>
          )}

          <div className="space-y-4 p-5 sm:p-6">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <span className="inline-flex items-center gap-1.5 rounded-full border border-leaf/40 bg-oat px-3 py-1 text-xs font-medium text-leaf-text">
                <CheckCircle2 className="h-3.5 w-3.5" aria-hidden="true" />
                {batch.report_status === "available"
                  ? "Illustrative batch report available"
                  : "Batch details available"}
              </span>
              {product.pack_size_label && (
                <span className="text-xs font-medium text-muted">{product.pack_size_label}</span>
              )}
            </div>

            <div>
              <h1 id="product-heading" className="font-display text-2xl sm:text-3xl text-ink">
                {product.name}
              </h1>
              {product.short_description && (
                <p className="mt-1.5 text-sm leading-relaxed text-muted">
                  {product.short_description}
                </p>
              )}
            </div>

            <dl className="grid grid-cols-1 gap-3 rounded-xl border border-border bg-oat/65 p-3.5 text-xs min-[360px]:grid-cols-2 sm:text-sm">
              <div className="min-w-0">
                <dt className="text-muted">Batch ID</dt>
                <dd className="mt-0.5 font-mono font-semibold text-ink break-words">
                  {batch.batch_code}
                </dd>
              </div>
              <div className="min-w-0">
                <dt className="text-muted">QR Code</dt>
                <dd className="mt-0.5 font-mono text-ink break-words">{data.code}</dd>
              </div>
              {batch.manufactured_on && (
                <div className="min-w-0">
                  <dt className="text-muted">Packed On</dt>
                  <dd className="mt-0.5 flex items-center gap-1 text-ink">
                    <Calendar className="h-3.5 w-3.5 shrink-0 text-muted" aria-hidden="true" />
                    <span>{batch.manufactured_on}</span>
                  </dd>
                </div>
              )}
              {batch.best_before && (
                <div className="min-w-0">
                  <dt className="text-muted">Best Before</dt>
                  <dd className="mt-0.5 text-ink">{batch.best_before}</dd>
                </div>
              )}
            </dl>

            {/* Primary CTA: immediate report access without consent */}
            <div className="space-y-2 pt-1">
              <button
                type="button"
                onClick={handleOpenReport}
                className="inline-flex min-h-[48px] w-full items-center justify-center gap-2 rounded-xl bg-forest px-5 py-3 text-base font-semibold text-paper hover:bg-forest-hover active:scale-[0.99] transition-all"
              >
                <FileCheck2 className="h-5 w-5" aria-hidden="true" />
                View batch report
              </button>
              <p className="text-center text-xs text-muted">
                {report
                  ? "Opens illustrative batch PDF immediately — no sign-up or marketing consent required."
                  : "Report metadata is not yet published for this batch."}
              </p>
            </div>
          </div>
        </section>
      </FadeRise>

      {/* Supplied Product Details */}
      {product.description && (
        <FadeRise delay={0.08}>
          <section
            aria-labelledby="about-product-heading"
            className="rounded-2xl border border-border bg-paper p-5 sm:p-6"
          >
            <div className="flex items-center justify-between gap-2">
              <h2 id="about-product-heading" className="font-display text-xl text-ink">
                About this batch &amp; product
              </h2>
              <Package className="h-5 w-5 text-muted" aria-hidden="true" />
            </div>
            <p className="mt-2 text-sm leading-relaxed text-muted">{product.description}</p>
            {batch.public_summary && (
              <p className="mt-2 text-xs text-muted">Note: {batch.public_summary}</p>
            )}
            <div className="mt-3">
              <Link
                href={`/product/${product.slug}`}
                onClick={() =>
                  void trackEvent({
                    event_name: "product_details_viewed",
                    session_id: sessionId,
                    qr_code_id: data.qr_code_id,
                    product_id: product.id,
                    batch_id: batch.id,
                  })
                }
                className="inline-flex min-h-[40px] items-center gap-1.5 text-sm font-semibold text-forest hover:underline"
              >
                Full product details
                <ArrowRight className="h-4 w-4" aria-hidden="true" />
              </Link>
            </div>
          </section>
        </FadeRise>
      )}

      {/* Recipe / Usage Cards */}
      {recipes.length > 0 && (
        <FadeRise delay={0.1}>
          <section
            aria-labelledby="recipe-heading"
            className="rounded-2xl border border-border bg-paper p-5 sm:p-6"
          >
            <div className="flex items-center justify-between gap-2">
              <div>
                <p className="text-xs font-semibold uppercase tracking-wider text-leaf-text">
                  Kitchen Ideas
                </p>
                <h2 id="recipe-heading" className="mt-0.5 font-display text-xl text-ink">
                  Ways to use this pack
                </h2>
              </div>
              <BookOpen className="h-5 w-5 text-forest" aria-hidden="true" />
            </div>

            <div className="mt-4 space-y-3">
              {recipes.map((recipe) => {
                const isExpanded = openRecipeId === recipe.id;
                return (
                  <div
                    key={recipe.id}
                    className="rounded-xl border border-border bg-oat/60 p-4"
                  >
                    <button
                      type="button"
                      aria-expanded={isExpanded}
                      onClick={() => handleToggleRecipe(recipe.id)}
                      className="flex min-h-[44px] w-full items-center justify-between gap-3 text-left"
                    >
                      <div>
                        <p className="font-semibold text-ink">{recipe.title}</p>
                        <p className="mt-0.5 text-xs text-muted">
                          {recipe.prep_minutes ? `${recipe.prep_minutes} mins` : "Quick prep"}
                          {recipe.content.servings ? ` · ${recipe.content.servings}` : ""}
                        </p>
                      </div>
                      <ChevronDown
                        className={`h-5 w-5 shrink-0 text-muted transition-transform ${
                          isExpanded ? "rotate-180" : ""
                        }`}
                        aria-hidden="true"
                      />
                    </button>

                    {recipe.summary && (
                      <p className="mt-1.5 text-sm text-muted">{recipe.summary}</p>
                    )}

                    {isExpanded && (
                      <div className="mt-3 space-y-3 border-t border-border pt-3 text-sm text-ink">
                        {recipe.content.ingredients && (
                          <div>
                            <h3 className="text-xs font-semibold uppercase tracking-wide text-muted">
                              Ingredients
                            </h3>
                            <ul className="mt-1 list-disc space-y-1 pl-5">
                              {recipe.content.ingredients.map((ing, i) => (
                                <li key={i}>{ing}</li>
                              ))}
                            </ul>
                          </div>
                        )}
                        {recipe.content.steps && (
                          <div>
                            <h3 className="text-xs font-semibold uppercase tracking-wide text-muted">
                              Preparation
                            </h3>
                            <ol className="mt-1 list-decimal space-y-1 pl-5">
                              {recipe.content.steps.map((step, i) => (
                                <li key={i}>{step}</li>
                              ))}
                            </ol>
                          </div>
                        )}
                      </div>
                    )}
                  </div>
                );
              })}
            </div>
          </section>
        </FadeRise>
      )}

      {/* Optional WhatsApp Opt-In + Interactive Chat Demo */}
      <FadeRise delay={0.12}>
        <WhatsAppOptInSection
          sessionId={sessionId}
          qrCodeId={data.qr_code_id}
          productId={product.id}
          batchId={batch.id}
          productName={product.name}
        />
      </FadeRise>

      {/* Reorder / Subscription CTA */}
      <FadeRise delay={0.14}>
        <section
          aria-labelledby="reorder-heading"
          className="rounded-2xl border border-border bg-paper p-5 sm:p-6"
        >
          <div className="flex items-start justify-between gap-3">
            <div>
              <p className="text-xs font-semibold uppercase tracking-wider text-clay-text">
                Demo Checkout
              </p>
              <h2 id="reorder-heading" className="mt-0.5 font-display text-xl text-ink">
                Running low on {product.name}?
              </h2>
            </div>
            <RefreshCw className="h-5 w-5 shrink-0 text-forest" aria-hidden="true" />
          </div>

          <p className="mt-2 text-sm text-muted">
            Demo unit price:{" "}
            <span className="font-semibold text-ink">
              {formatCurrencyMinor(product.unit_price_minor, product.currency)}
            </span>{" "}
            ({product.pack_size_label}). Try a simulated one-time reorder or recurring schedule
            with zero payment details.
          </p>

          <div className="mt-4 flex flex-col gap-2.5 sm:flex-row">
            <Link
              href={`/reorder/${product.id}?qrCodeId=${encodeURIComponent(data.qr_code_id)}&batchId=${encodeURIComponent(batch.id)}`}
              onClick={() =>
                void trackEvent({
                  event_name: "reorder_cta_clicked",
                  session_id: sessionId,
                  qr_code_id: data.qr_code_id,
                  product_id: product.id,
                  batch_id: batch.id,
                })
              }
              className="inline-flex min-h-[44px] flex-1 items-center justify-center gap-2 rounded-xl bg-forest px-4 py-2.5 text-sm font-semibold text-paper hover:bg-forest-hover transition-colors"
            >
              Simulate reorder
              <ArrowRight className="h-4 w-4" aria-hidden="true" />
            </Link>
            <Link
              href={`/subscription?productId=${encodeURIComponent(product.id)}&qrCodeId=${encodeURIComponent(data.qr_code_id)}&batchId=${encodeURIComponent(batch.id)}`}
              className="inline-flex min-h-[44px] flex-1 items-center justify-center rounded-xl border border-border bg-paper px-4 py-2.5 text-sm font-semibold text-ink hover:bg-oat transition-colors"
            >
              Explore subscription
            </Link>
          </div>
        </section>
      </FadeRise>

      {/* Related Product Discovery */}
      {relatedProducts.length > 0 && (
        <FadeRise delay={0.16}>
          <section aria-labelledby="discovery-heading" className="space-y-3">
            <h2 id="discovery-heading" className="font-display text-xl text-ink">
              More synthetic demo staples
            </h2>
            <div className="grid grid-cols-1 gap-3 sm:grid-cols-2">
              {relatedProducts.map((rel) => (
                <Link
                  key={rel.id}
                  href={`/product/${rel.slug}`}
                  className="group overflow-hidden rounded-2xl border border-border bg-paper hover:border-forest transition-colors"
                >
                  {rel.image_url && (
                    <div className="aspect-[16/10] w-full overflow-hidden bg-oat">
                      <img
                        src={rel.image_url}
                        alt={rel.name}
                        loading="lazy"
                        className="h-full w-full object-cover transition-transform duration-200 group-hover:scale-[1.02]"
                      />
                    </div>
                  )}
                  <div className="p-4">
                    <p className="font-semibold text-ink">{rel.name}</p>
                    <p className="mt-0.5 text-xs text-muted">
                      {rel.pack_size_label} ·{" "}
                      {formatCurrencyMinor(rel.unit_price_minor, rel.currency)}
                    </p>
                  </div>
                </Link>
              ))}
            </div>
          </section>
        </FadeRise>
      )}

      <ReportViewerModal
        isOpen={isReportOpen}
        onClose={() => setIsReportOpen(false)}
        batch={batch}
        productName={product.name}
        report={report}
      />
    </main>
  );
}
