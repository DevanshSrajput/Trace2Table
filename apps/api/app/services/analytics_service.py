"""Analytics event collection and event-derived admin dashboard queries."""

from datetime import UTC, datetime, timedelta
from uuid import uuid4

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import AnalyticsEvent, Batch, Product
from app.schemas import (
    AdminOverviewResponse,
    EventCreateRequest,
    FunnelStepMetric,
    ProductPerformanceRow,
)

FUNNEL_STEPS: list[tuple[str, str]] = [
    ("qr_landing_viewed", "QR Landings"),
    ("report_opened", "Report Opens"),
    ("recipe_opened", "Recipe & Content Views"),
    ("consent_granted", "WhatsApp Opt-ins"),
    ("demo_reorder_created", "Demo Reorders"),
    ("demo_subscription_created", "Demo Subscriptions"),
]


def record_analytics_event(db: Session, payload: EventCreateRequest) -> AnalyticsEvent:
    """Persist an allowlisted, PII-free analytics event."""
    event = AnalyticsEvent(
        id=str(uuid4()),
        event_name=payload.event_name,
        session_id=payload.session_id,
        qr_code_id=payload.qr_code_id,
        product_id=payload.product_id,
        batch_id=payload.batch_id,
        occurred_at=datetime.now(UTC),
        source=payload.source,
        properties=payload.properties,
        is_demo=True,
    )
    db.add(event)
    db.commit()
    db.refresh(event)
    return event


def get_admin_overview(
    db: Session,
    *,
    days: int = 30,
    product_id: str | None = None,
    batch_id: str | None = None,
) -> AdminOverviewResponse:
    """Compute KPIs, funnel steps, and product breakdown strictly from recorded events."""
    cutoff = datetime.now(UTC) - timedelta(days=days)
    stmt = select(AnalyticsEvent).where(AnalyticsEvent.occurred_at >= cutoff)
    if product_id:
        stmt = stmt.where(AnalyticsEvent.product_id == product_id)
    if batch_id:
        stmt = stmt.where(AnalyticsEvent.batch_id == batch_id)

    events = db.scalars(stmt).all()
    counts_by_name: dict[str, int] = {}
    for ev in events:
        counts_by_name[ev.event_name] = counts_by_name.get(ev.event_name, 0) + 1

    funnel = [
        FunnelStepMetric(event_name=name, label=label, count=counts_by_name.get(name, 0))
        for name, label in FUNNEL_STEPS
    ]

    products = db.scalars(
        select(Product).where(Product.status == "active").order_by(Product.name)
    ).all()
    batches = db.scalars(select(Batch).where(Batch.status == "active")).all()
    batch_codes_by_product: dict[str, list[str]] = {}
    for b in batches:
        batch_codes_by_product.setdefault(b.product_id, []).append(b.batch_code)

    product_rows: list[ProductPerformanceRow] = []
    for prod in products:
        if product_id and prod.id != product_id:
            continue
        prod_events = [e for e in events if e.product_id == prod.id]
        product_rows.append(
            ProductPerformanceRow(
                product_id=prod.id,
                product_name=prod.name,
                batch_codes=sorted(batch_codes_by_product.get(prod.id, [])),
                qr_sessions=sum(1 for e in prod_events if e.event_name == "qr_landing_viewed"),
                report_opens=sum(1 for e in prod_events if e.event_name == "report_opened"),
                opt_ins=sum(1 for e in prod_events if e.event_name == "consent_granted"),
                demo_reorders=sum(1 for e in prod_events if e.event_name == "demo_reorder_created"),
                demo_subscriptions=sum(
                    1 for e in prod_events if e.event_name == "demo_subscription_created"
                ),
            )
        )

    kpis = {
        "qr_landings": counts_by_name.get("qr_landing_viewed", 0),
        "report_opens": counts_by_name.get("report_opened", 0),
        "whatsapp_opt_ins": counts_by_name.get("consent_granted", 0),
        "simulated_checkouts": (
            counts_by_name.get("demo_reorder_created", 0)
            + counts_by_name.get("demo_subscription_created", 0)
        ),
    }

    return AdminOverviewResponse(
        date_range_days=days,
        total_events=len(events),
        kpis=kpis,
        funnel=funnel,
        products=product_rows,
        is_demo=True,
        methodology_notice=(
            "Counts represent recorded demo interaction events, not unique customers or confirmed "
            "commerce purchases. Confirmed orders require commerce webhook attribution."
        ),
        demo_notice="Illustrative demo dashboard derived from seeded & live session events.",
    )


def list_recent_events(
    db: Session,
    *,
    product_id: str | None = None,
    batch_id: str | None = None,
    event_name: str | None = None,
    limit: int = 30,
) -> list[AnalyticsEvent]:
    """Return recent analytics events ordered newest first."""
    stmt = select(AnalyticsEvent).order_by(AnalyticsEvent.occurred_at.desc()).limit(limit)
    if product_id:
        stmt = stmt.where(AnalyticsEvent.product_id == product_id)
    if batch_id:
        stmt = stmt.where(AnalyticsEvent.batch_id == batch_id)
    if event_name:
        stmt = stmt.where(AnalyticsEvent.event_name == event_name)
    return list(db.scalars(stmt).all())
