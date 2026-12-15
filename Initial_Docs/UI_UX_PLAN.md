# UI/UX Plan

## 1. Design intent
A premium, editorial, mobile-first experience that feels like a considered digital extension of food packaging: calm, tactile, clear and trustworthy. Avoid generic AI SaaS styling.

**Avoid:** purple-blue gradients, floating blobs, excessive glassmorphism, oversized rounded cards everywhere, random charts, decorative motion and fake urgency.

## 2. Visual direction
Mood: modern organic retail, warm editorial layouts, restrained typography, generous whitespace, real product photography where licensed.

Suggested prototype tokens (not official brand guidelines):
| Token | Hex | Use |
|---|---|---|
| Ink | `#20251F` | Main text |
| Forest | `#244B38` | Primary action |
| Leaf | `#6D8A63` | Secondary accent |
| Oat | `#F4F0E6` | Background |
| Paper | `#FFFEFA` | Surfaces |
| Clay | `#B96F4B` | Small accent |
| Muted | `#777B72` | Secondary text |
| Border | `#E5E1D7` | Dividers |

Typography: DM Serif Display or Fraunces for occasional display headings; Inter or Manrope for body/UI. Use two families maximum.

## 3. Screen plan

### A. QR landing — `/q/[code]`
1. Brand/demo label.
2. Product image and name.
3. Batch ID and concise information status.
4. Primary CTA: “View batch report”.
5. Short report explanation.
6. Product details only when supplied.
7. Recipe/usage card.
8. Optional WhatsApp engagement section.
9. Reorder CTA.

The report action must be the clearest action. Do not bury it under marketing content.

### B. Report viewer
- Report title and batch reference.
- Supplied report metadata only.
- PDF preview/open and download.
- Return to product.
- Persistent “Illustrative demo report” label for synthetic files.
- No fake certification seals, lab identities or pass/fail marks.

### C. Product discovery
- Small editorial product cards.
- Clear product name, pack size and description.
- Relevant recipe/use ideas.
- No fake testimonials or star ratings.

### D. WhatsApp opt-in
Use an inline section or bottom sheet:
- Explain value and message category.
- Explicit unchecked consent control.
- Continue without opting in.
- Privacy information link in production.
- Report access independent of consent.

### E. Chat demo
- Familiar, clean chat layout, labelled “Interactive demo”.
- Short messages and task-oriented quick replies.
- Options: “Reorder this product”, “Explore recipes”, “Product details”.
- Clear fallback/human handoff.
- No invented health or lab claims.

### F. Reorder/subscription
- Product and pack size.
- Quantity selector.
- One-time purchase or subscription.
- Frequency selection in plain language.
- Price summary using synthetic demo prices.
- “Demo checkout” label.
- Confirmation states no payment was taken.

### G. Admin dashboard
Hierarchy:
1. Page title and date range.
2. 3–5 meaningful KPI cards.
3. QR-to-engagement funnel.
4. Product/batch performance table.
5. Recent event activity.
6. Demo-data notice.

Prefer QR sessions, report opens, product views, opt-ins and reorder clicks. Do not claim revenue or purchases without commerce confirmation.

## 4. Motion system
Motion should clarify state and hierarchy, not decorate every element.

| Interaction | Motion |
|---|---|
| Page entry | 180–260ms opacity + 8px rise |
| Product image | 200ms fade, subtle scale from 0.98 |
| Report transition | 160–220ms crossfade |
| Bottom sheet | 220–280ms restrained spring |
| Button press | 100–140ms scale to 0.98 |
| KPI count-up | Once on first view only |
| Funnel bars | 350–500ms width reveal |
| Toast | 180ms fade/slide |

Use opacity and small transforms. Avoid scroll-jacking, perpetual movement, auto-playing carousels and large layout shifts. Respect `prefers-reduced-motion`.

## 5. Responsive behaviour
- <640px: single-column customer journey; full-width CTAs.
- 640–1023px: wider content, two columns only where helpful.
- >=1024px: dashboard sidebar and multi-column analytics; keep customer page narrow and editorial.

## 6. Accessibility
Target WCAG 2.2 AA for core flows:
- Semantic headings and controls.
- Visible keyboard focus.
- Adequate contrast.
- Labels for inputs.
- State not communicated by colour alone.
- Alt text for meaningful images.
- Comfortable touch targets.
- Reduced-motion support.
- Readable mobile body text.

## 7. Content voice
Direct, calm and helpful. Avoid unverified claims such as “100% pure”, “zero chemicals”, “completely safe” or “best in India”. Explain what the report does and does not show. Prefer “View batch report” over vague promotional copy.

## 8. Visual QA
- Product and batch identity visible immediately?
- Report CTA dominant?
- Looks intentional at 360px?
- Image crops consistent?
- Spacing/type consistent?
- Any pointless animation to remove?
- Every control works?
- Demo labels visible?
- Dashboard metrics meaningful?
- Reduced-motion mode coherent?
