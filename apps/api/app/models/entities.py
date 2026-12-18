"""SQLAlchemy 2 ORM models aligned with Initial_Docs/BACKEND_SCHEMA.md."""

from datetime import UTC, date, datetime
from typing import Any
from uuid import uuid4

from sqlalchemy import (
    JSON,
    BigInteger,
    Boolean,
    CheckConstraint,
    Date,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base

# Use JSONB on PostgreSQL and standard JSON on SQLite (ADR-0003).
JSONVariant = JSON().with_variant(JSONB(), "postgresql")


def _new_uuid() -> str:
    return str(uuid4())


def _utcnow() -> datetime:
    return datetime.now(UTC)


class Product(Base):
    """Catalog product displayed on QR landing and discovery views."""

    __tablename__ = "products"
    __table_args__ = (
        CheckConstraint("status IN ('draft','active','archived')", name="ck_products_status"),
    )

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_new_uuid)
    sku: Mapped[str | None] = mapped_column(String(64), unique=True)
    slug: Mapped[str] = mapped_column(String(120), nullable=False, unique=True)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    short_description: Mapped[str | None] = mapped_column(Text)
    description: Mapped[str | None] = mapped_column(Text)
    pack_size_label: Mapped[str | None] = mapped_column(String(80))
    category: Mapped[str | None] = mapped_column(String(80))
    image_url: Mapped[str | None] = mapped_column(Text)
    unit_price_minor: Mapped[int] = mapped_column(BigInteger, nullable=False, default=14900)
    currency: Mapped[str] = mapped_column(String(3), nullable=False, default="INR")
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="active")
    is_demo: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=_utcnow, onupdate=_utcnow
    )

    batches: Mapped[list["Batch"]] = relationship(back_populates="product")
    media: Mapped[list["ProductMedia"]] = relationship(back_populates="product")
    recipes: Mapped[list["Recipe"]] = relationship(back_populates="product")


class Batch(Base):
    """Specific production lot tied to QR codes and lab reports."""

    __tablename__ = "batches"
    __table_args__ = (
        CheckConstraint(
            "verification_status IN "
            "('information_available','report_available','under_review','unavailable')",
            name="ck_batches_verification_status",
        ),
        CheckConstraint("status IN ('draft','active','retired')", name="ck_batches_status"),
    )

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_new_uuid)
    product_id: Mapped[str] = mapped_column(ForeignKey("products.id"), nullable=False)
    batch_code: Mapped[str] = mapped_column(String(80), nullable=False, unique=True)
    manufactured_on: Mapped[date | None] = mapped_column(Date)
    best_before: Mapped[date | None] = mapped_column(Date)
    source_reference: Mapped[str | None] = mapped_column(String(200))
    public_summary: Mapped[str | None] = mapped_column(Text)
    verification_status: Mapped[str] = mapped_column(
        String(40), nullable=False, default="information_available"
    )
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="active")
    is_demo: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=_utcnow, onupdate=_utcnow
    )

    product: Mapped["Product"] = relationship(back_populates="batches")
    qr_codes: Mapped[list["QrCode"]] = relationship(back_populates="batch")
    lab_reports: Mapped[list["LabReport"]] = relationship(back_populates="batch")


class QrCode(Base):
    """Public non-sequential QR identifier mapping to a batch."""

    __tablename__ = "qr_codes"
    __table_args__ = (
        CheckConstraint("status IN ('active','paused','retired')", name="ck_qr_codes_status"),
    )

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_new_uuid)
    batch_id: Mapped[str] = mapped_column(ForeignKey("batches.id"), nullable=False)
    code: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="active")
    destination_path: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utcnow)

    batch: Mapped["Batch"] = relationship(back_populates="qr_codes")


class LabReport(Base):
    """Illustrative or authorized laboratory report metadata bound to a batch."""

    __tablename__ = "lab_reports"
    __table_args__ = (
        CheckConstraint(
            "status IN ('draft','published','withdrawn')", name="ck_lab_reports_status"
        ),
    )

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_new_uuid)
    batch_id: Mapped[str] = mapped_column(ForeignKey("batches.id"), nullable=False)
    title: Mapped[str] = mapped_column(String(240), nullable=False)
    laboratory_name: Mapped[str | None] = mapped_column(String(200))
    report_reference: Mapped[str | None] = mapped_column(String(120))
    report_date: Mapped[date | None] = mapped_column(Date)
    object_key: Mapped[str] = mapped_column(Text, nullable=False)
    content_type: Mapped[str] = mapped_column(
        String(100), nullable=False, default="application/pdf"
    )
    file_size_bytes: Mapped[int | None] = mapped_column(BigInteger)
    is_illustrative: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="published")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=_utcnow, onupdate=_utcnow
    )

    batch: Mapped["Batch"] = relationship(back_populates="lab_reports")


class ProductMedia(Base):
    """Supporting product imagery metadata."""

    __tablename__ = "product_media"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_new_uuid)
    product_id: Mapped[str] = mapped_column(ForeignKey("products.id"), nullable=False)
    media_url: Mapped[str] = mapped_column(Text, nullable=False)
    alt_text: Mapped[str | None] = mapped_column(Text)
    sort_order: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utcnow)

    product: Mapped["Product"] = relationship(back_populates="media")


class Recipe(Base):
    """Culinary/usage inspiration linked to a product."""

    __tablename__ = "recipes"
    __table_args__ = (
        CheckConstraint("status IN ('draft','published','archived')", name="ck_recipes_status"),
    )

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_new_uuid)
    product_id: Mapped[str | None] = mapped_column(ForeignKey("products.id"))
    slug: Mapped[str] = mapped_column(String(120), nullable=False, unique=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    summary: Mapped[str | None] = mapped_column(Text)
    image_url: Mapped[str | None] = mapped_column(Text)
    prep_minutes: Mapped[int | None] = mapped_column(Integer)
    content: Mapped[dict[str, Any]] = mapped_column(JSONVariant, nullable=False, default=dict)
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="published")
    is_demo: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utcnow)

    product: Mapped["Product | None"] = relationship(back_populates="recipes")


