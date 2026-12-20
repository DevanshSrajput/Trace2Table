"use client";

import { AlertTriangle, Download, ExternalLink, FileText } from "lucide-react";

import { AccessibleModal } from "@/components/ui/MotionPrimitives";
import { resolveBackendUrl } from "@/lib/api";
import type { BatchSummary, ReportSummary } from "@/lib/types";

interface ReportViewerModalProps {
  isOpen: boolean;
  onClose: () => void;
  batch: BatchSummary;
  productName: string;
  report: ReportSummary | null;
}

export function ReportViewerModal({
  isOpen,
  onClose,
  batch,
  productName,
  report,
}: ReportViewerModalProps) {
  const previewSrc = report ? resolveBackendUrl(report.preview_url) : "";
  const downloadHref = report ? resolveBackendUrl(report.download_url) : "";

  return (
    <AccessibleModal
      isOpen={isOpen}
      onClose={onClose}
      title={report ? report.title : `Batch Report — ${batch.batch_code}`}
    >
      <div className="space-y-4">
        <div className="rounded-xl border border-clay/40 bg-oat px-4 py-3 text-sm text-ink">
          <p className="flex items-start gap-2 font-medium text-clay-text">
            <AlertTriangle className="mt-0.5 h-4 w-4 shrink-0" aria-hidden="true" />
            <span>
              {report?.notice ??
                "Illustrative demo report — synthetic placeholder only, not an official lab certificate."}
            </span>
          </p>
        </div>

        <dl className="grid grid-cols-1 gap-3 rounded-xl border border-border bg-paper p-4 text-sm sm:grid-cols-2">
          <div className="min-w-0">
            <dt className="text-muted">Product</dt>
            <dd className="font-medium text-ink break-words">{productName}</dd>
          </div>
          <div className="min-w-0">
            <dt className="text-muted">Batch Reference</dt>
            <dd className="font-mono font-medium text-ink break-words">{batch.batch_code}</dd>
          </div>
          {report?.report_reference && (
            <div className="min-w-0">
              <dt className="text-muted">Report Reference</dt>
              <dd className="font-mono text-ink break-words">{report.report_reference}</dd>
            </div>
          )}
          {report?.report_date && (
            <div className="min-w-0">
              <dt className="text-muted">Supplied Date</dt>
              <dd className="text-ink">{report.report_date}</dd>
            </div>
          )}
          {report?.laboratory_name && (
            <div className="min-w-0 sm:col-span-2">
              <dt className="text-muted">Source Label</dt>
              <dd className="text-ink break-words">{report.laboratory_name}</dd>
            </div>
          )}
        </dl>

        {report ? (
          <>
            <div className="overflow-hidden rounded-xl border border-border bg-oat">
              <object
                data={previewSrc}
                type="application/pdf"
                className="h-[260px] w-full sm:h-[400px]"
                aria-label={`PDF preview for ${report.title}`}
              >
                <div className="flex h-[200px] flex-col items-center justify-center gap-3 p-5 text-center">
                  <FileText className="h-8 w-8 text-forest" aria-hidden="true" />
                  <p className="text-sm text-muted">
                    Inline PDF preview is unavailable on this mobile browser. Use the buttons below
                    to open or download the PDF directly.
                  </p>
                </div>
              </object>
            </div>

            <div className="flex flex-col gap-2.5 sm:flex-row sm:items-center sm:justify-between">
              <div className="flex flex-col gap-2.5 sm:flex-row">
                <a
                  href={downloadHref}
                  download
                  className="inline-flex min-h-[44px] w-full sm:w-auto items-center justify-center gap-2 rounded-xl bg-forest px-5 py-2.5 text-sm font-semibold text-paper hover:bg-forest-hover transition-colors"
                >
                  <Download className="h-4 w-4 shrink-0" aria-hidden="true" />
                  Download PDF
                </a>
                <a
                  href={previewSrc}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="inline-flex min-h-[44px] w-full sm:w-auto items-center justify-center gap-2 rounded-xl border border-border bg-paper px-4 py-2.5 text-sm font-medium text-ink hover:bg-oat transition-colors"
                >
                  <ExternalLink className="h-4 w-4 shrink-0" aria-hidden="true" />
                  Open in new tab
                </a>
              </div>
              <button
                type="button"
                onClick={onClose}
                className="inline-flex min-h-[44px] w-full sm:w-auto items-center justify-center rounded-xl border border-border bg-paper px-4 py-2.5 text-sm font-medium text-ink hover:bg-oat transition-colors"
              >
                Return to product
              </button>
            </div>
          </>
        ) : (
          <div className="rounded-xl border border-border bg-oat p-5 text-sm text-muted">
            No published report file is currently attached to this batch.
          </div>
        )}
      </div>
    </AccessibleModal>
  );
}
