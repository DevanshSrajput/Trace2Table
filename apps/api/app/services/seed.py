"""Idempotent synthetic seed & deterministic demo reset service."""

from dataclasses import dataclass
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from typing import Any
from uuid import uuid4

from sqlalchemy import delete, func, select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.models import (
    AnalyticsEvent,
    Batch,
    Consent,
    Customer,
    DemoOrder,
    DemoSubscription,
    LabReport,
    Product,
    ProductMedia,
    QrCode,
    Recipe,
)
from app.services.pdf_generator import write_report_pdf


@dataclass(frozen=True)
class DemoSeedRecord:
    """Typed synthetic catalog, batch, QR, report, and recipe seed tuple."""

    product_id: str
    sku: str
    slug: str
    name: str
    short_description: str
    description: str
    pack_size_label: str
    category: str
    image_url: str
    unit_price_minor: int
    batch_id: str
    batch_code: str
    manufactured_on: date
    best_before: date
    source_reference: str
    public_summary: str
    qr_id: str
    qr_code: str
    report_id: str
    report_title: str
    report_ref: str
    report_date: date
    report_file: str
    recipe_id: str
    recipe_slug: str
    recipe_title: str
    recipe_summary: str
    recipe_minutes: int
    recipe_content: dict[str, Any]


DEMO_RECORDS: list[DemoSeedRecord] = [
    DemoSeedRecord(
        product_id="11111111-1111-4111-8111-111111111101",
        sku="DEMO-SKU-TOOR-1KG",
        slug="organic-toor-dal",
        name="Organic Toor Dal (Demo)",
        short_description="Unpolished split pigeon peas packed in small synthetic demo batches.",
        description=(
            "Illustrative pantry staple entry for Trace2Table's post-purchase QR prototype. "
            "Shows batch transparency, usage ideas, and optional reorder in one calm flow."
        ),
        pack_size_label="1 kg Kraft Pouch",
        category="Pulses & Lentils",
        image_url="/demo-assets/toor-dal.jpg",
        unit_price_minor=24500,
        batch_id="22222222-2222-4222-8222-222222222201",
        batch_code="DEMO-BATCH-001",
        manufactured_on=date(2026, 10, 14),
        best_before=date(2027, 10, 13),
        source_reference="Synthetic Demo Mill Lot A-14",
        public_summary="Packed for illustrative demo verification. Sample batch metadata only.",
        qr_id="33333333-3333-4333-8333-333333333301",
        qr_code="DEMO-QR-TOOR-001",
        report_id="44444444-4444-4444-8444-444444444401",
        report_title="Illustrative Batch Report — DEMO-BATCH-001",
        report_ref="DEMO-RPT-2026-001",
        report_date=date(2026, 10, 16),
        report_file="demo-batch-001-report.pdf",
        recipe_id="55555555-5555-4555-8555-555555555501",
        recipe_slug="homestyle-toor-dal-tadka",
        recipe_title="Homestyle Jeera Toor Dal Tadka (Demo)",
        recipe_summary=(
            "A comforting 25-minute everyday dal tempered with cumin, garlic, and ghee."
        ),
        recipe_minutes=25,
        recipe_content={
            "servings": "4 servings",
            "ingredients": [
                "1 cup Organic Toor Dal (Demo), rinsed",
                "3 cups water, 1/2 tsp turmeric",
                "1 tbsp ghee, 1 tsp cumin seeds, 2 cloves garlic, pinch of hing",
            ],
            "steps": [
                "Simmer or pressure-cook rinsed dal with turmeric until soft and creamy.",
                "Warm ghee in a small pan; sizzle cumin and sliced garlic until fragrant.",
                "Fold tempering into the dal and finish with fresh coriander.",
            ],
        },
    ),
    DemoSeedRecord(
        product_id="11111111-1111-4111-8111-111111111102",
        sku="DEMO-SKU-MOONG-500G",
        slug="organic-moong-dal",
        name="Organic Moong Dal (Demo)",
        short_description=(
            "Light, quick-cooking yellow split mung lentils (synthetic demo record)."
        ),
        description=(
            "Illustrative everyday lentil SKU demonstrating batch traceability, accessible PDF "
            "viewing, and recurring replenishment options without live checkout."
        ),
        pack_size_label="500 g Kraft Pouch",
        category="Pulses & Lentils",
        image_url="/demo-assets/moong-dal.jpg",
        unit_price_minor=16500,
        batch_id="22222222-2222-4222-8222-222222222202",
        batch_code="DEMO-BATCH-002",
        manufactured_on=date(2026, 11, 2),
        best_before=date(2027, 11, 1),
        source_reference="Synthetic Demo Mill Lot B-02",
        public_summary="Packed for illustrative demo verification. Sample batch metadata only.",
        qr_id="33333333-3333-4333-8333-333333333302",
        qr_code="DEMO-QR-MOONG-001",
        report_id="44444444-4444-4444-8444-444444444402",
        report_title="Illustrative Batch Report — DEMO-BATCH-002",
        report_ref="DEMO-RPT-2026-002",
        report_date=date(2026, 11, 4),
        report_file="demo-batch-002-report.pdf",
        recipe_id="55555555-5555-4555-8555-555555555502",
        recipe_slug="ginger-moong-khichdi",
        recipe_title="Warm Ginger Moong Dal Khichdi (Demo)",
        recipe_summary="One-pot soothing lentil and rice bowl ready in 20 minutes.",
        recipe_minutes=20,
        recipe_content={
            "servings": "3 servings",
            "ingredients": [
                "1/2 cup Organic Moong Dal (Demo)",
                "1/2 cup rice, 1 tsp grated ginger, 1/2 tsp turmeric",
                "1 tbsp ghee and whole black peppercorns",
            ],
            "steps": [
                "Rinse dal and rice together until water runs clear.",
                "Cook gently with ginger, turmeric, and 3.5 cups water until porridge-soft.",
                "Top with warm peppercorn ghee right before serving.",
            ],
        },
    ),
    DemoSeedRecord(
        product_id="11111111-1111-4111-8111-111111111103",
        sku="DEMO-SKU-RICE-1KG",
        slug="organic-brown-rice",
        name="Organic Brown Rice (Demo)",
        short_description="Wholegrain unpolished brown rice (synthetic demo record).",
        description=(
            "Illustrative wholegrain staple demonstrating batch report transparency, culinary "
            "pairing, and subscription cadence selection."
        ),
        pack_size_label="1 kg Kraft Pouch",
        category="Grains & Staples",
        image_url="/demo-assets/brown-rice.jpg",
        unit_price_minor=19500,
        batch_id="22222222-2222-4222-8222-222222222203",
        batch_code="DEMO-BATCH-003",
        manufactured_on=date(2026, 11, 18),
        best_before=date(2027, 11, 17),
        source_reference="Synthetic Demo Harvest Lot C-18",
        public_summary="Packed for illustrative demo verification. Sample batch metadata only.",
        qr_id="33333333-3333-4333-8333-333333333303",
        qr_code="DEMO-QR-RICE-001",
        report_id="44444444-4444-4444-8444-444444444403",
        report_title="Illustrative Batch Report — DEMO-BATCH-003",
        report_ref="DEMO-RPT-2026-003",
        report_date=date(2026, 11, 20),
        report_file="demo-batch-003-report.pdf",
        recipe_id="55555555-5555-4555-8555-555555555503",
        recipe_slug="toasted-garlic-brown-rice",
        recipe_title="Toasted Garlic & Herb Brown Rice Bowl (Demo)",
        recipe_summary=(
            "Nutty, fluffy wholegrain rice finished with toasted garlic and lemon zest."
        ),
        recipe_minutes=35,
        recipe_content={
            "servings": "4 servings",
            "ingredients": [
                "1 cup Organic Brown Rice (Demo), soaked 20 minutes",
                "2.25 cups water, 1 bay leaf, 1/2 tsp sea salt",
                "1 tbsp cold-pressed oil, 3 sliced garlic cloves, fresh herbs",
            ],
            "steps": [
                "Simmer soaked brown rice with bay leaf and salt, covered, for 28 minutes.",
                "Rest off heat for 5 minutes before fluffing with a fork.",
                "Toss with warm toasted garlic oil and chopped herbs.",
            ],
        },
    ),
]

