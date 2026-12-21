# Trace2Table — Client & CEO Meeting Pitch Script

> **Purpose:** Read-through presenter guide and word-for-word spoken script for pitching the Trace2Table prototype in a client/CEO meeting.  
> **Target Duration:** ~3–4 minutes live walkthrough + discovery Q&A  
> **Guardrails:** Always state clearly that all products, batches, reports, orders, and metrics shown are **synthetic demo data** — never claim live integrations, real lab accreditation, or guaranteed conversion uplift.

---

## 1. Pre-Meeting Setup (5 Minutes Before the Call)

Run these commands in two terminals so both local servers are live before you share your screen:

**Terminal 1 — Backend API (`http://127.0.0.1:8000`)**
```powershell
cd apps/api
uv run uvicorn app.main:app --host 127.0.0.1 --port 8000
```

**Terminal 2 — Frontend Web App (`http://localhost:3000`)**
```powershell
cd apps/web
pnpm start --port 3000
```
*(Or `pnpm dev` during development.)*

**Reset Demo Metrics to Clean Baseline Before Presenting:**
```powershell
Invoke-RestMethod -Method Post -Uri "http://127.0.0.1:8000/api/v1/admin/demo/reset" -Headers @{ "X-Demo-Admin-Key" = "trace2table-local-demo-reset" }
```

### Browser Tabs to Keep Ready
1. **Tab 1 (Start here):** `http://localhost:3000` (Demo Launcher)
2. **Tab 2 (Backup QR):** `http://localhost:3000/q/DEMO-QR-TOOR-001` (Resize browser window or DevTools to mobile `360px` width so it looks like a real phone scan!)
3. **Tab 3 (Admin Dashboard):** `http://localhost:3000/admin`
4. **Backup PDF:** Keep one generated PDF open from `apps/api/storage/reports/demo-batch-001-report.pdf` in case of screen-share hiccups.

---

## 2. The Core Pitch Narrative (30-Second Hook)

> *"Today, when a customer scans the QR code on a pack, the journey usually stops at a static PDF lab report. That moment already carries high customer trust—they literally have your product in their kitchen. Trace2Table keeps that transparency front-and-center, and turns that dead-end scan into a calm, measurable post-purchase relationship: batch verification first, then recipes, optional WhatsApp opt-in, and frictionless reorder."*

---

## 3. Word-for-Word Live Demo Script (~3.5 Minutes)

### Step 1 — Frame the Problem & Open the Demo (`0:00 – 0:30`)
**Screen:** `http://localhost:3000` (Demo Launcher)

**Say:**
> "Let me walk you through **Trace2Table** — a working prototype built to show what happens right after a customer scans the QR code on your packaging.
>
> Everything you'll see here uses **synthetic demo products, batches, and illustrative reports**—nothing is connected to live payments or live WhatsApp yet.
>
> Let's step into the customer's shoes on a mobile phone and scan a pack of **Organic Toor Dal (Demo)**."

**Action:** Click **Open QR landing** on `DEMO-QR-TOOR-001` (opens `/q/DEMO-QR-TOOR-001` — keep viewport at mobile width if possible).

---

### Step 2 — Trust Before Conversion: Batch & Report Access (`0:30 – 1:15`)
**Screen:** `/q/DEMO-QR-TOOR-001`

**Say:**
> "The first rule of Trace2Table is **trust before conversion**.
>
> As soon as the customer scans the pack, they immediately see the product identity, pack size, and exact batch details—here `DEMO-BATCH-001`, packed date, and best-before date.
>
> Notice the primary button right at the top: **View batch report**. We never bury the report below marketing banners, and we **never gate the lab report behind a phone number or marketing opt-in**."

**Action:** Click **View batch report** (do NOT check the WhatsApp box first).

**Say:**
> "With one tap, the customer sees the report metadata and can preview or download the PDF immediately. In this prototype, it's clearly marked as an **illustrative demo report**—we never fabricate test findings or certification seals. In production, this links directly to your authorized batch PDFs."

**Action:** Close the modal (**Return to product** or `X`).

---

### Step 3 — Helpful Content & Discovery (`1:15 – 1:45`)
**Screen:** Scroll down on `/q/DEMO-QR-TOOR-001`

**Say:**
> "Once they trust the pack, we give them a reason to stay on the page:
> - Plain-language batch context and a link to full product details.
> - **Kitchen & usage ideas**—let's expand *Homestyle Jeera Toor Dal Tadka (Demo)*—showing ingredients and prep steps right where they are cooking.
> - And below, subtle discovery of other pantry staples in your range."

**Action:** Expand the recipe card briefly, then scroll to the **Optional Updates** section.

---

### Step 4 — Explicit WhatsApp Opt-In & Interactive Chat Demo (`1:45 – 2:25`)
**Screen:** **Optional Updates** section on `/q/DEMO-QR-TOOR-001`

**Say:**
> "If the customer wants seasonal recipes or refill reminders, they can opt into WhatsApp here.
>
> Notice two deliberate compliance choices:
> 1. The checkbox is **unchecked by default**, with clear purpose-specific wording.
> 2. Consent is optional and withdrawable—if they skip it, their batch and report access still works 100%."

