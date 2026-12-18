"""Domain services for QR resolution, batch/report retrieval, consent, and demo orders."""

from datetime import UTC, date, datetime, timedelta
from uuid import uuid4

from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.adapters.demo import DemoCommerceAdapter, DemoMessagingAdapter
from app.models import (
    AnalyticsEvent,
    Batch,
    Consent,
    Customer,
    DemoOrder,
    DemoSubscription,
    LabReport,
    Product,
    QrCode,
    Recipe,
)
from app.schemas import (
    BatchSummary,
    ConsentCreateRequest,
    ConsentResponse,
    DemoReorderRequest,
    DemoReorderResponse,
    DemoSubscriptionRequest,
    DemoSubscriptionResponse,
    ProductDetailResponse,
    ProductSummary,
    QrResolutionResponse,
    RecipeSummary,
    ReportSummary,
)

DEMO_NOTICE = (
    "Illustrative demo data only — synthetic product, batch, and simulated engagement flows."
)


def _to_batch_summary(batch: Batch, has_published_report: bool) -> BatchSummary:
    return BatchSummary(
        id=batch.id,
        batch_code=batch.batch_code,
        manufactured_on=batch.manufactured_on,
        best_before=batch.best_before,
        source_reference=batch.source_reference,
        public_summary=batch.public_summary,
        verification_status=batch.verification_status,
        status=batch.status,
        is_demo=batch.is_demo,
        report_status="available" if has_published_report else "unavailable",
    )


def _to_report_summary(report: LabReport, batch_id: str) -> ReportSummary:
    return ReportSummary(
        id=report.id,
        title=report.title,
        laboratory_name=report.laboratory_name,
        report_reference=report.report_reference,
        report_date=report.report_date,
        content_type=report.content_type,
        file_size_bytes=report.file_size_bytes,
        is_illustrative=report.is_illustrative,
        status=report.status,
        preview_url=f"/api/v1/batches/{batch_id}/report/file",
        download_url=f"/api/v1/batches/{batch_id}/report/file?download=true",
        notice=(
            "Illustrative demo report — synthetic placeholder only, "
            "not an official lab certificate."
            if report.is_illustrative
            else "Brand-supplied batch report."
        ),
    )


def get_published_report_for_batch(db: Session, batch_id: str) -> LabReport | None:
    """Return latest published report for a batch (never returns withdrawn reports)."""
    stmt = (
        select(LabReport)
        .where(LabReport.batch_id == batch_id, LabReport.status == "published")
        .order_by(LabReport.updated_at.desc())
    )
    return db.scalars(stmt).first()


def resolve_qr_code(db: Session, code: str) -> tuple[str, QrResolutionResponse | None]:
    """
    Resolve a public QR code deterministically.

    Returns ('ok', payload) for active QR codes, or ('retired'|'paused'|'not_found', None).
    """
    stmt = (
        select(QrCode)
        .options(joinedload(QrCode.batch).joinedload(Batch.product))
        .where(QrCode.code == code.strip())
    )
    qr = db.scalars(stmt).first()
    if qr is None:
        return "not_found", None
    if qr.status != "active":
        return qr.status, None

    batch = qr.batch
    product = batch.product
    if batch.status != "active" or product.status != "active":
        return "retired", None

    report = get_published_report_for_batch(db, batch.id)
    recipes = db.scalars(
        select(Recipe).where(Recipe.product_id == product.id, Recipe.status == "published")
    ).all()
    related = db.scalars(
        select(Product)
        .where(Product.status == "active", Product.id != product.id)
        .order_by(Product.name.asc())
    ).all()

    return "ok", QrResolutionResponse(
        qr_code_id=qr.id,
        code=qr.code,
        status=qr.status,
        product=ProductSummary.model_validate(product),
        batch=_to_batch_summary(batch, report is not None),
        report=_to_report_summary(report, batch.id) if report else None,
        recipes=[RecipeSummary.model_validate(r) for r in recipes],
        related_products=[ProductSummary.model_validate(p) for p in related],
        demo=True,
        demo_notice=DEMO_NOTICE,
    )


def get_product_detail(db: Session, id_or_slug: str) -> ProductDetailResponse | None:
    """Fetch product detail by UUID or slug along with recipes and active QR link."""
    product = db.scalars(
        select(Product).where(
            Product.status == "active",
            (Product.id == id_or_slug) | (Product.slug == id_or_slug),
        )
    ).first()
    if product is None:
        return None

    recipes = db.scalars(
        select(Recipe).where(Recipe.product_id == product.id, Recipe.status == "published")
    ).all()
    active_batch = db.scalars(
        select(Batch).where(Batch.product_id == product.id, Batch.status == "active")
    ).first()
    active_qr: QrCode | None = None
    has_report = False
    if active_batch:
        active_qr = db.scalars(
            select(QrCode).where(QrCode.batch_id == active_batch.id, QrCode.status == "active")
        ).first()
        has_report = get_published_report_for_batch(db, active_batch.id) is not None

    return ProductDetailResponse(
        product=ProductSummary.model_validate(product),
        recipes=[RecipeSummary.model_validate(r) for r in recipes],
        active_qr_code=active_qr.code if active_qr else None,
        active_batch=_to_batch_summary(active_batch, has_report) if active_batch else None,
        demo=True,
    )


