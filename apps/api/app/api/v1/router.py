"""FastAPI /api/v1 router implementing Trace2Table contracts."""

import hmac
from typing import Annotated

from fastapi import APIRouter, Depends, Header, HTTPException, Query, status
from fastapi.responses import FileResponse, JSONResponse
from sqlalchemy import select, text
from sqlalchemy.orm import Session, joinedload

from app.adapters.demo import DemoCommerceAdapter, DemoMessagingAdapter, LocalReportStorageAdapter
from app.core.config import Settings, get_settings
from app.core.database import get_db
from app.models import Batch, Product
from app.schemas import (
    AdminOverviewResponse,
    BatchDetailResponse,
    ConsentCreateRequest,
    ConsentResponse,
    DemoChatRequest,
    DemoChatResponse,
    DemoReorderRequest,
    DemoReorderResponse,
    DemoResetResponse,
    DemoSubscriptionRequest,
    DemoSubscriptionResponse,
    EventCreateRequest,
    EventRecordResponse,
    ProductDetailResponse,
    ProductSummary,
    QrResolutionResponse,
    ReportSummary,
)
from app.services.analytics_service import (
    get_admin_overview,
    list_recent_events,
    record_analytics_event,
)
from app.services.chat_service import build_scripted_chat_reply
from app.services.qr_service import (
    _to_batch_summary,
    _to_report_summary,
    create_demo_reorder,
    create_demo_subscription,
    get_product_detail,
    get_published_report_for_batch,
    record_consent,
    resolve_qr_code,
)
from app.services.seed import ensure_demo_pdfs, reset_demo_data

router = APIRouter(prefix="/api/v1")


def _problem(status_code: int, title: str, detail: str, instance: str) -> HTTPException:
    return HTTPException(
        status_code=status_code,
        detail={
            "type": "about:blank",
            "title": title,
            "status": status_code,
            "detail": detail,
            "instance": instance,
        },
    )


def get_commerce_adapter() -> DemoCommerceAdapter:
    """Dependency returning configured CommerceAdapter."""
    return DemoCommerceAdapter()


def get_messaging_adapter() -> DemoMessagingAdapter:
    """Dependency returning configured MessagingAdapter."""
    return DemoMessagingAdapter()


def get_storage_adapter(
    settings: Annotated[Settings, Depends(get_settings)],
) -> LocalReportStorageAdapter:
    """Dependency returning ReportStorageAdapter."""
    ensure_demo_pdfs(settings.local_report_dir)
    return LocalReportStorageAdapter(settings.local_report_dir)


@router.get("/health", tags=["system"])
def health_check(db: Annotated[Session, Depends(get_db)]) -> JSONResponse:
    """Liveness and database readiness probe."""
    try:
        db.execute(text("SELECT 1"))
        return JSONResponse({"status": "ok", "database": "connected"})
    except Exception:
        return JSONResponse(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            content={"status": "degraded", "database": "unavailable"},
        )


@router.get("/qr/{code}", response_model=QrResolutionResponse, tags=["qr"])
def get_qr(code: str, db: Annotated[Session, Depends(get_db)]) -> QrResolutionResponse:
    """Resolve an active QR code to product, batch, report, and recipes."""
    state, payload = resolve_qr_code(db, code)
    if state == "not_found":
        raise _problem(
            status.HTTP_404_NOT_FOUND,
            "QR code not found",
            f"We could not find batch information for code '{code}'.",
            f"/api/v1/qr/{code}",
        )
    if state != "ok" or payload is None:
        raise _problem(
            status.HTTP_410_GONE,
            "QR code unavailable",
            f"This QR code ('{code}') is currently {state} and no longer active.",
            f"/api/v1/qr/{code}",
        )
    return payload