class Customer(Base):
    """Optional synthetic customer profile for demo consent and reorder simulation."""

    __tablename__ = "customers"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_new_uuid)
    external_customer_ref: Mapped[str | None] = mapped_column(String(120), unique=True)
    display_name: Mapped[str | None] = mapped_column(String(160))
    phone_e164: Mapped[str | None] = mapped_column(String(32))
    email: Mapped[str | None] = mapped_column(String(200))
    identity_source: Mapped[str | None] = mapped_column(String(80))
    is_demo: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=_utcnow, onupdate=_utcnow
    )


class Consent(Base):
    """Purpose- and channel-specific marketing opt-in/withdrawal audit record."""

    __tablename__ = "consents"
    __table_args__ = (
        CheckConstraint("channel IN ('whatsapp','email','sms')", name="ck_consents_channel"),
        CheckConstraint("status IN ('granted','withdrawn')", name="ck_consents_status"),
        Index(
            "idx_consents_customer_channel",
            "customer_id",
            "channel",
            "purpose",
            "captured_at",
        ),
    )

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_new_uuid)
    customer_id: Mapped[str | None] = mapped_column(ForeignKey("customers.id"))
    channel: Mapped[str] = mapped_column(String(20), nullable=False)
    purpose: Mapped[str] = mapped_column(String(120), nullable=False)
    status: Mapped[str] = mapped_column(String(20), nullable=False)
    consent_text_version: Mapped[str] = mapped_column(String(40), nullable=False)
    source: Mapped[str] = mapped_column(String(80), nullable=False)
    captured_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utcnow)
    withdrawn_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    evidence: Mapped[dict[str, Any]] = mapped_column(JSONVariant, nullable=False, default=dict)


class AnalyticsEvent(Base):
    """PII-free interaction telemetry feeding the admin engagement funnel."""

    __tablename__ = "analytics_events"
    __table_args__ = (
        Index("idx_events_time", "occurred_at"),
        Index("idx_events_name_time", "event_name", "occurred_at"),
        Index("idx_events_product_time", "product_id", "occurred_at"),
        Index("idx_events_batch_time", "batch_id", "occurred_at"),
    )

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_new_uuid)
    event_name: Mapped[str] = mapped_column(String(80), nullable=False)
    session_id: Mapped[str] = mapped_column(String(120), nullable=False)
    qr_code_id: Mapped[str | None] = mapped_column(ForeignKey("qr_codes.id"))
    product_id: Mapped[str | None] = mapped_column(ForeignKey("products.id"))
    batch_id: Mapped[str | None] = mapped_column(ForeignKey("batches.id"))
    customer_id: Mapped[str | None] = mapped_column(ForeignKey("customers.id"))
    occurred_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utcnow)
    source: Mapped[str] = mapped_column(String(40), nullable=False, default="web")
    properties: Mapped[dict[str, Any]] = mapped_column(JSONVariant, nullable=False, default=dict)
    is_demo: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)


class DemoOrder(Base):
    """Simulated one-time reorder record (zero payment details)."""

    __tablename__ = "demo_orders"
    __table_args__ = (
        CheckConstraint("quantity > 0", name="ck_demo_orders_quantity"),
        CheckConstraint("unit_price_minor >= 0", name="ck_demo_orders_unit_price"),
        CheckConstraint("total_price_minor >= 0", name="ck_demo_orders_total_price"),
        CheckConstraint("status IN ('simulated','cancelled')", name="ck_demo_orders_status"),
    )

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_new_uuid)
    customer_id: Mapped[str | None] = mapped_column(ForeignKey("customers.id"))
    product_id: Mapped[str] = mapped_column(ForeignKey("products.id"), nullable=False)
    batch_id: Mapped[str | None] = mapped_column(ForeignKey("batches.id"))
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)
    unit_price_minor: Mapped[int] = mapped_column(BigInteger, nullable=False)
    currency: Mapped[str] = mapped_column(String(3), nullable=False, default="INR")
    total_price_minor: Mapped[int] = mapped_column(BigInteger, nullable=False)
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="simulated")
    source: Mapped[str] = mapped_column(String(60), nullable=False, default="trace2table_demo")
    is_demo: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utcnow)


class DemoSubscription(Base):
    """Simulated recurring subscription record (zero payment details)."""

    __tablename__ = "demo_subscriptions"
    __table_args__ = (
        CheckConstraint("quantity > 0", name="ck_demo_subs_quantity"),
        CheckConstraint("frequency_days IN (15,30,45)", name="ck_demo_subs_freq"),
        CheckConstraint("unit_price_minor >= 0", name="ck_demo_subs_unit_price"),
        CheckConstraint(
            "status IN ('simulated','paused','cancelled')", name="ck_demo_subs_status"
        ),
    )

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_new_uuid)
    customer_id: Mapped[str | None] = mapped_column(ForeignKey("customers.id"))
    product_id: Mapped[str] = mapped_column(ForeignKey("products.id"), nullable=False)
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)
    frequency_days: Mapped[int] = mapped_column(Integer, nullable=False)
    unit_price_minor: Mapped[int] = mapped_column(BigInteger, nullable=False)
    currency: Mapped[str] = mapped_column(String(3), nullable=False, default="INR")
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="simulated")
    next_delivery_on: Mapped[date | None] = mapped_column(Date)
    is_demo: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=_utcnow, onupdate=_utcnow
    )
