"""Pydantic v2 request and response contracts for Trace2Table API."""

from datetime import date, datetime
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator

ALLOWED_EVENT_NAMES = frozenset(
    {
        "qr_landing_viewed",
        "batch_details_viewed",
        "report_opened",
        "product_details_viewed",
        "recipe_opened",
        "whatsapp_cta_clicked",
        "consent_granted",
        "consent_withdrawn",
        "reorder_cta_clicked",
        "demo_reorder_created",
        "subscription_option_selected",
        "demo_subscription_created",
    }
)

PROHIBITED_EVENT_PROPERTY_KEYS = frozenset(
    {
        "phone",
        "phone_e164",
        "mobile",
        "email",
        "token",
        "access_token",
        "password",
        "secret",
        "report_body",
        "card_number",
    }
)


class ProductSummary(BaseModel):
    """Public product fields safe for QR landing and catalog lists."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    sku: str | None = None
    slug: str
    name: str
    short_description: str | None = None
    description: str | None = None
    pack_size_label: str | None = None
    category: str | None = None
    image_url: str | None = None
    unit_price_minor: int
    currency: str
    is_demo: bool


class RecipeSummary(BaseModel):
    """Culinary/usage card linked to a product."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    slug: str
    title: str
    summary: str | None = None
    image_url: str | None = None
    prep_minutes: int | None = None
    content: dict[str, Any] = Field(default_factory=dict)
    is_demo: bool


class ReportSummary(BaseModel):
    """Batch report availability metadata (never includes fabricated lab verdicts)."""

    id: str
    title: str
    laboratory_name: str | None = None
    report_reference: str | None = None
    report_date: date | None = None
    content_type: str
    file_size_bytes: int | None = None
    is_illustrative: bool
    status: str
    preview_url: str
    download_url: str
    notice: str


class BatchSummary(BaseModel):
    """Public batch metadata."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    batch_code: str
    manufactured_on: date | None = None
    best_before: date | None = None
    source_reference: str | None = None
    public_summary: str | None = None
    verification_status: str
    status: str
    is_demo: bool
    report_status: str


class QrResolutionResponse(BaseModel):
    """Complete payload for /q/{code} landing page."""

    qr_code_id: str
    code: str
    status: str
    product: ProductSummary
    batch: BatchSummary
    report: ReportSummary | None = None
    recipes: list[RecipeSummary] = Field(default_factory=list)
    related_products: list[ProductSummary] = Field(default_factory=list)
    demo: bool = True
    demo_notice: str


class BatchDetailResponse(BaseModel):
    """Response for GET /batches/{id}."""

    batch: BatchSummary
    product: ProductSummary
    demo: bool = True


class ProductDetailResponse(BaseModel):
    """Response for GET /products/{id_or_slug}."""

    product: ProductSummary
    recipes: list[RecipeSummary] = Field(default_factory=list)
    active_qr_code: str | None = None
    active_batch: BatchSummary | None = None
    demo: bool = True


class EventCreateRequest(BaseModel):
    """Payload for POST /events with strict taxonomy and zero-PII enforcement."""

    event_name: str = Field(min_length=2, max_length=80)
    session_id: str = Field(min_length=4, max_length=120)
    qr_code_id: str | None = None
    product_id: str | None = None
    batch_id: str | None = None
    source: str = Field(default="web", max_length=40)
    properties: dict[str, Any] = Field(default_factory=dict)

    @field_validator("event_name")
    @classmethod
    def validate_event_name(cls, value: str) -> str:
        """Allow only canonical Trace2Table event names from TRD.md."""
        if value not in ALLOWED_EVENT_NAMES:
            raise ValueError(f"Unsupported event_name '{value}'.")
        return value

    @field_validator("properties")
    @classmethod
    def validate_no_pii_properties(cls, value: dict[str, Any]) -> dict[str, Any]:
        """Recursively block PII or secret keys inside analytics event properties."""

        def _find_forbidden_keys(node: Any) -> set[str]:
            found: set[str] = set()
            if isinstance(node, dict):
                for key, nested in node.items():
                    if str(key).lower() in PROHIBITED_EVENT_PROPERTY_KEYS:
                        found.add(str(key).lower())
                    found.update(_find_forbidden_keys(nested))
            elif isinstance(node, list):
                for item in node:
                    found.update(_find_forbidden_keys(item))
            return found

        forbidden = _find_forbidden_keys(value)
        if forbidden:
            raise ValueError(
                f"Prohibited PII/secret key(s) in event properties: {', '.join(sorted(forbidden))}"
            )
        return value


class EventRecordResponse(BaseModel):
    """Recorded analytics event returned by API."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    event_name: str
    session_id: str
    qr_code_id: str | None = None
    product_id: str | None = None
    batch_id: str | None = None
    occurred_at: datetime
    source: str
    properties: dict[str, Any]
    is_demo: bool


