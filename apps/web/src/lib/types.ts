export interface ProductSummary {
  id: string;
  sku: string | null;
  slug: string;
  name: string;
  short_description: string | null;
  description: string | null;
  pack_size_label: string | null;
  category: string | null;
  image_url: string | null;
  unit_price_minor: number;
  currency: string;
  is_demo: boolean;
}

export interface RecipeSummary {
  id: string;
  slug: string;
  title: string;
  summary: string | null;
  image_url: string | null;
  prep_minutes: number | null;
  content: {
    servings?: string;
    ingredients?: string[];
    steps?: string[];
  };
  is_demo: boolean;
}

export interface ReportSummary {
  id: string;
  title: string;
  laboratory_name: string | null;
  report_reference: string | null;
  report_date: string | null;
  content_type: string;
  file_size_bytes: number | null;
  is_illustrative: boolean;
  status: string;
  preview_url: string;
  download_url: string;
  notice: string;
}

export interface BatchSummary {
  id: string;
  batch_code: string;
  manufactured_on: string | null;
  best_before: string | null;
  source_reference: string | null;
  public_summary: string | null;
  verification_status: string;
  status: string;
  is_demo: boolean;
  report_status: string;
}

export interface QrResolutionResponse {
  qr_code_id: string;
  code: string;
  status: string;
  product: ProductSummary;
  batch: BatchSummary;
  report: ReportSummary | null;
  recipes: RecipeSummary[];
  related_products: ProductSummary[];
  demo: boolean;
  demo_notice: string;
}

export interface ProductDetailResponse {
  product: ProductSummary;
  recipes: RecipeSummary[];
  active_qr_code: string | null;
  active_batch: BatchSummary | null;
  demo: boolean;
}

export interface ConsentResponse {
  id: string;
  channel: string;
  purpose: string;
  status: "granted" | "withdrawn";
  consent_text_version: string;
  captured_at: string;
  withdrawn_at: string | null;
  is_demo: boolean;
  message: string;
}

export interface DemoReorderResponse {
  id: string;
  product_id: string;
  product_name: string;
  quantity: number;
  unit_price_minor: number;
  total_price_minor: number;
  currency: string;
  status: "simulated";
  is_demo: boolean;
  created_at: string;
  notice: string;
}

export interface DemoSubscriptionResponse {
  id: string;
  product_id: string;
  product_name: string;
  quantity: number;
  frequency_days: number;
  unit_price_minor: number;
  currency: string;
  status: "simulated";
  next_delivery_on: string;
  is_demo: boolean;
  created_at: string;
  notice: string;
}

export interface ChatQuickReply {
  id: "reorder_product" | "explore_recipes" | "product_details" | "human_handoff";
  label: string;
}

export interface DemoChatResponse {
  reply: string;
  quick_replies: ChatQuickReply[];
  is_demo: boolean;
  notice: string;
}

export interface FunnelStepMetric {
  event_name: string;
  label: string;
  count: number;
}

export interface ProductPerformanceRow {
  product_id: string;
  product_name: string;
  batch_codes: string[];
  qr_sessions: number;
  report_opens: number;
  opt_ins: number;
  demo_reorders: number;
  demo_subscriptions: number;
}

export interface AdminOverviewResponse {
  date_range_days: number;
  total_events: number;
  kpis: {
    qr_landings: number;
    report_opens: number;
    whatsapp_opt_ins: number;
    simulated_checkouts: number;
  };
  funnel: FunnelStepMetric[];
  products: ProductPerformanceRow[];
  is_demo: boolean;
  methodology_notice: string;
  demo_notice: string;
}

export interface EventRecordResponse {
  id: string;
  event_name: string;
  session_id: string;
  qr_code_id: string | null;
  product_id: string | null;
  batch_id: string | null;
  occurred_at: string;
  source: string;
  properties: Record<string, unknown>;
  is_demo: boolean;
}
