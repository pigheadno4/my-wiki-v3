---
title: "Manually Approve Payments on Your Server"
type: source
date_ingested: 2026-04-22
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/custom/manual-approval"
raw_files:
  - "stripe-payments-custom-manual-approval-2026-11-07.md"
  - "stripe-checkout-manual-approval-2025.md"
tags: [stripe, checkout-sessions, manual-approval, fraud-prevention, inventory, server-side]
date_updated: 2026-12-21
---

## November 2026 · payments/custom/manual-approval

The November 7, 2026 custom Checkout guide describes manual approval as a feature under development. Merchants can request preview access to run server-side checks on customer information before finalizing payment.

- The November guide at `https://docs.stripe.com/payments/custom/manual-approval` follows the April 22 guide at `https://docs.stripe.com/payments/advanced/manual-approval` (November lines 1–2 and April source header).
- Suggested checks include custom or third-party fraud prevention, sufficient inventory and support for the customer’s chosen payment information. Manual approval is compatible with dynamic line items (lines 9–19).
- The Payment Intents API does not support this manual approval feature. The guide points Payment Intents users to the separate server-side payment finalization guide for running custom logic (lines 21–23).
- The preview registration example posts an email address and the preview identifier `checkout_manual_approval_preview` to `https://docs.stripe.com/preview/register`. Registration does not establish access or payment success (lines 27–35).

> [!warning] Contradiction
> The earlier summary says implementation instructions are available through the full Checkout Sessions integration path. The November guide describes a feature under development and provides preview registration instructions only. It does not establish where implementation instructions are available (lines 25–35).

- [[stripe]]

## Summary

Stub/navigation page for the manual approval feature in Checkout Sessions. Allows server-side logic to run before finalizing a payment. Implementation guide is behind the full Checkout Sessions integration path.

## Key Facts

- **Checkout Sessions only** — not available for Payment Intents API
- **Compatible with**: dynamic line items feature
- **PI alternative**: "finalize payments on the server" pattern (`stripe.paymentIntents.confirm()` server-side)

## Use Cases

- Custom or third-party fraud prevention logic
- Inventory checks before confirming payment
- Payment method compatibility checks

## Related Pages

- [[source-stripe-checkout-dynamic-line-items]] — compatible feature
- [[stripe-checkout]] — Checkout concept page

## Raw Sources

- [[raw/stripe-payments-custom-manual-approval-2026-11-07|payments/custom/manual-approval · 2026-11-07]]

- [[stripe-checkout-manual-approval-2025]] — verbatim stub page (22 lines)