@router.get("/batches/{batch_id}", response_model=BatchDetailResponse, tags=["batches"])
def get_batch(batch_id: str, db: Annotated[Session, Depends(get_db)]) -> BatchDetailResponse:
    """Fetch public batch metadata."""
    batch = db.scalars(
        select(Batch).options(joinedload(Batch.product)).where(Batch.id == batch_id)
    ).first()
    if batch is None:
        raise _problem(
            status.HTTP_404_NOT_FOUND,
            "Batch not found",
            "Requested batch record does not exist.",
            f"/api/v1/batches/{batch_id}",
        )
    report = get_published_report_for_batch(db, batch.id)
    return BatchDetailResponse(
        batch=_to_batch_summary(batch, report is not None),
        product=ProductSummary.model_validate(batch.product),
        demo=True,
    )


@router.get("/batches/{batch_id}/report", response_model=ReportSummary, tags=["reports"])
def get_batch_report_metadata(
    batch_id: str, db: Annotated[Session, Depends(get_db)]
) -> ReportSummary:
    """Return report metadata and preview/download links without gating on consent."""
    report = get_published_report_for_batch(db, batch_id)
    if report is None:
        raise _problem(
            status.HTTP_404_NOT_FOUND,
            "Batch report unavailable",
            "No published report is currently available for this batch.",
            f"/api/v1/batches/{batch_id}/report",
        )
    return _to_report_summary(report, batch_id)


@router.get("/batches/{batch_id}/report/file", tags=["reports"])
def download_batch_report_file(
    batch_id: str,
    db: Annotated[Session, Depends(get_db)],
    storage: Annotated[LocalReportStorageAdapter, Depends(get_storage_adapter)],
    download: bool = Query(default=False),
) -> FileResponse:
    """Serve the batch PDF inline or as attachment; never gated on marketing consent."""
    report = get_published_report_for_batch(db, batch_id)
    if report is None:
        raise _problem(
            status.HTTP_404_NOT_FOUND,
            "Batch report unavailable",
            "No published report file exists for this batch.",
            f"/api/v1/batches/{batch_id}/report/file",
        )
    try:
        file_path = storage.resolve_report_path(report.object_key)
    except (FileNotFoundError, ValueError) as exc:
        raise _problem(
            status.HTTP_404_NOT_FOUND,
            "Report file missing",
            str(exc),
            f"/api/v1/batches/{batch_id}/report/file",
        ) from exc

    disposition = "attachment" if download else "inline"
    return FileResponse(
        path=file_path,
        media_type=report.content_type,
        headers={"Content-Disposition": f'{disposition}; filename="{file_path.name}"'},
    )


@router.get("/products", response_model=list[ProductSummary], tags=["products"])
def list_products(db: Annotated[Session, Depends(get_db)]) -> list[ProductSummary]:
    """List active catalog products."""
    products = db.scalars(
        select(Product).where(Product.status == "active").order_by(Product.name.asc())
    ).all()
    return [ProductSummary.model_validate(p) for p in products]


@router.get("/products/{id_or_slug}", response_model=ProductDetailResponse, tags=["products"])
def get_product(id_or_slug: str, db: Annotated[Session, Depends(get_db)]) -> ProductDetailResponse:
    """Get product detail, recipes, and linked active QR code."""
    detail = get_product_detail(db, id_or_slug)
    if detail is None:
        raise _problem(
            status.HTTP_404_NOT_FOUND,
            "Product not found",
            "Requested product could not be found.",
            f"/api/v1/products/{id_or_slug}",
        )
    return detail


@router.post(
    "/events",
    response_model=EventRecordResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["analytics"],
)
def post_event(
    payload: EventCreateRequest, db: Annotated[Session, Depends(get_db)]
) -> EventRecordResponse:
    """Record an approved, PII-free engagement event."""
    event = record_analytics_event(db, payload)
    return EventRecordResponse.model_validate(event)


@router.post(
    "/consents",
    response_model=ConsentResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["consent"],
)
def post_consent(
    payload: ConsentCreateRequest,
    db: Annotated[Session, Depends(get_db)],
    messaging: Annotated[DemoMessagingAdapter, Depends(get_messaging_adapter)],
) -> ConsentResponse:
    """Capture explicit purpose-specific consent grant or withdrawal."""
    return record_consent(db, payload, messaging)


