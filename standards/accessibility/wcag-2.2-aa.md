# Accessibility Standard — WCAG 2.2 Level AA

> **Pillar:** D (Delivery & Deployment) | **Target Standard:** W3C WCAG 2.2 Level AA  
> **Reference:** [`../../references/accessibility/INDEX.md`](../../references/accessibility/INDEX.md)

---

## 1. Mandatory Standard & Scope

All customer-facing experiences (QR landing `/q/{code}`, report viewer, product discovery, WhatsApp opt-in, chat demo, reorder/subscription) and internal admin views **must conform to WCAG 2.2 Level AA**.

Because Trace2Table begins with scanning a physical product pack on a smartphone, **mobile accessibility at `360px` viewport width** is a P0 release gate.

---

## 2. Core WCAG 2.2 AA Requirements for Trace2Table

### Perceivable
- **Semantic Structure:** Proper landmark elements (`<main>`, `<nav>`, `<header>`, `<footer>`) and sequential heading hierarchy (`h1` -> `h2` -> `h3`, never skipping levels for styling).
- **Contrast Ratios:**
  - Normal text: **>= 4.5:1** against background.
  - Large text (`>= 18pt` / `14pt bold`) and UI components / focus indicators / icons: **>= 3:1**.
  - *Note for Design Engineer:* Verify every suggested token pair in `Initial_Docs/UI_UX_PLAN.md` (especially `Muted #777B72` on `Oat #F4F0E6` or `Paper #FFFEFA`, and `Clay #B96F4B` / `Leaf #6D8A63` text usage) against WCAG 2.2 AA contrast thresholds before locking design tokens!
- **Non-Color State Cues:** Statuses (`report_available`, `under_review`, `unavailable`, validation errors, demo banners) must pair color with text labels and/or icons.
- **Meaningful Media:** Product images require descriptive `alt` text; decorative images use `alt=""`.
- **Reflow (1.4.10):** Zero horizontal scrolling at `320px`–`360px` CSS width and up to 400% zoom.

### Operable
- **Full Keyboard Access:** Every interactive control (report CTA, PDF open/download, recipe expanders, consent checkbox, quantity/frequency selectors, modals/bottom sheets) is reachable and operable via keyboard (`Tab`, `Shift+Tab`, `Enter`, `Space`, `Escape`).
- **Focus Appearance & Not Obscured (WCAG 2.2 2.4.11 / 2.4.13):** Visible focus ring on all focusable elements; sticky headers, bottom sheets, or toasts must never completely obscure the focused element.
- **Target Size Minimum (WCAG 2.2 2.5.8):** Interactive targets must be at least **24x24 CSS px** (recommended **44x44 CSS px** for primary mobile touch controls).
- **Reduced Motion (2.3.3):** Honor `@media (prefers-reduced-motion: reduce)` across all CSS and motion-library animations (disable scale/slide motion or collapse to instant/minimal opacity transitions).
- **No Pointer-Only Gestures (2.5.1 / 2.5.7):** Any swipe/bottom-sheet dismissal must also provide an accessible close button and `Escape` key support.

### Understandable
- **Explicit Labels & Errors:** Every form input (consent checkbox, quantity, frequency, admin filters) has a programmatic `<label>` and clear `aria-describedby` error/helper text.
- **Unchecked Opt-In:** Consent checkboxes must default to unchecked (`checked={false}`) with unambiguous plain-language purpose text.
- **Consistent Navigation & Voice:** Calm, predictable labels; no fake urgency countdowns or deceptive UI patterns.

### Robust
- **Valid ARIA & Native HTML First:** Prefer native `<button>`, `<a>`, `<input type="checkbox">`, `<dialog>` over clickable `<div>` elements.
- **Live Regions:** Dynamic state confirmations (simulated order confirmation, consent recorded, toast notifications) announce cleanly via `aria-live="polite"` (or `assertive` for critical errors).

---

## 3. Measurable Acceptance Criteria (`SOLID-D2`)

1. **Automated Scan:** `0` Critical or Serious violations in automated accessibility checks (e.g., axe-core / Lighthouse Accessibility >= 95) on all core routes.
2. **Keyboard Walkthrough:** 100% of core journey (`/q/{code}` -> report -> opt-in -> reorder -> dashboard) completable via keyboard alone with visible focus at every step.
3. **Viewport & Zoom Check:** Zero clipped text, overlapping controls, or horizontal overflow at `360x800` mobile viewport.
4. **Contrast Verification:** All foreground/background pairs documented in the design token table with verified >= 4.5:1 (text) and >= 3:1 (UI/large) ratios.
5. **Reduced Motion Check:** Core flows remain coherent and state transitions readable when `prefers-reduced-motion: reduce` is enabled.
