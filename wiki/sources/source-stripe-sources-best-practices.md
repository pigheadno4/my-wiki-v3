---
title: "Stripe — Best practices for using Sources (deprecated)"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/sources/best-practices"
raw_files:
  - "stripe-sources-best-practices-2026-11-07.md"
tags: [stripe, sources]
---

## Overview

The November 7, 2026 guide documented how legacy Sources integrations managed orders from Source creation through Charge confirmation or failure. Stripe had deprecated the Sources API and planned to remove support. Existing integrations had to migrate to Payment Intents and Payment Methods, and new integrations could not use Sources.

## Key takeaways and detail locators

- The guide identified the Payment Intents and Payment Methods migration guide and the Payment Methods API reference as its successors. It directed new integrations to payment method integration options (L9–18).
- Typical card payments excluding 3D Secure provided synchronous confirmation without requiring webhooks. Other methods could require customer action before a Source became `chargeable`, even after the customer left checkout. Those flows required webhook handling (L22–38).
- Stripe recommended indexing orders by Source ID. On `source.chargeable`, the integration was to retrieve the order, verify that it still awaited payment and create a Charge. For a reusable Source intended for reuse, the integration had to attach it to a Customer before charging. Stripe recommended saving the Charge ID on the order (L52–62).
- The confirmation page could poll the internal order or use Stripe.js to retrieve the Source. If the Source became `chargeable` before webhook delivery, the client could ask the server to charge it. Stripe recommended using the order ID as the idempotency key to prevent races. The webhook remained necessary because polling stopped when the customer left (L60, L64–99).
- A `chargeable` Source or a pending Charge still meant payment confirmation was outstanding. Stripe recommended timing out prolonged polling, showing an awaiting-confirmation message and confirming the order by email only after `charge.succeeded` in the webhook flow. Asynchronous confirmation could take days (L38–46, L70, L102–121).
- The guide advised canceling the associated order on `source.canceled`, `source.failed` or `charge.failed`, notifying the customer and optionally inviting another payment attempt. A pending Source could expire after checkout abandonment. Source failure could reflect customer refusal or a payment scheme failure (L34–36, L123–129).

## Related

- [[stripe]]
- [[stripe-sources]]

## Raw Sources

- [[raw/stripe-sources-best-practices-2026-11-07|sources/best-practices · 2026-11-07]]
