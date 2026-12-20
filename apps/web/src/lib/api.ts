import type {
  AdminOverviewResponse,
  ConsentResponse,
  DemoChatResponse,
  DemoReorderResponse,
  DemoSubscriptionResponse,
  EventRecordResponse,
  ProductDetailResponse,
  ProductSummary,
  QrResolutionResponse,
} from "./types";

const DEFAULT_API_BASE = "http://localhost:8000/api/v1";

export function getApiBaseUrl(): string {
  return process.env.NEXT_PUBLIC_API_BASE_URL ?? DEFAULT_API_BASE;
}

export function getBackendOrigin(): string {
  return getApiBaseUrl().replace(/\/api\/v1\/?$/, "");
}

export function resolveBackendUrl(pathOrUrl: string): string {
  if (pathOrUrl.startsWith("http://") || pathOrUrl.startsWith("https://")) {
    return pathOrUrl;
  }
  return `${getBackendOrigin()}${pathOrUrl}`;
}

export function formatCurrencyMinor(amountMinor: number, currency = "INR"): string {
  const major = amountMinor / 100;
  return new Intl.NumberFormat("en-IN", {
    style: "currency",
    currency,
    maximumFractionDigits: 0,
  }).format(major);
}

export class ApiError extends Error {
  status: number;
  title: string;

  constructor(status: number, title: string, message: string) {
    super(message);
    this.status = status;
    this.title = title;
  }
}

async function requestJson<T>(path: string, init?: RequestInit): Promise<T> {
  const res = await fetch(`${getApiBaseUrl()}${path}`, {
    ...init,
    headers: {
      "Content-Type": "application/json",
      ...(init?.headers ?? {}),
    },
    cache: "no-store",
  });
  if (!res.ok) {
    let title = "Request failed";
    let detail = `HTTP ${res.status}`;
    try {
      const errBody = await res.json();
      if (errBody?.detail?.title) title = errBody.detail.title;
      if (errBody?.detail?.detail) detail = errBody.detail.detail;
    } catch {
      // keep fallback message
    }
    throw new ApiError(res.status, title, detail);
  }
  return (await res.json()) as T;
}

export async function fetchQrResolution(code: string): Promise<QrResolutionResponse> {
  return requestJson<QrResolutionResponse>(`/qr/${encodeURIComponent(code)}`);
}

export async function fetchProducts(): Promise<ProductSummary[]> {
  return requestJson<ProductSummary[]>("/products");
}

export async function fetchProductDetail(idOrSlug: string): Promise<ProductDetailResponse> {
  return requestJson<ProductDetailResponse>(`/products/${encodeURIComponent(idOrSlug)}`);
}

export async function trackEvent(input: {
  event_name: string;
  session_id: string;
  qr_code_id?: string | null;
  product_id?: string | null;
  batch_id?: string | null;
  properties?: Record<string, string | number | boolean>;
}): Promise<void> {
  try {
    await requestJson("/events", {
      method: "POST",
      body: JSON.stringify({
        event_name: input.event_name,
        session_id: input.session_id,
        qr_code_id: input.qr_code_id ?? null,
        product_id: input.product_id ?? null,
        batch_id: input.batch_id ?? null,
        source: "web",
        properties: input.properties ?? {},
      }),
    });
  } catch {
    // Non-blocking analytics: telemetry must never interrupt report viewing or user journeys.
  }
}

export async function submitConsent(input: {
  status: "granted" | "withdrawn";
  session_id: string;
  qr_code_id?: string | null;
  product_id?: string | null;
  batch_id?: string | null;
  display_name?: string;
  phone_e164?: string;
}): Promise<ConsentResponse> {
  return requestJson<ConsentResponse>("/consents", {
    method: "POST",
    body: JSON.stringify({
      channel: "whatsapp",
      purpose: "recipe_and_reorder_updates",
      status: input.status,
      consent_text_version: "v1.0-demo",
      source: "qr_landing_whatsapp_section",
      session_id: input.session_id,
      qr_code_id: input.qr_code_id ?? null,
      product_id: input.product_id ?? null,
      batch_id: input.batch_id ?? null,
      display_name: input.display_name || undefined,
      phone_e164: input.phone_e164 || undefined,
    }),
  });
}

export async function submitDemoReorder(input: {
  product_id: string;
  batch_id?: string | null;
  qr_code_id?: string | null;
  session_id: string;
  quantity: number;
}): Promise<DemoReorderResponse> {
  return requestJson<DemoReorderResponse>("/demo/reorders", {
    method: "POST",
    body: JSON.stringify(input),
  });
}

export async function submitDemoSubscription(input: {
  product_id: string;
  batch_id?: string | null;
  qr_code_id?: string | null;
  session_id: string;
  quantity: number;
  frequency_days: 15 | 30 | 45;
}): Promise<DemoSubscriptionResponse> {
  return requestJson<DemoSubscriptionResponse>("/demo/subscriptions", {
    method: "POST",
    body: JSON.stringify(input),
  });
}

export async function sendDemoChatAction(input: {
  product_id?: string | null;
  batch_id?: string | null;
  action: "greeting" | "reorder_product" | "explore_recipes" | "product_details" | "human_handoff";
}): Promise<DemoChatResponse> {
  return requestJson<DemoChatResponse>("/demo/chat", {
    method: "POST",
    body: JSON.stringify(input),
  });
}

export async function fetchAdminOverview(filters?: {
  days?: number;
  product_id?: string;
}): Promise<AdminOverviewResponse> {
  const params = new URLSearchParams();
  if (filters?.days) params.set("days", String(filters.days));
  if (filters?.product_id) params.set("product_id", filters.product_id);
  const qs = params.toString() ? `?${params.toString()}` : "";
  return requestJson<AdminOverviewResponse>(`/admin/overview${qs}`);
}

export async function fetchAdminEvents(filters?: {
  product_id?: string;
  limit?: number;
}): Promise<EventRecordResponse[]> {
  const params = new URLSearchParams();
  if (filters?.product_id) params.set("product_id", filters.product_id);
  if (filters?.limit) params.set("limit", String(filters.limit));
  const qs = params.toString() ? `?${params.toString()}` : "";
  return requestJson<EventRecordResponse[]>(`/admin/events${qs}`);
}