class ConsentCreateRequest(BaseModel):
    """Explicit opt-in / withdrawal request (never required for report access)."""

    channel: Literal["whatsapp", "email", "sms"] = "whatsapp"
    purpose: str = Field(min_length=3, max_length=120)
    status: Literal["granted", "withdrawn"]
    consent_text_version: str = Field(default="v1.0-demo", min_length=1, max_length=40)
    source: str = Field(default="qr_landing_whatsapp_sheet", min_length=2, max_length=80)
    session_id: str = Field(min_length=4, max_length=120)
    qr_code_id: str | None = None
    product_id: str | None = None
    batch_id: str | None = None
    display_name: str | None = Field(default=None, max_length=120)
    phone_e164: str | None = Field(default=None, max_length=32)


class ConsentResponse(BaseModel):
    """Consent persistence confirmation."""

    id: str
    channel: str
    purpose: str
    status: str
    consent_text_version: str
    captured_at: datetime
    withdrawn_at: datetime | None = None
    is_demo: bool = True
    message: str


class DemoReorderRequest(BaseModel):
    """Simulated one-time reorder request (zero payment fields)."""

    model_config = ConfigDict(extra="forbid")

    product_id: str
    batch_id: str | None = None
    qr_code_id: str | None = None
    session_id: str = Field(min_length=4, max_length=120)
    quantity: int = Field(ge=1, le=20)
    customer_note: str | None = Field(default=None, max_length=200)


class DemoReorderResponse(BaseModel):
    """Simulated one-time reorder confirmation."""

    id: str
    product_id: str
    product_name: str
    quantity: int
    unit_price_minor: int
    total_price_minor: int
    currency: str
    status: Literal["simulated"]
    is_demo: bool = True
    created_at: datetime
    notice: str


class DemoSubscriptionRequest(BaseModel):
    """Simulated recurring subscription request (zero payment fields)."""

    model_config = ConfigDict(extra="forbid")

    product_id: str
    batch_id: str | None = None
    qr_code_id: str | None = None
    session_id: str = Field(min_length=4, max_length=120)
    quantity: int = Field(ge=1, le=20)
    frequency_days: Literal[15, 30, 45]


class DemoSubscriptionResponse(BaseModel):
    """Simulated recurring subscription confirmation."""

    id: str
    product_id: str
    product_name: str
    quantity: int
    frequency_days: int
    unit_price_minor: int
    currency: str
    status: Literal["simulated"]
    next_delivery_on: date
    is_demo: bool = True
    created_at: datetime
    notice: str


class DemoChatRequest(BaseModel):
    """P1 scripted interactive chat input."""

    product_id: str | None = None
    batch_id: str | None = None
    action: Literal[
        "greeting",
        "reorder_product",
        "explore_recipes",
        "product_details",
        "human_handoff",
    ] = "greeting"


class ChatQuickReply(BaseModel):
    """Quick reply option in scripted chat demo."""

    id: str
    label: str


class DemoChatResponse(BaseModel):
    """Scripted interactive chat demo response grounded in DB records."""

    reply: str
    quick_replies: list[ChatQuickReply]
    is_demo: bool = True
    notice: str


class FunnelStepMetric(BaseModel):
    """Single stage in the QR-to-engagement funnel."""

    event_name: str
    label: str
    count: int


class ProductPerformanceRow(BaseModel):
    """Aggregated engagement counts by product (event counts, not unique users)."""

    product_id: str
    product_name: str
    batch_codes: list[str]
    qr_sessions: int
    report_opens: int
    opt_ins: int
    demo_reorders: int
    demo_subscriptions: int


class AdminOverviewResponse(BaseModel):
    """Event-derived KPIs, funnel, and product table for /admin."""

    date_range_days: int
    total_events: int
    kpis: dict[str, int]
    funnel: list[FunnelStepMetric]
    products: list[ProductPerformanceRow]
    is_demo: bool = True
    methodology_notice: str
    demo_notice: str


class DemoResetResponse(BaseModel):
    """Response after deterministic demo reset."""

    status: Literal["reset_complete"]
    products_seeded: int
    batches_seeded: int
    qr_codes_seeded: int
    events_seeded: int
    is_demo: bool = True
