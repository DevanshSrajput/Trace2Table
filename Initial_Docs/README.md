# Trace2Table — Initial Documentation

**Owner:** SynthRun | **Version:** 0.1 | **Status:** Prototype planning

Trace2Table is a mobile-first post-purchase QR experience that preserves access to batch information and lab reports, then offers useful, optional paths into product discovery, WhatsApp engagement and D2C reorder/subscription journeys.

## Files
- `PRD.md` — product requirements and scope
- `TRD.md` — technical architecture and engineering requirements
- `IMPLEMENTATION_PLAN.md` — sprint plan, milestones and demo script
- `UI_UX_PLAN.md` — visual system, screens, motion and accessibility
- `BACKEND_SCHEMA.md` — PostgreSQL schema and event model

## Prototype guardrails
- This is a CEO-facing sales prototype, not a production commerce platform.
- Use synthetic products, batch IDs, reports, customer activity and metrics.
- Mark all sample data and simulated actions clearly.
- Keep the lab report immediately accessible without marketing consent.
- Do not use the prospect's logo, proprietary imagery, live reports or production endpoints without permission.
- Do not claim integrations are live unless implemented and tested.
- Simulate checkout/subscription; do not collect payment details.

## Suggested stack
Next.js App Router + TypeScript, Tailwind CSS, Framer Motion, FastAPI, PostgreSQL, SQLAlchemy 2, Alembic, Pydantic, Docker Compose. Use demo adapters for WhatsApp and commerce until credentials and approval are provided.

## Discovery questions
1. Does each printed QR identify a batch, SKU, pack or generic product page?
2. Can the existing QR destination be redirected without changing packaging?
3. Where do batch details and reports live today?
4. Which D2C platform and OMS are used, and which APIs/webhooks are available?
5. Is WhatsApp Business Platform already configured?
6. What is the primary business outcome: opt-in, reorder, subscription or attribution?
7. Which products and approved source records can be used in a pilot?
8. What consent, privacy, retention and security requirements apply?
