# Backend Schema — Initial Data Model

## 1. Scope
Initial PostgreSQL model for products, batches, QR codes, report metadata, recipes, customers, consent, analytics and simulated reorder/subscription. Validate source systems, retention and privacy before production.

## 2. Relationships
```text
products 1---* batches
products 1---* product_media
products 1---* recipes
batches  1---* qr_codes
batches  1---* lab_reports
customers 1---* consents
customers 1---* demo_orders
customers 1---* demo_subscriptions
qr_codes/products/batches/customers 1---* analytics_events (nullable links)
```

## 3. PostgreSQL DDL
```sql
CREATE EXTENSION IF NOT EXISTS pgcrypto;

CREATE TABLE products (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  sku TEXT UNIQUE,
  slug TEXT NOT NULL UNIQUE,
  name TEXT NOT NULL,
  short_description TEXT,
  description TEXT,
  pack_size_label TEXT,
  category TEXT,
  image_url TEXT,
  status TEXT NOT NULL DEFAULT 'draft'
    CHECK (status IN ('draft','active','archived')),
  is_demo BOOLEAN NOT NULL DEFAULT TRUE,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE batches (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  product_id UUID NOT NULL REFERENCES products(id),
  batch_code TEXT NOT NULL UNIQUE,
  manufactured_on DATE,
  best_before DATE,
  source_reference TEXT,
  public_summary TEXT,
  verification_status TEXT NOT NULL DEFAULT 'information_available'
    CHECK (verification_status IN
      ('information_available','report_available','under_review','unavailable')),
  status TEXT NOT NULL DEFAULT 'active'
    CHECK (status IN ('draft','active','retired')),
  is_demo BOOLEAN NOT NULL DEFAULT TRUE,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE qr_codes (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  batch_id UUID NOT NULL REFERENCES batches(id),
  code TEXT NOT NULL UNIQUE,
  status TEXT NOT NULL DEFAULT 'active'
    CHECK (status IN ('active','paused','retired')),
  destination_path TEXT,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE lab_reports (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  batch_id UUID NOT NULL REFERENCES batches(id),
  title TEXT NOT NULL,
  laboratory_name TEXT,
  report_reference TEXT,
  report_date DATE,
  object_key TEXT NOT NULL,
  content_type TEXT NOT NULL DEFAULT 'application/pdf',
  file_size_bytes BIGINT,
  is_illustrative BOOLEAN NOT NULL DEFAULT TRUE,
  status TEXT NOT NULL DEFAULT 'published'
    CHECK (status IN ('draft','published','withdrawn')),
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE product_media (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  product_id UUID NOT NULL REFERENCES products(id),
  media_url TEXT NOT NULL,
  alt_text TEXT,
  sort_order INTEGER NOT NULL DEFAULT 0,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE recipes (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  product_id UUID REFERENCES products(id),
  slug TEXT NOT NULL UNIQUE,
  title TEXT NOT NULL,
  summary TEXT,
  image_url TEXT,
  prep_minutes INTEGER,
  content JSONB NOT NULL DEFAULT '{}'::jsonb,
  status TEXT NOT NULL DEFAULT 'draft'
    CHECK (status IN ('draft','published','archived')),
  is_demo BOOLEAN NOT NULL DEFAULT TRUE,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE customers (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  external_customer_ref TEXT UNIQUE,
  display_name TEXT,
  phone_e164 TEXT,
  email TEXT,
  identity_source TEXT,
  is_demo BOOLEAN NOT NULL DEFAULT TRUE,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE consents (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  customer_id UUID REFERENCES customers(id),
  channel TEXT NOT NULL CHECK (channel IN ('whatsapp','email','sms')),
  purpose TEXT NOT NULL,
  status TEXT NOT NULL CHECK (status IN ('granted','withdrawn')),
  consent_text_version TEXT NOT NULL,
  source TEXT NOT NULL,
  captured_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  withdrawn_at TIMESTAMPTZ,
  evidence JSONB NOT NULL DEFAULT '{}'::jsonb
);
CREATE INDEX idx_consents_customer_channel
  ON consents(customer_id, channel, purpose, captured_at DESC);

CREATE TABLE analytics_events (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  event_name TEXT NOT NULL,
  session_id TEXT NOT NULL,
  qr_code_id UUID REFERENCES qr_codes(id),
  product_id UUID REFERENCES products(id),
  batch_id UUID REFERENCES batches(id),
  customer_id UUID REFERENCES customers(id),
  occurred_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  source TEXT NOT NULL DEFAULT 'web',
  properties JSONB NOT NULL DEFAULT '{}'::jsonb,
  is_demo BOOLEAN NOT NULL DEFAULT TRUE
);
CREATE INDEX idx_events_time ON analytics_events(occurred_at DESC);
CREATE INDEX idx_events_name_time ON analytics_events(event_name, occurred_at DESC);
CREATE INDEX idx_events_product_time ON analytics_events(product_id, occurred_at DESC);
CREATE INDEX idx_events_batch_time ON analytics_events(batch_id, occurred_at DESC);

CREATE TABLE demo_orders (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  customer_id UUID REFERENCES customers(id),
  product_id UUID NOT NULL REFERENCES products(id),
  batch_id UUID REFERENCES batches(id),
  quantity INTEGER NOT NULL CHECK (quantity > 0),
  unit_price_minor BIGINT NOT NULL CHECK (unit_price_minor >= 0),
  currency CHAR(3) NOT NULL DEFAULT 'INR',
  total_price_minor BIGINT NOT NULL CHECK (total_price_minor >= 0),
  status TEXT NOT NULL DEFAULT 'simulated'
    CHECK (status IN ('simulated','cancelled')),
  source TEXT NOT NULL DEFAULT 'trace2table_demo',
  is_demo BOOLEAN NOT NULL DEFAULT TRUE,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE demo_subscriptions (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  customer_id UUID REFERENCES customers(id),
  product_id UUID NOT NULL REFERENCES products(id),
  quantity INTEGER NOT NULL CHECK (quantity > 0),
  frequency_days INTEGER NOT NULL CHECK (frequency_days IN (15,30,45)),
  unit_price_minor BIGINT NOT NULL CHECK (unit_price_minor >= 0),
  currency CHAR(3) NOT NULL DEFAULT 'INR',
  status TEXT NOT NULL DEFAULT 'simulated'
    CHECK (status IN ('simulated','paused','cancelled')),
  next_delivery_on DATE,
  is_demo BOOLEAN NOT NULL DEFAULT TRUE,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
```