RETIRED_QR_ID = "33333333-3333-4333-8333-333333333399"
RETIRED_QR_CODE = "DEMO-QR-RETIRED-001"


def ensure_demo_pdfs(report_dir: Path) -> dict[str, int]:
    """Generate the 3 illustrative demo PDFs if missing or stale and return sizes."""
    sizes: dict[str, int] = {}
    for item in DEMO_RECORDS:
        target = report_dir / item.report_file
        size = write_report_pdf(
            target,
            title=item.report_title,
            product_name=item.name,
            batch_code=item.batch_code,
            report_reference=item.report_ref,
            report_date=str(item.report_date),
            summary_lines=[
                f"Pack Format: {item.pack_size_label}",
                f"Source Reference: {item.source_reference}",
                f"Manufactured On: {item.manufactured_on} | Best Before: {item.best_before}",
                "Illustrative demo PDF generated locally for Trace2Table prototype walkthrough.",
            ],
        )
        sizes[item.report_file] = size
    return sizes


def _seed_records(db: Session) -> dict[str, int]:
    settings = get_settings()
    pdf_sizes = ensure_demo_pdfs(settings.local_report_dir)

    for item in DEMO_RECORDS:
        product = Product(
            id=item.product_id,
            sku=item.sku,
            slug=item.slug,
            name=item.name,
            short_description=item.short_description,
            description=item.description,
            pack_size_label=item.pack_size_label,
            category=item.category,
            image_url=item.image_url,
            unit_price_minor=item.unit_price_minor,
            currency="INR",
            status="active",
            is_demo=True,
        )
        db.add(product)
        db.add(
            ProductMedia(
                id=str(uuid4()),
                product_id=product.id,
                media_url=item.image_url,
                alt_text=f"{item.name} studio packaging preview",
                sort_order=0,
            )
        )

        batch = Batch(
            id=item.batch_id,
            product_id=product.id,
            batch_code=item.batch_code,
            manufactured_on=item.manufactured_on,
            best_before=item.best_before,
            source_reference=item.source_reference,
            public_summary=item.public_summary,
            verification_status="report_available",
            status="active",
            is_demo=True,
        )
        db.add(batch)

        db.add(
            QrCode(
                id=item.qr_id,
                batch_id=batch.id,
                code=item.qr_code,
                status="active",
                destination_path=f"/q/{item.qr_code}",
            )
        )

        db.add(
            LabReport(
                id=item.report_id,
                batch_id=batch.id,
                title=item.report_title,
                laboratory_name="Illustrative Demo Lab Record",
                report_reference=item.report_ref,
                report_date=item.report_date,
                object_key=item.report_file,
                content_type="application/pdf",
                file_size_bytes=pdf_sizes[item.report_file],
                is_illustrative=True,
                status="published",
            )
        )

        db.add(
            Recipe(
                id=item.recipe_id,
                product_id=product.id,
                slug=item.recipe_slug,
                title=item.recipe_title,
                summary=item.recipe_summary,
                image_url=item.image_url,
                prep_minutes=item.recipe_minutes,
                content=dict(item.recipe_content),
                status="published",
                is_demo=True,
            )
        )

    db.add(
        QrCode(
            id=RETIRED_QR_ID,
            batch_id=DEMO_RECORDS[0].batch_id,
            code=RETIRED_QR_CODE,
            status="retired",
            destination_path=f"/q/{RETIRED_QR_CODE}",
        )
    )
    db.flush()

    now = datetime.now(UTC)
    seeded_events: list[tuple[int, str, int, str]] = [
        (0, "qr_landing_viewed", 14, "seed-session-toor"),
        (0, "report_opened", 11, "seed-session-toor"),
        (0, "recipe_opened", 6, "seed-session-toor"),
        (0, "consent_granted", 4, "seed-session-toor"),
        (0, "demo_reorder_created", 3, "seed-session-toor"),
        (0, "demo_subscription_created", 2, "seed-session-toor"),
        (1, "qr_landing_viewed", 9, "seed-session-moong"),
        (1, "report_opened", 7, "seed-session-moong"),
        (1, "consent_granted", 2, "seed-session-moong"),
        (1, "demo_reorder_created", 2, "seed-session-moong"),
        (2, "qr_landing_viewed", 7, "seed-session-rice"),
        (2, "report_opened", 5, "seed-session-rice"),
        (2, "product_details_viewed", 4, "seed-session-rice"),
        (2, "demo_subscription_created", 1, "seed-session-rice"),
    ]
    event_count = 0
    for rec_idx, event_name, count, session_prefix in seeded_events:
        rec = DEMO_RECORDS[rec_idx]
        for idx in range(count):
            event_count += 1
            db.add(
                AnalyticsEvent(
                    id=str(uuid4()),
                    event_name=event_name,
                    session_id=f"{session_prefix}-{idx + 1}",
                    qr_code_id=rec.qr_id,
                    product_id=rec.product_id,
                    batch_id=rec.batch_id,
                    occurred_at=now - timedelta(hours=(event_count * 2)),
                    source="seed_demo",
                    properties={"seeded": True},
                    is_demo=True,
                )
            )

    db.commit()
    return {
        "products_seeded": len(DEMO_RECORDS),
        "batches_seeded": len(DEMO_RECORDS),
        "qr_codes_seeded": len(DEMO_RECORDS) + 1,
        "events_seeded": event_count,
    }


def seed_if_empty(db: Session) -> None:
    """Seed synthetic demo data only when products table is empty."""
    existing_count = db.scalar(select(func.count()).select_from(Product)) or 0
    if existing_count == 0:
        _seed_records(db)
    else:
        ensure_demo_pdfs(get_settings().local_report_dir)


def reset_demo_data(db: Session) -> dict[str, int]:
    """Deterministically reset demo database records to known baseline state."""
    for model in (
        AnalyticsEvent,
        DemoSubscription,
        DemoOrder,
        Consent,
        Customer,
        Recipe,
        ProductMedia,
        LabReport,
        QrCode,
        Batch,
        Product,
    ):
        db.execute(delete(model))
    db.commit()
    return _seed_records(db)
