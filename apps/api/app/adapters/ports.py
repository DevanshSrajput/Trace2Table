"""Hexagonal adapter ports (interfaces) for commerce, messaging, and report storage."""

from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path
from typing import Protocol


@dataclass(frozen=True)
class SimulatedOrderResult:
    """Normalized output from CommerceAdapter.create_reorder."""

    order_id: str
    status: str
    is_demo: bool
    created_at: datetime
    notice: str


@dataclass(frozen=True)
class SimulatedSubscriptionResult:
    """Normalized output from CommerceAdapter.create_subscription."""

    subscription_id: str
    status: str
    next_delivery_on: date
    is_demo: bool
    created_at: datetime
    notice: str


@dataclass(frozen=True)
class MessagingConsentAck:
    """Normalized output from MessagingAdapter.record_opt_in."""

    status: str
    is_demo: bool
    notice: str


class CommerceAdapter(Protocol):
    """Port abstracting D2C commerce / OMS reorder and subscription workflows."""

    def create_reorder(
        self,
        *,
        order_id: str,
        product_name: str,
        quantity: int,
        created_at: datetime,
    ) -> SimulatedOrderResult:
        """Create or simulate a product reorder."""
        ...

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
        """Create or simulate a recurring subscription."""
        ...


class MessagingAdapter(Protocol):
    """Port abstracting WhatsApp/SMS opt-in registration and messaging."""

    def record_opt_in(self, *, channel: str, status: str) -> MessagingConsentAck:
        """Acknowledge consent state without sending live messages in demo mode."""
        ...


class ReportStorageAdapter(Protocol):
    """Port abstracting batch PDF report retrieval."""

    def resolve_report_path(self, object_key: str) -> Path:
        """Return safe local path or fetch report artifact for streaming."""
        ...
