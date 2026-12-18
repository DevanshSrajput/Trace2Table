"""Initial Trace2Table relational schema (11 tables from BACKEND_SCHEMA.md).

Revision ID: 0001_initial
Revises:
Create Date: 2026-12-16
"""

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision = "0001_initial"
down_revision = None
branch_labels = None
depends_on = None

JSON_TYPE = sa.JSON().with_variant(postgresql.JSONB(astext_type=sa.Text()), "postgresql")


def upgrade() -> None:
    op.create_table(
        "products",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("sku", sa.String(length=64), unique=True),
        sa.Column("slug", sa.String(length=120), nullable=False, unique=True),
        sa.Column("name", sa.String(length=200), nullable=False),
        sa.Column("short_description", sa.Text()),
        sa.Column("description", sa.Text()),
        sa.Column("pack_size_label", sa.String(length=80)),
        sa.Column("category", sa.String(length=80)),
        sa.Column("image_url", sa.Text()),
        sa.Column("unit_price_minor", sa.BigInteger(), nullable=False, server_default="14900"),
        sa.Column("currency", sa.String(length=3), nullable=False, server_default="INR"),
        sa.Column("status", sa.String(length=20), nullable=False, server_default="active"),
        sa.Column("is_demo", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint("status IN ('draft','active','archived')", name="ck_products_status"),
    )

    op.create_table(
        "batches",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("product_id", sa.String(length=36), sa.ForeignKey("products.id"), nullable=False),
        sa.Column("batch_code", sa.String(length=80), nullable=False, unique=True),
        sa.Column("manufactured_on", sa.Date()),
        sa.Column("best_before", sa.Date()),
        sa.Column("source_reference", sa.String(length=200)),
        sa.Column("public_summary", sa.Text()),
        sa.Column("verification_status", sa.String(length=40), nullable=False),
        sa.Column("status", sa.String(length=20), nullable=False, server_default="active"),
        sa.Column("is_demo", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint(
            "verification_status IN "
            "('information_available','report_available','under_review','unavailable')",
            name="ck_batches_verification_status",
        ),
        sa.CheckConstraint("status IN ('draft','active','retired')", name="ck_batches_status"),
    )

    op.create_table(
        "qr_codes",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("batch_id", sa.String(length=36), sa.ForeignKey("batches.id"), nullable=False),
        sa.Column("code", sa.String(length=100), nullable=False, unique=True),
        sa.Column("status", sa.String(length=20), nullable=False, server_default="active"),
        sa.Column("destination_path", sa.Text()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint("status IN ('active','paused','retired')", name="ck_qr_codes_status"),
    )

    op.create_table(
        "lab_reports",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("batch_id", sa.String(length=36), sa.ForeignKey("batches.id"), nullable=False),
        sa.Column("title", sa.String(length=240), nullable=False),
        sa.Column("laboratory_name", sa.String(length=200)),
        sa.Column("report_reference", sa.String(length=120)),
        sa.Column("report_date", sa.Date()),
        sa.Column("object_key", sa.Text(), nullable=False),
        sa.Column("content_type", sa.String(length=100), nullable=False),
        sa.Column("file_size_bytes", sa.BigInteger()),
        sa.Column("is_illustrative", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("status", sa.String(length=20), nullable=False, server_default="published"),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint(
            "status IN ('draft','published','withdrawn')", name="ck_lab_reports_status"
        ),
    )

    op.create_table(
        "product_media",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("product_id", sa.String(length=36), sa.ForeignKey("products.id"), nullable=False),
        sa.Column("media_url", sa.Text(), nullable=False),
        sa.Column("alt_text", sa.Text()),
        sa.Column("sort_order", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
    )

    op.create_table(
        "recipes",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("product_id", sa.String(length=36), sa.ForeignKey("products.id")),
        sa.Column("slug", sa.String(length=120), nullable=False, unique=True),
        sa.Column("title", sa.String(length=200), nullable=False),
        sa.Column("summary", sa.Text()),
        sa.Column("image_url", sa.Text()),
        sa.Column("prep_minutes", sa.Integer()),
        sa.Column("content", JSON_TYPE, nullable=False),
        sa.Column("status", sa.String(length=20), nullable=False, server_default="published"),
        sa.Column("is_demo", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint("status IN ('draft','published','archived')", name="ck_recipes_status"),
    )

    op.create_table(
        "customers",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("external_customer_ref", sa.String(length=120), unique=True),
        sa.Column("display_name", sa.String(length=160)),
        sa.Column("phone_e164", sa.String(length=32)),
        sa.Column("email", sa.String(length=200)),
        sa.Column("identity_source", sa.String(length=80)),
        sa.Column("is_demo", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
    )

    op.create_table(
        "consents",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("customer_id", sa.String(length=36), sa.ForeignKey("customers.id")),
        sa.Column("channel", sa.String(length=20), nullable=False),
        sa.Column("purpose", sa.String(length=120), nullable=False),
        sa.Column("status", sa.String(length=20), nullable=False),
        sa.Column("consent_text_version", sa.String(length=40), nullable=False),
        sa.Column("source", sa.String(length=80), nullable=False),
        sa.Column("captured_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("withdrawn_at", sa.DateTime(timezone=True)),
        sa.Column("evidence", JSON_TYPE, nullable=False),
        sa.CheckConstraint("channel IN ('whatsapp','email','sms')", name="ck_consents_channel"),
        sa.CheckConstraint("status IN ('granted','withdrawn')", name="ck_consents_status"),
    )
    op.create_index(
        "idx_consents_customer_channel",
        "consents",
        ["customer_id", "channel", "purpose", "captured_at"],
    )

    op.create_table(
        "analytics_events",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("event_name", sa.String(length=80), nullable=False),
        sa.Column("session_id", sa.String(length=120), nullable=False),
        sa.Column("qr_code_id", sa.String(length=36), sa.ForeignKey("qr_codes.id")),
        sa.Column("product_id", sa.String(length=36), sa.ForeignKey("products.id")),
        sa.Column("batch_id", sa.String(length=36), sa.ForeignKey("batches.id")),
        sa.Column("customer_id", sa.String(length=36), sa.ForeignKey("customers.id")),
        sa.Column("occurred_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("source", sa.String(length=40), nullable=False, server_default="web"),
        sa.Column("properties", JSON_TYPE, nullable=False),
        sa.Column("is_demo", sa.Boolean(), nullable=False, server_default=sa.true()),
    )
    op.create_index("idx_events_time", "analytics_events", ["occurred_at"])
    op.create_index("idx_events_name_time", "analytics_events", ["event_name", "occurred_at"])
    op.create_index("idx_events_product_time", "analytics_events", ["product_id", "occurred_at"])
    op.create_index("idx_events_batch_time", "analytics_events", ["batch_id", "occurred_at"])

    op.create_table(
        "demo_orders",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("customer_id", sa.String(length=36), sa.ForeignKey("customers.id")),
        sa.Column("product_id", sa.String(length=36), sa.ForeignKey("products.id"), nullable=False),
        sa.Column("batch_id", sa.String(length=36), sa.ForeignKey("batches.id")),
        sa.Column("quantity", sa.Integer(), nullable=False),
        sa.Column("unit_price_minor", sa.BigInteger(), nullable=False),
        sa.Column("currency", sa.String(length=3), nullable=False, server_default="INR"),
        sa.Column("total_price_minor", sa.BigInteger(), nullable=False),
        sa.Column("status", sa.String(length=20), nullable=False, server_default="simulated"),
        sa.Column("source", sa.String(length=60), nullable=False),
        sa.Column("is_demo", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint("quantity > 0", name="ck_demo_orders_quantity"),
        sa.CheckConstraint("unit_price_minor >= 0", name="ck_demo_orders_unit_price"),
        sa.CheckConstraint("total_price_minor >= 0", name="ck_demo_orders_total_price"),
        sa.CheckConstraint("status IN ('simulated','cancelled')", name="ck_demo_orders_status"),
    )

    op.create_table(
        "demo_subscriptions",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("customer_id", sa.String(length=36), sa.ForeignKey("customers.id")),
        sa.Column("product_id", sa.String(length=36), sa.ForeignKey("products.id"), nullable=False),
        sa.Column("quantity", sa.Integer(), nullable=False),
        sa.Column("frequency_days", sa.Integer(), nullable=False),
        sa.Column("unit_price_minor", sa.BigInteger(), nullable=False),
        sa.Column("currency", sa.String(length=3), nullable=False, server_default="INR"),
        sa.Column("status", sa.String(length=20), nullable=False, server_default="simulated"),
        sa.Column("next_delivery_on", sa.Date()),
        sa.Column("is_demo", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint("quantity > 0", name="ck_demo_subs_quantity"),
        sa.CheckConstraint("frequency_days IN (15,30,45)", name="ck_demo_subs_freq"),
        sa.CheckConstraint("unit_price_minor >= 0", name="ck_demo_subs_unit_price"),
        sa.CheckConstraint(
            "status IN ('simulated','paused','cancelled')", name="ck_demo_subs_status"
        ),
    )


def downgrade() -> None:
    for table in (
        "demo_subscriptions",
        "demo_orders",
        "analytics_events",
        "consents",
        "customers",
        "recipes",
        "product_media",
        "lab_reports",
        "qr_codes",
        "batches",
        "products",
    ):
        op.drop_table(table)
