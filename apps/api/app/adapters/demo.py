"""Demo adapters implementing CommerceAdapter, MessagingAdapter, and ReportStorageAdapter."""

import logging
from datetime import date, datetime
from pathlib import Path

from app.adapters.ports import (
    MessagingConsentAck,
    SimulatedOrderResult,
    SimulatedSubscriptionResult,
)

logger = logging.getLogger(__name__)


class DemoCommerceAdapter:
    """Prototype commerce adapter that simulates orders without taking payment."""

    def create_reorder(
        self,
        *,
        order_id: str,
        product_name: str,
        quantity: int,
        created_at: datetime,
    ) -> SimulatedOrderResult:
        logger.info(
            "Simulated reorder recorded via DemoCommerceAdapter",
            extra={
                "context": {
                    "order_id": order_id,
                    "product_name": product_name,
                    "quantity": quantity,
                    "is_demo": True,
                }
            },
        )
        return SimulatedOrderResult(
            order_id=order_id,
            status="simulated",
            is_demo=True,
            created_at=created_at,
            notice=(
                "Demo checkout confirmation only. No payment was collected and no live "
                "commerce order was created."
            ),
        )

    def create_subscription(
        self,
        *,
        subscription_id: str,
        product_name: str,
        quantity: int,
        frequency_days: int,
        next_delivery_on: date,
        created_at: datetime,
    ) -> SimulatedSubscriptionResult:
        logger.info(
            "Simulated subscription recorded via DemoCommerceAdapter",
            extra={
                "context": {
                    "subscription_id": subscription_id,
                    "product_name": product_name,
                    "quantity": quantity,
                    "frequency_days": frequency_days,
                    "is_demo": True,
                }
            },
        )
        return SimulatedSubscriptionResult(
            subscription_id=subscription_id,
            status="simulated",
            next_delivery_on=next_delivery_on,
            is_demo=True,
            created_at=created_at,
            notice=(
                f"Demo subscription simulated (every {frequency_days} days). No payment "
                "details were collected and no billing schedule was activated."
            ),
        )


class DemoMessagingAdapter:
    """Prototype messaging adapter; records consent state without sending WhatsApp messages."""

    def record_opt_in(self, *, channel: str, status: str) -> MessagingConsentAck:
        logger.info(
            "Demo messaging consent state recorded (no live message sent)",
            extra={"context": {"channel": channel, "status": status, "is_demo": True}},
        )
        if status == "withdrawn":
            return MessagingConsentAck(
                status="withdrawn",
                is_demo=True,
                notice="Opt-out recorded in demo mode. Batch and report access remain unaffected.",
            )
        return MessagingConsentAck(
            status="granted",
            is_demo=True,
            notice=(
                "Demo opt-in recorded. No live WhatsApp message is sent in prototype mode; "
                "report access never depends on consent."
            ),
        )


class LocalReportStorageAdapter:
    """Local filesystem storage adapter with strict path-traversal guard."""

    def __init__(self, base_dir: Path) -> None:
        self.base_dir = base_dir.resolve()

    def resolve_report_path(self, object_key: str) -> Path:
        """Resolve an object_key inside base_dir safely."""
        clean_name = Path(object_key).name
        if not clean_name or clean_name != object_key.replace("\\", "/").split("/")[-1]:
            raise ValueError("Invalid report object key.")
        target = (self.base_dir / clean_name).resolve()
        if target.parent != self.base_dir:
            raise ValueError("Report path escapes storage directory.")
        if not target.exists() or not target.is_file():
            raise FileNotFoundError(f"Illustrative report file '{clean_name}' not found.")
        return target
