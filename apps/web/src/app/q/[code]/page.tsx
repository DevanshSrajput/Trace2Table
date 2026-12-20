import { AlertTriangle, ArrowLeft } from "lucide-react";
import Link from "next/link";

import { DemoBanner } from "@/components/DemoBanner";
import { QrLandingExperience } from "@/components/QrLandingExperience";
import { ApiError, fetchQrResolution } from "@/lib/api";

export default async function QrRoutePage({
  params,
}: {
  params: Promise<{ code: string }>;
}) {
  const { code } = await params;

  try {
    const data = await fetchQrResolution(code);
    return (
      <div className="min-h-screen">
        <DemoBanner />
        <QrLandingExperience data={data} />
      </div>
    );
  } catch (err) {
    const isApiErr = err instanceof ApiError;
    const title = isApiErr ? err.title : "QR information unavailable";
    const message = isApiErr
      ? err.message
      : "We could not load batch information right now. Please try again or browse available demo packs.";

    return (
      <div className="min-h-screen">
        <DemoBanner />
        <main className="mx-auto max-w-xl px-4 py-12">
          <div className="space-y-4 rounded-2xl border border-border bg-paper p-6 text-center">
            <div className="mx-auto flex h-12 w-12 items-center justify-center rounded-full bg-oat text-clay-text">
              <AlertTriangle className="h-6 w-6" aria-hidden="true" />
            </div>
            <h1 className="font-display text-2xl text-ink">{title}</h1>
            <p className="text-sm leading-relaxed text-muted">{message}</p>
            <div className="pt-2">
              <Link
                href="/"
                className="inline-flex min-h-[44px] items-center justify-center gap-2 rounded-xl bg-forest px-5 py-2.5 text-sm font-semibold text-paper hover:bg-forest-hover transition-colors"
              >
                <ArrowLeft className="h-4 w-4" aria-hidden="true" />
                Return to active demo QRs
              </Link>
            </div>
          </div>
        </main>
      </div>
    );
  }
}
