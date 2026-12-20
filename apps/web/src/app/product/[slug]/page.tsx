import { ArrowLeft, ArrowRight, BookOpen, FileCheck2 } from "lucide-react";
import Link from "next/link";

import { DemoBanner } from "@/components/DemoBanner";
import { ApiError, fetchProductDetail, formatCurrencyMinor } from "@/lib/api";

export default async function ProductDetailPage({
  params,
}: {
  params: Promise<{ slug: string }>;
}) {
  const { slug } = await params;

  try {
    const { product, recipes, active_qr_code: activeQrCode } = await fetchProductDetail(slug);

    return (
      <div className="min-h-screen">
        <DemoBanner />
        <main className="mx-auto max-w-2xl space-y-6 px-4 py-6 pb-14">
          <Link
            href={activeQrCode ? `/q/${activeQrCode}` : "/"}
            className="inline-flex min-h-[40px] items-center gap-1.5 text-sm font-medium text-forest hover:underline"
          >
            <ArrowLeft className="h-4 w-4" aria-hidden="true" />
            {activeQrCode ? `Back to ${activeQrCode}` : "Back to demo launcher"}
          </Link>

          <article className="overflow-hidden rounded-2xl border border-border bg-paper">
            {product.image_url && (
              <div className="aspect-[16/10] w-full overflow-hidden bg-oat">
                <img
                  src={product.image_url}
                  alt={product.name}
                  className="h-full w-full object-cover"
                />
              </div>
            )}

            <div className="space-y-4 p-5 sm:p-6">
              <div className="flex flex-wrap items-center justify-between gap-2">
                <span className="rounded-full border border-clay/40 bg-oat px-3 py-0.5 text-xs font-medium text-clay-text">
                  Synthetic Demo Product
                </span>
                <span className="text-sm font-semibold text-ink">
                  {formatCurrencyMinor(product.unit_price_minor, product.currency)} ·{" "}
                  {product.pack_size_label}
                </span>
              </div>

              <h1 className="font-display text-3xl text-ink">{product.name}</h1>
              {product.description && (
                <p className="text-sm leading-relaxed text-muted">{product.description}</p>
              )}

              <div className="flex flex-col gap-2.5 pt-2 sm:flex-row">
                {activeQrCode && (
                  <Link
                    href={`/q/${activeQrCode}`}
                    className="inline-flex min-h-[44px] flex-1 items-center justify-center gap-2 rounded-xl bg-forest px-4 py-2.5 text-sm font-semibold text-paper hover:bg-forest-hover transition-colors"
                  >
                    <FileCheck2 className="h-4 w-4" aria-hidden="true" />
                    View batch &amp; report
                  </Link>
                )}
                <Link
                  href={`/reorder/${product.id}`}
                  className="inline-flex min-h-[44px] flex-1 items-center justify-center gap-2 rounded-xl border border-border bg-paper px-4 py-2.5 text-sm font-semibold text-ink hover:bg-oat transition-colors"
                >
                  Simulate reorder
                  <ArrowRight className="h-4 w-4" aria-hidden="true" />
                </Link>
              </div>
            </div>
          </article>

          {recipes.length > 0 && (
            <section
              aria-labelledby="product-recipes-heading"
              className="rounded-2xl border border-border bg-paper p-5 sm:p-6 space-y-4"
            >
              <div className="flex items-center justify-between">
                <h2 id="product-recipes-heading" className="font-display text-xl text-ink">
                  Serving &amp; Recipe Ideas
                </h2>
                <BookOpen className="h-5 w-5 text-forest" aria-hidden="true" />
              </div>
              {recipes.map((recipe) => (
                <div key={recipe.id} className="rounded-xl border border-border bg-oat/60 p-4">
                  <p className="font-semibold text-ink">{recipe.title}</p>
                  {recipe.summary && <p className="mt-1 text-sm text-muted">{recipe.summary}</p>}
                  {recipe.content.ingredients && (
                    <ul className="mt-3 list-disc space-y-1 pl-5 text-sm text-ink">
                      {recipe.content.ingredients.map((item, idx) => (
                        <li key={idx}>{item}</li>
                      ))}
                    </ul>
                  )}
                </div>
              ))}
            </section>
          )}
        </main>
      </div>
    );
  } catch (err) {
    const message = err instanceof ApiError ? err.message : "Product details unavailable.";
    return (
      <div className="min-h-screen">
        <DemoBanner />
        <main className="mx-auto max-w-xl px-4 py-12 text-center">
          <div className="rounded-2xl border border-border bg-paper p-6 space-y-4">
            <h1 className="font-display text-2xl text-ink">Product not found</h1>
            <p className="text-sm text-muted">{message}</p>
            <Link
              href="/"
              className="inline-flex min-h-[44px] items-center justify-center rounded-xl bg-forest px-5 py-2.5 text-sm font-semibold text-paper"
            >
              Back to demo launcher
            </Link>
          </div>
        </main>
      </div>
    );
  }
}
