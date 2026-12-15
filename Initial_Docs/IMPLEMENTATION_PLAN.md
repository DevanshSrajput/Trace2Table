# Implementation Plan

## 1. Delivery objective
Build a polished, repeatable CEO-facing prototype that demonstrates one end-to-end post-purchase journey in about three minutes. Prioritise clarity and reliability over feature count.

## 2. Scope lock
### P0 — must build
- QR route with synthetic product and batch.
- Mobile-first product/batch page.
- Illustrative PDF report viewer.
- Product detail or recipe card.
- Explicit optional WhatsApp opt-in.
- Reorder and subscription demo flow.
- Event capture and dashboard.
- Responsive layout, polished motion, loading/error states.

### P1 — only if time allows
- Simulated interactive WhatsApp chat.
- Basic admin product/batch editor.
- Product/batch dashboard filters.
- Exportable demo summary.

### Out of scope
Real payments, real subscription billing, full OMS/ERP, identity resolution, bulk WhatsApp campaigns, multi-tenant billing and complex AI agents.

## 3. Five-day sprint
### Day 0 — setup/content
- Create repo, conventions and Docker setup.
- Set up Next.js, FastAPI and PostgreSQL.
- Define synthetic products, batches, reports and recipes.
- Create a clearly marked illustrative report.
**Exit:** local app runs and seeded data is ready.

### Day 1 — design and QR journey
- Define typography, palette, spacing and breakpoints.
- Build shared UI components.
- Implement `/q/[code]`, product/batch summary, report CTA and invalid-code state.
**Exit:** phone user can open QR route and report.

### Day 2 — API and analytics
- Create SQLAlchemy models and Alembic migration.
- Seed records.
- Implement QR, product, batch and report endpoints.
- Implement event collection and connect frontend.
**Exit:** QR page is data-backed and events persist.

### Day 3 — engagement and reorder
- Build discovery/recipe content.
- Build opt-in UI and consent persistence in demo mode.
- Build chat preview if time allows.
- Build simulated reorder and subscription flow.
**Exit:** no dead ends in customer journey.

### Day 4 — dashboard and polish
- Build KPI summary, funnel and recent activity.
- Add restrained motion and responsive layouts.
- Add loading/error/empty states.
- Check keyboard and reduced-motion support.
**Exit:** dashboard reflects events and visual system is consistent.

### Day 5 — QA and pitch
- Run unit/API/E2E tests.
- Test QR with a real phone camera.
- Test PDF on mobile.
- Reset to known demo state.
- Deploy preview and rehearse demo.
**Exit:** repeatable, stable demo.

## 4. Suggested repo structure
```text
trace2table/
├── apps/
│   ├── web/
│   │   ├── app/q/[code]/
│   │   ├── app/product/[slug]/
│   │   ├── app/reorder/[productId]/
│   │   ├── app/subscription/
│   │   ├── app/admin/
│   │   ├── components/
│   │   ├── features/
│   │   └── lib/
│   └── api/
│       ├── app/api/v1/
│       ├── app/core/
│       ├── app/models/
│       ├── app/schemas/
│       ├── app/services/
│       ├── app/adapters/
│       ├── migrations/
│       └── tests/
├── docs/
├── infra/
├── scripts/
└── docker-compose.yml
```

## 5. Demo data
Seed 3 synthetic products, 3 synthetic batches, 1 illustrative report per batch, 3 recipe cards and synthetic event history. Never invent real lab results or use a real lab identity. Put “Illustrative demo data” in the report and dashboard.

## 6. Definition of done
- Responsive at intended breakpoints.
- Loading, success and failure states exist.
- No placeholder buttons.
- Uses API or explicitly named demo adapter.
- No console errors on main path.
- Keyboard-accessible and reduced-motion aware.
- Synthetic data is labelled.
- Appropriate automated or manual tests pass.

## 7. Three-minute CEO demo
**0:00–0:25 — Context:** “The QR already creates a trust moment. Trace2Table preserves that and adds a useful next step.”

**0:25–1:05 — Scan and verify:** Open QR route, show product/batch and open illustrative report.

**1:05–1:40 — Continue relationship:** Show product content and optional WhatsApp opt-in/chat demo.

**1:40–2:15 — Reorder:** Select product and frequency; confirm simulated subscription. State clearly no payment/order is created.

**2:15–2:50 — Business view:** Show event-derived dashboard and explain that confirmed orders require commerce webhooks.

**2:50–3:00 — Close:** “This is a prototype. Next we validate QR format, batch data source, D2C platform and WhatsApp setup, then scope a controlled pilot.”

## 8. Demo failure plan
- Keep QR page open in a second tab.
- Keep a local copy of the illustrative PDF.
- Seed known dashboard events.
- Provide a development-only reset action.
- Have a short screen recording as backup.
- Do not make the core demo depend on live AI or WhatsApp delivery.