**Action:** Check the box, click **Save demo opt-in**, then click **Preview interactive chat** and tap one quick reply (e.g., *Explore recipes* or *Reorder this product*).

**Say:**
> "We record the consent state and timestamp in demo mode—no live WhatsApp message is sent. We also included a scripted **Interactive demo** chat preview grounded strictly in your catalog records, so a customer can get instant answers or hand off to human support without an AI inventing product claims."

---

### Step 5 — Frictionless Simulated Reorder / Subscription (`2:25 – 3:00`)
**Screen:** Scroll to **Demo Checkout** CTA -> click **Simulate reorder** -> `/reorder/...`

**Say:**
> "When a customer is finishing the pack in their kitchen, the shortest path to repeat revenue is right here. They can pick a **One-time reorder** or toggle to **Recurring refill**—say every 30 days—adjust quantity, and confirm.
>
> Again, this is a **simulated demo checkout**: we collect **zero payment details** and explicitly confirm that no live order was created. Behind the scenes, our commerce integration sits behind an adapter interface so we can swap in Shopify or your OMS once approved."

**Action:** Click **Confirm simulated reorder**, then click **View event in Admin Dashboard**.

---

### Step 6 — Event-Derived Analytics & Close (`3:00 – 3:45`)
**Screen:** `/admin`

**Say:**
> "Now let's switch to the brand / growth team's view.
>
> Every tap we just made—the QR landing, opening the report, viewing a recipe, opting into WhatsApp, and confirming that simulated reorder—was captured in our event stream with **zero personal phone numbers or emails in the analytics payload**.
>
> On this dashboard, your team sees:
> - Top-level KPIs and the **QR-to-Engagement Funnel**,
> - Performance broken down **by product and batch**, filterable by SKU and date range,
> - And the live recent event feed below.
>
> We're also careful with attribution: we count interaction events clearly, and only count actual revenue once confirmed by your commerce webhooks.
>
> *(Optional quick show)* And if a printed QR batch is ever paused or retired, scanning it gives the customer a calm, helpful recovery page instead of a broken 404 or crash."

*(Optional: briefly click `All Demo QRs` -> `Test Retired / Invalid QR State` if time permits.)*

**Closing Line:**
> "That's the end-to-end Trace2Table concept—turning static packaging transparency into measurable customer engagement without hurting trust. Next, we'd love to answer 5–6 quick discovery questions with your team so we can scope a tightly controlled pilot on one hero SKU."

---

## 4. Discovery Questions to Ask After the Pitch

Use these to transition directly from the demo into pilot scoping (from `Initial_Docs/README.md` & `PRD.md`):
1. **QR Structure:** Do your current printed QR codes identify a specific **batch**, a **SKU**, or a generic product URL?
2. **Redirect Control:** Can the existing QR destination URL be updated/redirected without changing packaging artwork?
3. **Source of Truth:** Where do batch numbers and lab report PDFs live today (ERP, Google Drive/S3, lab portal, manual)?
4. **Commerce & OMS:** Which D2C platform and OMS do you run (e.g., Shopify, custom), and what checkout/webhook APIs are available?
5. **WhatsApp Setup:** Do you already have an approved WhatsApp Business Platform account and opt-in language?
6. **Primary Goal & Pilot SKU:** Which single outcome matters most for a 4-week pilot—WhatsApp opt-ins, direct reorders, subscriptions, or batch-level attribution—and which product would you test first?

---

## 5. Likely Client / CEO Questions & Ready Answers

| Question | Recommended Answer |
|---|---|
| **"Is this connected to Shopify / WhatsApp right now?"** | *"No—by design, this prototype uses isolated demo adapters and synthetic data. Once we confirm your D2C platform, WhatsApp Business setup, and legal consent copy, we implement the live adapters behind the same interfaces."* |
| **"Will customers still get the lab report if they don't opt into WhatsApp?"** | *"Yes, always. Report access is the primary action and never depends on marketing consent. That's enforced in both the UI and backend."* |
| **"What happens if a batch doesn't have a report yet or a QR code is retired?"** | *"We never fabricate test findings or show broken pages. Unassigned/retired QRs show a clear recovery state, and batches without a published PDF show their status transparently."* |
| **"Can you add an AI chatbot to answer nutrition or pesticide questions?"** | *"Core QR and report flows remain 100% deterministic without AI. Any chat assistant stays grounded strictly in your approved product records and never invents lab or health claims."* |
| **"How fast can we run a pilot?"** | *"Because the modular backend, schema, adapter boundaries, and mobile-first UI are already validated in this prototype, a controlled single-SKU pilot mostly depends on confirming QR routing, batch PDF access, and your commerce/WhatsApp credentials."* |

---

## 6. 60-Second Executive Version (If Time Gets Cut Short)

> *"Right now, your pack QR ends at a static lab report. Trace2Table keeps that immediate, ungated report access at the top—so customer trust comes first—and uses that high-intent kitchen moment to offer recipes, an explicit unchecked WhatsApp opt-in, and a one-tap reorder or refill flow, all tracked in a batch-level engagement funnel. Today's prototype runs on synthetic data and simulated checkout; with 5 quick discovery answers on your QR URLs, PDF source, and D2C/WhatsApp stack, we can scope a clean single-SKU pilot."*
