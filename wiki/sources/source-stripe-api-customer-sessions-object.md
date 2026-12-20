---
title: "Stripe — Customer Session object"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/customer_sessions/object"
raw_files:
  - "stripe-api-customer-sessions-object-2026-11-07.md"
tags: [stripe, customer-sessions, checkout, pricing-table, payment-element, api]
---

## Overview

The 2026-11-07 [[stripe|Stripe]] REST reference defines `customer_session`. The `components` object identifies enabled components and their features. The object describes an expandable `customer`, a nullable `customer_account`, and `expires_at` for the session's expiration. The test-mode example enables Pricing Table and disables Buy Button (raw lines 9–25, 27–53).

- [[source-stripe-api-customer-sessions-create#October 2025 preview Customer Session Tax ID Element]] — 2025-10-29.preview reference. Dated Customer Session tax_id_element component request and readback.

- [[source-stripe-api-customer-sessions-create#October 2025 Clover mobile Customer Session components]] — 2025-10-29.clover reference. Dated mobile Payment Sheet and Payment Method Settings Sheet component and credential migration.

- [[source-stripe-api-customer-sessions-create#August 2026 Dahlia Customer Session portal and entitlements components]] — 2026-08-26.dahlia reference. Dated Customer Session component inputs, readback and Payment Element boundary.

## Client secret handling

Use the Customer Session `client_secret` on the client for secure access to the relevant customer. The reference says to expose it only to that customer, avoid storing or logging it, and use TLS for any page that includes it. This object reference gives an expiration timestamp field without defining one universal lifetime (raw lines 32–35, 49–50).

## Related

- [[stripe-pricing-table#Pass Existing Customer]] — Pricing Table session integration and its dated timing
- [[stripe-saved-payment-methods#Payment Intents Path]] — Payment Element saved-method integration
- [[source-stripe-api-customer-sessions-create]] — Create request, required enablement condition, and single-use credential
- [[source-stripe-api-account-sessions-object]] — separate Connect Account Session object
- [[source-stripe-payment-intents]] — separate PaymentIntent credential context

## Raw Sources

- [[raw/stripe-api-customer-sessions-object-2026-11-07|2026-11-07 Customer Session object API reference]]
