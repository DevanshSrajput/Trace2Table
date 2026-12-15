# Product Requirements Document (PRD)

## 1. Summary
Trace2Table turns a product's existing QR touchpoint into a useful post-purchase experience. A customer scans a pack, sees product and batch information, opens the associated report, discovers relevant content, optionally opts into WhatsApp updates, and can continue to a reorder or subscription journey.

The prospect call suggests the current QR journey ends at a static pesticide laboratory report. The opportunity is to preserve transparency while offering a measurable next step. This is a hypothesis to validate with the D2C team, not a confirmed performance problem.

## 2. Product vision
**Make product transparency the beginning of a useful customer relationship.**

## 3. Goals
### Prototype goals
- Deliver a premium mobile-first QR landing page.
- Make batch details and report access immediate.
- Demonstrate product discovery and optional WhatsApp opt-in.
- Demonstrate reorder/subscription using simulated checkout.
- Show event-derived engagement analytics.
- Present a reusable platform concept for FMCG brands.

### Non-goals
- Production payments or subscription billing.
- Live Shopify/OMS integration without access and approval.
- Real WhatsApp campaign sending at scale.
- Cross-channel identity resolution.
- Laboratory verification or certification issuance.
- Predictive LTV or conversion uplift claims.
- ERP, inventory or fulfilment management.

## 4. Users
### Product purchaser
Wants to identify the product/batch and access the report quickly. May explore useful product content.

### Returning customer
Wants to find the same product and reorder with minimal friction.

### D2C/growth manager
Wants to understand QR engagement, opt-ins and downstream actions by product/batch.

### Content/operations administrator
Wants to maintain accurate product, batch and report information.

## 5. Core journey
1. Scan QR code on pack.
2. Resolve code to product and batch.
3. Display batch information and report CTA.
4. Customer opens report.
5. Customer optionally explores recipes/product content.
6. Customer may explicitly opt into WhatsApp communication.
7. Customer may open reorder/subscription demo.
8. Events are recorded for analytics.
9. A purchase is only counted when confirmed by commerce integration; prototype actions are labelled simulated.

## 6. Functional requirements
Priority: P0 required for demo; P1 useful; P2 production/future.

### QR and batch
- P0: Stable route such as `/q/{code}` resolves QR to a batch/product.
- P0: Invalid or retired QR has a helpful error state.
- P0: Display product identity, batch ID and available metadata.
- P1: QR lifecycle states and admin management.
- P2: Redirect/campaign rules.

### Report
- P0: Open/download the PDF mapped to the batch.
- P0: Show report metadata only when supplied.
- P0: Never fabricate lab findings, accreditation, certification or pass/fail.
- P1: Track report-open event and report version.
- P2: Admin approval/audit workflow.

### Engagement
- P0: Optional WhatsApp CTA with clear purpose.
- P0: Explicit unchecked consent control; report access never depends on consent.
- P0: Record demo consent state and timestamp.
- P1: Simulated interactive chat.
- P2: Official WhatsApp Business Platform messaging after configuration and approval.

### Product discovery and reorder
- P0: Show a small set of related products/content.
- P0: Reorder CTA for scanned product.
- P0: Demo quantity/frequency selection and simulated confirmation.
- P0: No payment details; clearly state no actual order/subscription was created.
- P1: Commerce deep link.
- P2: Real subscription and order integration.

### Analytics
- P0: Track landing, report open, product view, WhatsApp CTA, consent, reorder CTA and demo subscription.
- P0: Dashboard values derived from events or explicitly labelled seeded data.
- P1: Product/batch filters.
- P2: Confirmed commerce attribution via webhooks.

### Admin
- P0: Read-only demo dashboard.
- P1: Product/batch editing and report upload.
- P2: Role-based approval and audit trail.

## 7. UX principles
- Trust before conversion.
- Report access is the primary action.
- Mobile-first; QR scan begins on a phone.
- Premium, editorial, calm and food-oriented.
- Restrained motion with a purpose.
- No generic AI gradients, random glass cards, fake urgency or dark patterns.

## 8. Prototype acceptance criteria
A user can independently:
1. Open a demo QR route.
2. Identify product and batch.
3. Open the illustrative report.
4. Find product content.
5. Understand and choose optional WhatsApp opt-in.
6. Complete simulated reorder/subscription.
7. See relevant events reflected in the dashboard.

Quality checks:
- Usable at 360px viewport width.
- No dead-end buttons.
- All synthetic content visibly labelled.
- Keyboard focus and contrast are usable.
- Reduced-motion preference is respected.
- No unsupported brand, health or lab claims.

## 9. Risks
| Risk | Mitigation |
|---|---|
| Existing QR cannot be redirected | Validate current URL and packaging constraints |
| Batch/report data inaccessible | Use synthetic demo records; validate source-of-truth in discovery |
| Incorrect report mapping | Enforce batch/report relationship and review |
| Consent unclear | Explicit purpose-specific opt-in; report independent of consent |
| Commerce integration unavailable | Simulated checkout, clearly labelled |
| AI invents claims | Approved content retrieval; no generated lab facts |
| Demo mistaken for production | Persistent demo labels and scope statement |

## 10. Discovery questions
- QR format and destination? Batch-level or SKU-level?
- Source of truth for batches and lab reports?
- Current D2C platform and OMS?
- WhatsApp Business Platform status?
- Monthly scan volume and current funnel measurement?
- Priority outcome and pilot product?
- Approved consent language and retention policy?
