# Technical Requirements Document (TRD)

## 1. Engineering approach
Use a modular monolith for the prototype. Keep QR resolution, batch data, report mapping, consent and analytics deterministic. AI is optional and should not be on the critical path. External systems sit behind adapters so demo implementations can later be replaced.

## 2. Architecture

```text
Mobile browser
   |
Next.js (QR journey, report, discovery, reorder, dashboard)
   |
FastAPI
   |-- QR resolver
   |-- Product/batch/report services
   |-- Consent service
   |-- Event collector
   |-- Demo reorder/subscription service
   |-- Integration adapters
   |
PostgreSQL -------- Object storage (reports/images)
   |
Demo messaging adapter / future WhatsApp Cloud API
Demo commerce adapter / future Shopify or OMS
```

## 3. Stack
| Layer | Technology | Reason |
|---|---|---|
| Frontend | Next.js App Router, TypeScript | Routing, SSR and maintainable components |
| Styling | Tailwind CSS | Consistent responsive tokens |
| UI primitives | shadcn/ui selectively | Accessible primitives; customise visual layer |
| Motion | Framer Motion | Controlled transitions |
| Icons | Lucide | Consistent restrained iconography |
| API | FastAPI | Typed Python API |
| Validation | Pydantic v2 | Request/response validation |
| ORM/migrations | SQLAlchemy 2, Alembic | Relational model and migrations |
| Database | PostgreSQL | Product, batch, consent and event data |
| Storage | S3-compatible object storage | PDF/image storage |
| Testing | Pytest, Vitest, Playwright | Unit/API/UI/E2E tests |
| Local environment | Docker Compose | Reproducible development |

Do not add Redis, Celery, LangGraph or a vector database without a real requirement.

## 4. API contract (prefix `/api/v1`)
| Method | Route | Purpose |
|---|---|---|
| GET | `/qr/{code}` | Resolve QR to product/batch |
| GET | `/batches/{id}` | Public batch details |
| GET | `/batches/{id}/report` | Report metadata or signed URL |
| GET | `/products` | List products |
| GET | `/products/{id}` | Product detail |
| POST | `/events` | Record approved event |
| POST | `/consents` | Record consent |
| POST | `/demo/reorders` | Simulated reorder |
| POST | `/demo/subscriptions` | Simulated subscription |
| GET | `/admin/overview` | Dashboard summary |
| GET | `/admin/events` | Filtered event feed |

Admin write routes for product/batch/report management must be authenticated. Do not expose private secrets in frontend code.

## 5. Example QR response
```json
{
  "code": "DEMO-QR-TOOR-001",
  "status": "active",
  "product": {
    "id": "uuid",
    "name": "Organic Toor Dal (Demo)",
    "slug": "organic-toor-dal",
    "image_url": "/demo-assets/toor-dal.webp"
  },
  "batch": {
    "id": "uuid",
    "batch_code": "DEMO-BATCH-001",
    "report_status": "available"
  },
  "demo": true
}
```
All values are synthetic examples.

## 6. Event taxonomy
- `qr_landing_viewed`
- `batch_details_viewed`
- `report_opened`
- `product_details_viewed`
- `recipe_opened`
- `whatsapp_cta_clicked`
- `consent_granted`
- `consent_withdrawn`
- `reorder_cta_clicked`
- `demo_reorder_created`
- `subscription_option_selected`
- `demo_subscription_created`

A CTA click is not a purchase. Do not store phone numbers, emails, tokens or report contents in event properties.

## 7. Integration strategy
Define `CommerceAdapter` and `MessagingAdapter` interfaces. Implement `DemoCommerceAdapter` and `DemoMessagingAdapter` first. Real Shopify/OMS and WhatsApp integrations require prospect approval, credentials, API review, consent review and testing. Clearly distinguish simulated from live actions.

## 8. AI boundaries
The core experience must work without AI. If a chat assistant is added:
- Ground answers in approved product content.
- Never generate lab findings, certification status or health claims.
- Fetch batch facts from backend records.
- Use structured actions and require confirmation before external side effects.
- Provide fallback content and label demo responses.

A scripted chat is safer than a live LLM during a CEO demo.

## 9. Security and privacy
Prototype:
- Synthetic data only.
- Secrets in environment variables; never commit `.env`.
- HTTPS for hosted demo.
- Protect admin routes.
- Validate upload type and size.
- Rate-limit public endpoints.
- Avoid unnecessary personal data in logs.
- Use private storage or expiring URLs where appropriate.
- Display demo-data notice.

Production requires authentication/RBAC, audit logs, encryption, retention/deletion rules, consent withdrawal, backup/restore, vendor review and security testing. Obtain legal review for privacy and messaging consent.

## 10. Performance and QA
- Optimise product images; lazy-load below fold.
- Keep initial QR page bundle light.
- Provide loading, error and unavailable-batch states.
- Test valid/invalid QR, missing report, consent, duplicate events and simulated order.
- E2E path: QR → report → optional consent → simulated reorder → dashboard.
- Test mobile dimensions, keyboard navigation and reduced motion.

## 11. Environment variables
```dotenv
APP_ENV=local
DATABASE_URL=postgresql+psycopg://trace2table:trace2table@db:5432/trace2table
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000/api/v1
REPORT_STORAGE_BUCKET=
REPORT_STORAGE_ENDPOINT=
REPORT_STORAGE_ACCESS_KEY=
REPORT_STORAGE_SECRET_KEY=
WHATSAPP_ACCESS_TOKEN=
WHATSAPP_PHONE_NUMBER_ID=
WHATSAPP_VERIFY_TOKEN=
SHOPIFY_STORE_DOMAIN=
SHOPIFY_ACCESS_TOKEN=
```
Only configure integration credentials after authorisation. Never use `NEXT_PUBLIC_` for private secrets.
