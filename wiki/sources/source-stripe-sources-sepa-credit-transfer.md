---
title: "Stripe — SEPA Credit Transfer payments with Sources (deprecated)"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/sources/sepa-credit-transfer"
raw_files:
  - "stripe-sources-sepa-credit-transfer-2026-11-07.md"
tags: [stripe, sources]
---

## Overview

The November 7, 2026 guide documented how Stripe users in Europe accepted customer-initiated EUR transfers through reusable Sources. Stripe required existing SEPA Credit Transfer integrations using Sources to migrate to the Payment Methods API and planned to remove local payment method support without specifying a removal date. The guide pointed readers to the Payment Intents and Payment Methods migration guide and the dedicated Sources-based credit transfer migration guide (L5–24, L32–34).

## Key takeaways and detail locators

- The integration created a `sepa_credit_transfer` Source server-side with `currency=eur` and the customer’s email. The Source started `pending` with zero funds. The merchant supplied the IBAN, BIC and requested amount for the customer to transfer through their bank. The guide estimated up to two days, typically one (L26–45, L94–98).
- Funding was asynchronous. The guide called for webhooks to detect `source.chargeable` and `source.transaction.created`. Each transfer created a transaction. Even a partial transfer made the Source chargeable, so that status alone did not establish that the full requested amount had arrived (L102–111, L221–225).
- The guide directed merchants to attach the chargeable Source to a Customer before charging it. Attachment was required for reuse. Charges used both IDs and increased `receiver[amount_charged]` without changing `receiver[amount_received]`. The difference was available to charge. Exhausting the balance returned the Source to `pending` until further funding (L113–143).
- Charges normally succeeded immediately unless an unexpected error occurred. Stripe recommended waiting for `charge.succeeded` before notifying the customer that the order was confirmed (L145–155).
- Refunds could be submitted through the Dashboard or API only within 180 days of the original charge. Stripe normally emailed the customer for refund account details. With `receiver[refund_attributes_method]` set to `manual` at creation, the integration could obtain the sender’s IBAN and name from `source.transaction.created` and update the Source. Missing manual details triggered `source.refund_attributes_required` on a refund attempt and had to be supplied through the API (L159–185, L189).
- Refund account details could be added only once. All subsequent refunds for that Source went to the first account supplied. Refunds began `pending` and completed as `succeeded`. A `refund.failed` event and `failed` status required the merchant to return the funds outside Stripe (L187–191).
- The guide described SEPA Credit Transfers as irreversible. Customers could still request their money back, and Stripe reviewed each request and could take action (L193–195).
- In the captured test flow, creating a Source with test API keys automatically created a €10 transaction without a reference and immediately sent both funding events. Special `owner[email]` values customized the amount or reference, and API updates to that field simulated additional transfers (L197–215).
- The guide described SDK support for retrieving Source transactions as forthcoming and suggested curl or custom library extensions. Its transaction history example listed transfer amounts, sender details and a reference for a specific Source (L217–219, L242–274).

## Related

- [[stripe]]
- [[stripe-sources]]

## Raw Sources

- [[raw/stripe-sources-sepa-credit-transfer-2026-11-07|sources/sepa-credit-transfer · 2026-11-07]]
