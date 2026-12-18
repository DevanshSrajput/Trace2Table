"""Deterministic scripted chat demo service grounded strictly in approved DB records."""

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Batch, Product, Recipe
from app.schemas import ChatQuickReply, DemoChatRequest, DemoChatResponse

DEFAULT_QUICK_REPLIES = [
    ChatQuickReply(id="reorder_product", label="Reorder this product"),
    ChatQuickReply(id="explore_recipes", label="Explore recipes"),
    ChatQuickReply(id="product_details", label="Product details"),
    ChatQuickReply(id="human_handoff", label="Talk to brand support"),
]


def build_scripted_chat_reply(db: Session, payload: DemoChatRequest) -> DemoChatResponse:
    """Return deterministic, grounded chat replies with zero invented lab or health claims."""
    product = (
        db.scalars(select(Product).where(Product.id == payload.product_id)).first()
        if payload.product_id
        else None
    )
    batch = (
        db.scalars(select(Batch).where(Batch.id == payload.batch_id)).first()
        if payload.batch_id
        else None
    )
    recipe = (
        db.scalars(
            select(Recipe).where(Recipe.product_id == product.id, Recipe.status == "published")
        ).first()
        if product
        else None
    )

    product_name = product.name if product else "this Trace2Table demo product"
    batch_label = batch.batch_code if batch else "the scanned batch"

    if payload.action == "reorder_product":
        price_inr = f"INR {product.unit_price_minor / 100:.0f}" if product else "demo pricing"
        reply = (
            f"You can simulate a one-time reorder or recurring schedule for {product_name} "
            f"({price_inr}) directly on the reorder screen below. No payment details are collected."
        )
    elif payload.action == "explore_recipes":
        if recipe:
            reply = (
                f"Try '{recipe.title}' ({recipe.prep_minutes or 20} mins): "
                f"{recipe.summary or 'Simple pantry preparation.'}"
            )
        else:
            reply = "Recipe suggestions appear on the product card below when supplied."
    elif payload.action == "product_details":
        desc = product.short_description if product and product.short_description else ""
        pack = (
            f"Pack size: {product.pack_size_label}. "
            if product and product.pack_size_label
            else ""
        )
        reply = (
            f"{product_name} — {pack}{desc} Batch {batch_label} metadata and illustrative report "
            "remain directly accessible without opting into messages."
        ).strip()
    elif payload.action == "human_handoff":
        reply = (
            "In a live pilot, questions outside product details and recipes route to your brand's "
            "verified support desk or WhatsApp Business inbox. This interactive preview is offline."
        )
    else:
        reply = (
            f"Hi! Welcome to the Trace2Table interactive chat preview for {product_name} "
            f"(Batch {batch_label}). Choose an option below — no live WhatsApp message is sent."
        )

    return DemoChatResponse(
        reply=reply,
        quick_replies=DEFAULT_QUICK_REPLIES,
        is_demo=True,
        notice="Interactive demo — scripted responses grounded in synthetic catalog records.",
    )