## 4. Business rules
- QR codes are unique, random public identifiers; do not expose sequential IDs.
- Only active QR codes resolve.
- A QR must map to the intended batch or explicitly defined product destination.
- Only published reports are available; withdrawn reports are not presented as current.
- Reports must map to the correct batch.
- Illustrative reports must show a visible demo warning.
- Report access never depends on marketing consent.
- Consent is purpose- and channel-specific; withdrawals must be honoured.
- Do not send WhatsApp messages from demo mode.
- Never interpret a CTA click as a purchase.
- Do not store personal data in analytics `properties`.
- Demo orders/subscriptions are simulated; no payment details are collected.

## 5. Seed data
Use synthetic records:
| Product | Batch | QR | Report |
|---|---|---|---|
| Organic Toor Dal (Demo) | DEMO-BATCH-001 | DEMO-QR-TOOR-001 | Illustrative report |
| Organic Moong Dal (Demo) | DEMO-BATCH-002 | DEMO-QR-MOONG-001 | Illustrative report |
| Organic Brown Rice (Demo) | DEMO-BATCH-003 | DEMO-QR-RICE-001 | Illustrative report |

Never use actual lab results, lab identities, accreditation marks or official-looking signatures without authorised source material.

## 6. Dashboard query examples
```sql
SELECT event_name, COUNT(*) AS event_count
FROM analytics_events
WHERE occurred_at >= NOW() - INTERVAL '30 days'
GROUP BY event_name
ORDER BY event_count DESC;
```

```sql
SELECT
  p.name,
  COUNT(*) FILTER (WHERE e.event_name='qr_landing_viewed') AS qr_sessions,
  COUNT(*) FILTER (WHERE e.event_name='report_opened') AS report_opens,
  COUNT(*) FILTER (WHERE e.event_name='consent_granted') AS opt_ins,
  COUNT(*) FILTER (WHERE e.event_name='demo_reorder_created') AS demo_reorders
FROM products p
LEFT JOIN analytics_events e ON e.product_id=p.id
GROUP BY p.id, p.name
ORDER BY qr_sessions DESC;
```

These are event counts, not unique users. Define a privacy-conscious identity/session methodology before reporting unique customers or conversion rates.

## 7. Production extensions to consider after discovery
- `brands` and tenant isolation for multi-brand SaaS.
- `users`, `roles`, `permissions` and `audit_logs`.
- Commerce orders/items synced from the source commerce platform.
- Integration connection metadata and webhook delivery/retry tables.
- Subscription provider references.
- Full consent event history and retention/deletion workflows.