@router.post(
    "/demo/reorders",
    response_model=DemoReorderResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["demo-commerce"],
)
def post_demo_reorder(
    payload: DemoReorderRequest,
    db: Annotated[Session, Depends(get_db)],
    commerce: Annotated[DemoCommerceAdapter, Depends(get_commerce_adapter)],
) -> DemoReorderResponse:
    """Simulate a one-time reorder without collecting payment details."""
    result = create_demo_reorder(db, payload, commerce)
    if result is None:
        raise _problem(
            status.HTTP_404_NOT_FOUND,
            "Product not found",
            "Selected product is unavailable for demo reorder.",
            "/api/v1/demo/reorders",
        )
    return result


@router.post(
    "/demo/subscriptions",
    response_model=DemoSubscriptionResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["demo-commerce"],
)
def post_demo_subscription(
    payload: DemoSubscriptionRequest,
    db: Annotated[Session, Depends(get_db)],
    commerce: Annotated[DemoCommerceAdapter, Depends(get_commerce_adapter)],
) -> DemoSubscriptionResponse:
    """Simulate a recurring subscription without collecting payment details."""
    result = create_demo_subscription(db, payload, commerce)
    if result is None:
        raise _problem(
            status.HTTP_404_NOT_FOUND,
            "Product not found",
            "Selected product is unavailable for demo subscription.",
            "/api/v1/demo/subscriptions",
        )
    return result


@router.post("/demo/chat", response_model=DemoChatResponse, tags=["demo-chat"])
def post_demo_chat(
    payload: DemoChatRequest, db: Annotated[Session, Depends(get_db)]
) -> DemoChatResponse:
    """P1 scripted interactive chat reply grounded in synthetic product records."""
    return build_scripted_chat_reply(db, payload)


@router.get("/admin/overview", response_model=AdminOverviewResponse, tags=["admin"])
def get_overview(
    db: Annotated[Session, Depends(get_db)],
    days: int = Query(default=30, ge=1, le=365),
    product_id: str | None = Query(default=None),
    batch_id: str | None = Query(default=None),
) -> AdminOverviewResponse:
    """Return event-derived engagement summary with optional product/batch filters."""
    return get_admin_overview(db, days=days, product_id=product_id, batch_id=batch_id)


@router.get("/admin/events", response_model=list[EventRecordResponse], tags=["admin"])
def get_events(
    db: Annotated[Session, Depends(get_db)],
    product_id: str | None = Query(default=None),
    batch_id: str | None = Query(default=None),
    event_name: str | None = Query(default=None),
    limit: int = Query(default=30, ge=1, le=200),
) -> list[EventRecordResponse]:
    """Return filtered recent analytics event feed."""
    events = list_recent_events(
        db,
        product_id=product_id,
        batch_id=batch_id,
        event_name=event_name,
        limit=limit,
    )
    return [EventRecordResponse.model_validate(e) for e in events]


@router.post("/admin/demo/reset", response_model=DemoResetResponse, tags=["admin"])
def post_demo_reset(
    db: Annotated[Session, Depends(get_db)],
    settings: Annotated[Settings, Depends(get_settings)],
    x_demo_admin_key: Annotated[str | None, Header()] = None,
) -> DemoResetResponse:
    """
    Deterministic dev-only demo state reset (ADR-0007).

    Strictly gated behind APP_ENV=local and valid X-Demo-Admin-Key header.
    """
    if settings.app_env != "local":
        raise _problem(
            status.HTTP_403_FORBIDDEN,
            "Demo reset disabled",
            "Demo reset endpoint is only available when APP_ENV=local.",
            "/api/v1/admin/demo/reset",
        )
    if not x_demo_admin_key or not hmac.compare_digest(
        x_demo_admin_key, settings.demo_admin_key
    ):
        raise _problem(
            status.HTTP_401_UNAUTHORIZED,
            "Invalid admin key",
            "Valid X-Demo-Admin-Key header is required to reset demo data.",
            "/api/v1/admin/demo/reset",
        )
    counts = reset_demo_data(db)
    return DemoResetResponse(status="reset_complete", **counts, is_demo=True)