def record_consent(
    db: Session,
    payload: ConsentCreateRequest,
    messaging_adapter: DemoMessagingAdapter,
) -> ConsentResponse:
    """Persist purpose-specific consent grant/withdrawal and emit analytics event."""
    now = datetime.now(UTC)
    customer_id: str | None = None
    if payload.display_name or payload.phone_e164:
        customer = Customer(
            id=str(uuid4()),
            display_name=payload.display_name,
            phone_e164=payload.phone_e164,
            identity_source="demo_opt_in",
            is_demo=True,
        )
        db.add(customer)
        db.flush()
        customer_id = customer.id

    consent = Consent(
        id=str(uuid4()),
        customer_id=customer_id,
        channel=payload.channel,
        purpose=payload.purpose,
        status=payload.status,
        consent_text_version=payload.consent_text_version,
        source=payload.source,
        captured_at=now,
        withdrawn_at=now if payload.status == "withdrawn" else None,
        evidence={"is_demo": True, "session_id": payload.session_id},
    )
    db.add(consent)

    event_name = "consent_granted" if payload.status == "granted" else "consent_withdrawn"
    db.add(
        AnalyticsEvent(
            id=str(uuid4()),
            event_name=event_name,
            session_id=payload.session_id,
            qr_code_id=payload.qr_code_id,
            product_id=payload.product_id,
            batch_id=payload.batch_id,
            customer_id=customer_id,
            occurred_at=now,
            source="web",
            properties={"channel": payload.channel, "purpose": payload.purpose},
            is_demo=True,
        )
    )
    db.commit()

    ack = messaging_adapter.record_opt_in(channel=payload.channel, status=payload.status)
    return ConsentResponse(
        id=consent.id,
        channel=consent.channel,
        purpose=consent.purpose,
        status=consent.status,
        consent_text_version=consent.consent_text_version,
        captured_at=consent.captured_at,
        withdrawn_at=consent.withdrawn_at,
        is_demo=True,
        message=ack.notice,
    )


def create_demo_reorder(
    db: Session,
    payload: DemoReorderRequest,
    commerce_adapter: DemoCommerceAdapter,
) -> DemoReorderResponse | None:
    """Create simulated one-time reorder via DemoCommerceAdapter without payment details."""
    product = db.scalars(
        select(Product).where(Product.id == payload.product_id, Product.status == "active")
    ).first()
    if product is None:
        return None

    now = datetime.now(UTC)
    order_id = str(uuid4())
    total_price_minor = product.unit_price_minor * payload.quantity

    order = DemoOrder(
        id=order_id,
        product_id=product.id,
        batch_id=payload.batch_id,
        quantity=payload.quantity,
        unit_price_minor=product.unit_price_minor,
        currency=product.currency,
        total_price_minor=total_price_minor,
        status="simulated",
        source="trace2table_demo",
        is_demo=True,
        created_at=now,
    )
    db.add(order)
    db.add(
        AnalyticsEvent(
            id=str(uuid4()),
            event_name="demo_reorder_created",
            session_id=payload.session_id,
            qr_code_id=payload.qr_code_id,
            product_id=product.id,
            batch_id=payload.batch_id,
            occurred_at=now,
            source="web",
            properties={"quantity": payload.quantity, "simulated": True},
            is_demo=True,
        )
    )
    db.commit()

    adapter_res = commerce_adapter.create_reorder(
        order_id=order.id,
        product_name=product.name,
        quantity=payload.quantity,
        created_at=now,
    )
    return DemoReorderResponse(
        id=order.id,
        product_id=product.id,
        product_name=product.name,
        quantity=order.quantity,
        unit_price_minor=order.unit_price_minor,
        total_price_minor=order.total_price_minor,
        currency=order.currency,
        status="simulated",
        is_demo=True,
        created_at=adapter_res.created_at,
        notice=adapter_res.notice,
    )


def create_demo_subscription(
    db: Session,
    payload: DemoSubscriptionRequest,
    commerce_adapter: DemoCommerceAdapter,
) -> DemoSubscriptionResponse | None:
    """Create simulated subscription via DemoCommerceAdapter without payment details."""
    product = db.scalars(
        select(Product).where(Product.id == payload.product_id, Product.status == "active")
    ).first()
    if product is None:
        return None

    now = datetime.now(UTC)
    sub_id = str(uuid4())
    next_delivery = date.today() + timedelta(days=payload.frequency_days)

    subscription = DemoSubscription(
        id=sub_id,
        product_id=product.id,
        quantity=payload.quantity,
        frequency_days=payload.frequency_days,
        unit_price_minor=product.unit_price_minor,
        currency=product.currency,
        status="simulated",
        next_delivery_on=next_delivery,
        is_demo=True,
        created_at=now,
        updated_at=now,
    )
    db.add(subscription)
    db.add(
        AnalyticsEvent(
            id=str(uuid4()),
            event_name="demo_subscription_created",
            session_id=payload.session_id,
            qr_code_id=payload.qr_code_id,
            product_id=product.id,
            batch_id=payload.batch_id,
            occurred_at=now,
            source="web",
            properties={
                "quantity": payload.quantity,
                "frequency_days": payload.frequency_days,
                "simulated": True,
            },
            is_demo=True,
        )
    )
    db.commit()

    adapter_res = commerce_adapter.create_subscription(
        subscription_id=subscription.id,
        product_name=product.name,
        quantity=payload.quantity,
        frequency_days=payload.frequency_days,
        next_delivery_on=next_delivery,
        created_at=now,
    )
    return DemoSubscriptionResponse(
        id=subscription.id,
        product_id=product.id,
        product_name=product.name,
        quantity=subscription.quantity,
        frequency_days=subscription.frequency_days,
        unit_price_minor=subscription.unit_price_minor,
        currency=subscription.currency,
        status="simulated",
        next_delivery_on=adapter_res.next_delivery_on,
        is_demo=True,
        created_at=adapter_res.created_at,
        notice=adapter_res.notice,
    )
