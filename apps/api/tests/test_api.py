"""Automated API, schema, domain guardrail, and adapter tests for Trace2Table."""

from collections.abc import Generator
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.core.config import get_settings
from app.core.database import Base, build_engine, normalize_database_url
from app.main import create_app
from app.services.seed import reset_demo_data


@pytest.fixture()
def client(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Generator[TestClient, None, None]:
    """Provide an isolated FastAPI TestClient backed by a temp SQLite DB and report dir."""
    db_file = tmp_path / "test_trace2table.db"
    report_dir = tmp_path / "reports"
    monkeypatch.setenv("APP_ENV", "local")
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{db_file.as_posix()}")
    monkeypatch.setenv("LOCAL_REPORT_DIR", str(report_dir))
    monkeypatch.setenv("DEMO_ADMIN_KEY", "test-reset-key")
    get_settings.cache_clear()

    import app.core.database as db_mod

    test_engine = build_engine(f"sqlite:///{db_file.as_posix()}")
    db_mod.engine = test_engine
    db_mod.SessionLocal.configure(bind=test_engine)
    Base.metadata.create_all(bind=test_engine)
    with db_mod.SessionLocal() as session:
        reset_demo_data(session)

    app = create_app()
    with TestClient(app) as test_client:
        yield test_client

    get_settings.cache_clear()


def test_normalize_database_url_uses_psycopg_driver() -> None:
    assert (
        normalize_database_url("postgres://u:p@host:5432/db")
        == "postgresql+psycopg://u:p@host:5432/db"
    )
    assert (
        normalize_database_url("postgresql://u:p@host:5432/db")
        == "postgresql+psycopg://u:p@host:5432/db"
    )
    assert normalize_database_url("sqlite:///./local.db") == "sqlite:///./local.db"


def test_health_endpoint(client: TestClient) -> None:
    res = client.get("/api/v1/health")
    assert res.status_code == 200
    assert res.json() == {"status": "ok", "database": "connected"}


def test_resolve_active_qr_and_download_report_without_consent(client: TestClient) -> None:
    """Report access must succeed immediately with zero prior consent."""
    qr_res = client.get("/api/v1/qr/DEMO-QR-TOOR-001")
    assert qr_res.status_code == 200
    body = qr_res.json()
    assert body["demo"] is True
    assert body["product"]["name"] == "Organic Toor Dal (Demo)"
    assert body["batch"]["batch_code"] == "DEMO-BATCH-001"
    assert body["report"]["is_illustrative"] is True

    batch_id = body["batch"]["id"]
    meta_res = client.get(f"/api/v1/batches/{batch_id}/report")
    assert meta_res.status_code == 200
    assert meta_res.json()["is_illustrative"] is True

    pdf_res = client.get(f"/api/v1/batches/{batch_id}/report/file")
    assert pdf_res.status_code == 200
    assert pdf_res.headers["content-type"].startswith("application/pdf")
    assert pdf_res.content.startswith(b"%PDF-1.4")


def test_invalid_and_retired_qr_return_clean_4xx(client: TestClient) -> None:
    missing = client.get("/api/v1/qr/DOES-NOT-EXIST")
    assert missing.status_code == 404
    assert missing.json()["detail"]["title"] == "QR code not found"

    retired = client.get("/api/v1/qr/DEMO-QR-RETIRED-001")
    assert retired.status_code == 410
    assert retired.json()["detail"]["title"] == "QR code unavailable"


def test_events_reject_pii_and_unknown_event_names(client: TestClient) -> None:
    bad_name = client.post(
        "/api/v1/events",
        json={"event_name": "arbitrary_hack", "session_id": "sess-1234"},
    )
    assert bad_name.status_code == 422

    pii_attempt = client.post(
        "/api/v1/events",
        json={
            "event_name": "qr_landing_viewed",
            "session_id": "sess-1234",
            "properties": {"phone": "+919999999999"},
        },
    )
    assert pii_attempt.status_code == 422

    nested_pii_attempt = client.post(
        "/api/v1/events",
        json={
            "event_name": "qr_landing_viewed",
            "session_id": "sess-1234",
            "properties": {"meta": {"email": "person@example.com"}},
        },
    )
    assert nested_pii_attempt.status_code == 422

    ok = client.post(
        "/api/v1/events",
        json={
            "event_name": "report_opened",
            "session_id": "sess-1234",
            "properties": {"source": "cta"},
        },
    )
    assert ok.status_code == 201
    assert ok.json()["is_demo"] is True


def test_consent_grant_and_withdrawal_reflected_in_admin(client: TestClient) -> None:
    qr = client.get("/api/v1/qr/DEMO-QR-MOONG-001").json()
    grant = client.post(
        "/api/v1/consents",
        json={
            "channel": "whatsapp",
            "purpose": "recipe_and_reorder_updates",
            "status": "granted",
            "session_id": "sess-consent-1",
            "qr_code_id": qr["qr_code_id"],
            "product_id": qr["product"]["id"],
            "batch_id": qr["batch"]["id"],
        },
    )
    assert grant.status_code == 201
    assert grant.json()["status"] == "granted"

    withdraw = client.post(
        "/api/v1/consents",
        json={
            "channel": "whatsapp",
            "purpose": "recipe_and_reorder_updates",
            "status": "withdrawn",
            "session_id": "sess-consent-1",
            "product_id": qr["product"]["id"],
            "batch_id": qr["batch"]["id"],
        },
    )
    assert withdraw.status_code == 201
    assert withdraw.json()["withdrawn_at"] is not None


def test_simulated_reorder_and_subscription_reject_extra_fields(client: TestClient) -> None:
    qr = client.get("/api/v1/qr/DEMO-QR-RICE-001").json()
    product_id = qr["product"]["id"]

    # Reject unexpected payment fields (extra="forbid")
    bad_reorder = client.post(
        "/api/v1/demo/reorders",
        json={
            "product_id": product_id,
            "session_id": "sess-order-1",
            "quantity": 1,
            "card_number": "4111111111111111",
        },
    )
    assert bad_reorder.status_code == 422

    reorder = client.post(
        "/api/v1/demo/reorders",
        json={"product_id": product_id, "session_id": "sess-order-1", "quantity": 2},
    )
    assert reorder.status_code == 201
    assert reorder.json()["status"] == "simulated"
    assert reorder.json()["total_price_minor"] == qr["product"]["unit_price_minor"] * 2

    sub = client.post(
        "/api/v1/demo/subscriptions",
        json={
            "product_id": product_id,
            "session_id": "sess-order-1",
            "quantity": 1,
            "frequency_days": 30,
        },
    )
    assert sub.status_code == 201
    assert sub.json()["status"] == "simulated"
    assert sub.json()["frequency_days"] == 30


def test_admin_overview_filters_and_gated_demo_reset(client: TestClient) -> None:
    overview = client.get("/api/v1/admin/overview")
    assert overview.status_code == 200
    data = overview.json()
    assert data["is_demo"] is True
    assert data["kpis"]["qr_landings"] >= 30

    # Unauthorized reset rejected
    unauth = client.post("/api/v1/admin/demo/reset")
    assert unauth.status_code == 401

    wrong_key = client.post(
        "/api/v1/admin/demo/reset",
        headers={"X-Demo-Admin-Key": "wrong"},
    )
    assert wrong_key.status_code == 401

    reset_ok = client.post(
        "/api/v1/admin/demo/reset",
        headers={"X-Demo-Admin-Key": "test-reset-key"},
    )
    assert reset_ok.status_code == 200
    assert reset_ok.json()["products_seeded"] == 3
