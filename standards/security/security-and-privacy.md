# Security & Privacy Standard

> **Pillar:** D (Delivery & Deployment) & I (Integration) | **Baseline:** OWASP ASVS & OWASP Top 10  
> **Reference:** [`../../references/security/INDEX.md`](../../references/security/INDEX.md)

---

## 1. Threat Model Priorities for Trace2Table

Trace2Table exposes public unauthenticated QR endpoints (`/q/{code}`), serves batch/report documents, captures explicit marketing consents, records analytics events, and exposes administrative dashboards/APIs. Primary risks:
1. Secret leakage (storage keys, WhatsApp/Shopify tokens, DB credentials).
2. Broken access control on admin routes or predictable ID enumeration.
3. PII leakage into analytics events, client bundles, or application logs.
4. Malicious file uploads or unvalidated URLs/redirects on report/media handling.
5. Consent bypass or unverified AI-generated product/lab claims.

---

## 2. Mandatory Security Controls

### Secrets & Configuration
- Store all secrets in environment variables or a secret manager; **never** commit `.env`, keys, or certificates.
- Never prefix private credentials with public client exposure prefixes (e.g., `NEXT_PUBLIC_`).
- Run automated secret scanning (`scripts/check-secrets.ps1` locally + CI secret scanner) prior to commit/PR.

### Identifiers, Access Control & Rate Limiting
- Use non-sequential public identifiers (`UUID` or high-entropy random QR codes); never expose sequential integer database IDs for public resources.
- Admin read/write routes that mutate products, batches, reports, or expose sensitive metrics must enforce authentication and role checks before production/hosted exposure (`TRD.md` §4 & §9).
- Public endpoints (`GET /qr/{code}`, `POST /events`, `POST /consents`, `POST /demo/*`) must enforce request rate limiting and payload size limits.

### Input Validation & File Handling
- Strictly validate all request payloads against typed schemas (allowlisted fields, bounded string lengths, positive quantity checks).
- Enforce server-side allowlists for uploaded reports/media: permitted MIME types (`application/pdf`, safe raster images), magic-byte verification, max file size limits, and sanitized filenames/object keys.
- Serve private or uploaded reports via controlled endpoints or short-lived signed URLs rather than public writable buckets.

### Privacy, Consent & PII Hygiene
- **Zero PII in Analytics:** `analytics_events.properties` and logs must never contain phone numbers, emails, full names, auth tokens, or raw report contents.
- **Consent Independence:** Report viewing/downloading must **never** require consent or PII submission.
- **Consent Integrity:** Every consent record must store `channel`, `purpose`, `status` (`granted`/`withdrawn`), `consent_text_version`, `source`, and timestamp, and honor withdrawals immediately.
- **Simulated Payments:** Prototype checkout must never render payment card inputs or transmit payment credentials.

### Supply Chain & Static Security
- Enable automated SAST (Static Application Security Testing) and SCA (Software Composition Analysis / dependency vulnerability scanning) in CI once stack is selected.
- Pin dependency lockfiles and reject builds with unmitigated Critical/High vulnerabilities.

### AI Safety Boundaries (If Any Chat/AI Feature Is Added)
- Core flows must function without AI.
- Ground all AI responses strictly in retrieved, approved database/content records.
- Prohibit generating lab results, accreditation status, certifications, or health claims.
- Require explicit user confirmation before any external side effect.

---

## 3. Measurable Acceptance Criteria (`SOLID-D1`)

1. **Zero Secrets:** `0` committed secrets or credential patterns in repository history/working tree.
2. **SAST & SCA Clean:** `0` Critical/High findings in CI SAST and dependency vulnerability scans.
3. **PII Audit:** Automated tests verify `analytics_events` ingestion rejects or strips prohibited PII keys (`phone`, `email`, `token`) and report routes succeed without consent.
4. **Input & Upload Bounds:** Negative/boundary tests confirm invalid QR codes, oversized payloads, and disallowed MIME types return `4xx` safely without stack traces.
