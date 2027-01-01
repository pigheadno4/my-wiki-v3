---
title: "Stripe Billing Contracts"
type: concept
category: technology
tags: [stripe, billing, contracts, collections]
---

## Contracts and collection

Stripe Billing Contracts model negotiated prices and defined service periods. The November 2026 guide marks the product private preview and limits Dashboard creation and editing to sandboxes. The Contract’s lifecycle `status` is separate from its `collection_status`, which describes collection of the Contract’s invoices. See [[source-stripe-billing-contracts]].

For automatically charged Contract invoices, the November guide measures the fixed 15-day unpaid deadline from invoice finalization. An additional attempt does not reset the deadline. Draft cycle invoices created while the Contract was unpaid keep `auto_advance=false` after recovery. See [[source-stripe-billing-contracts-automatic-collection]].

## Sources

- [[source-stripe-billing-contracts]] — November 2026 Contracts guide, including lifecycle, scheduled terms, fee mutation and collection.
- [[source-stripe-billing-contracts-automatic-collection]] — November 2026 guide to payment defaults, collection deadlines and invoice recovery.

## December 2026 documentation

- [[source-stripe-changelog-endive-2026-12-16-contracts-api#December 29, 2026 · Adds the Contracts API for negotiated billing agreements|Adds the Contracts API for negotiated billing agreements]] — Stripe Billing Contracts API `2026-12-16.preview` public preview release note for negotiated billing, contract lifecycle, term retrieval and integration upgrades.

- [[source-stripe-billing-contracts#December 29, 2026 · Contracts|Contracts]] — Stripe Billing Contracts `2026-12-16.preview` guide to negotiated billing, activation, scheduled fees, collection and cancellation.

- [[source-stripe-billing-contracts-automatic-collection#December 29, 2026 · Collect contract payments automatically|Collect contract payments automatically]] — Stripe Billing Contracts `2026-12-16.preview` guide to automatic charges, collection method changes and invoice recovery.
