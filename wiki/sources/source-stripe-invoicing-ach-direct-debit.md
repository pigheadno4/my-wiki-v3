---
title: "November 2026 invoicing with ACH Direct Debit"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/ach-direct-debit"
raw_files:
  - "stripe-invoicing-ach-direct-debit-2026-11-07.md"
tags: [stripe, ach-direct-debit, invoicing, connect]
---

## November 2026 invoicing with ACH Direct Debit

The November 7, 2026 guide covers US Stripe users accepting invoices paid from US bank accounts. Enable ACH Direct Debit either as a default in Billing settings or on an individual invoice. On the hosted invoice page, customers can enter bank details or use the default method. If there is no default method, the guide says the invoice includes all available methods. It describes automatically saving bank information after a one-off invoice paid through its invoice link, for use on later invoices (raw lines 5–27).

- [[source-stripe-invoicing-hosted-invoice-page#One-time payment method saving and redisplay]] — The separate Hosted Invoice Page guide describes configurable one-time method saving and new-account Offer consent. The two guides leave the interaction with the ACH example unresolved.

### Customer entry and pre-collected bank details

- In the hosted flow the customer selects **US bank account**, chooses and logs in to their bank, connects the account, returns to the invoice, and selects **Pay** and accepts the terms (raw lines 48–59).
- For Dashboard precollection, add a US bank account to the Customer. The customer verifies it through microdeposits, which can take up to two days. Set the method as default after verification. For a new invoice, **Charge immediately** uses the default. For a finalized invoice, **Charge customer** lets you select a saved ACH method (raw lines 29–42).

The guide's unversioned ACH API workflow says every finalized invoice has an associated PaymentIntent and points to confirming it to collect payment. Keep that statement scoped to this guide. For the separately versioned Invoice Payment relationship and confirmation-secret guidance, see [[source-stripe-api-invoices-object#March 2025 Basil multiple partial payments on invoices|the March 2025 Basil invoice migration]] (raw lines 44–46).

### Connect fees and testing

For Connect platforms that allocate different fees by payment method, the guide recommends separate charges and transfers instead of the basic `application_fee_amount` parameter, so the transfer can deduct the applicable fee from the business's share. It presents this as a configuration choice for that use case (raw lines 61–63).

In a sandbox, use **Test Institution** for instant verification, or manually enter a test account for the microdeposit flow. The guide describes sandbox clearing as immediate and live completion as taking several days. It separately says to finish initiating microdeposits in Stripe and expect the instructions email in one to two business days. The email, verification and clearing are separate steps (raw lines 65–98).

## Related Pages

- [[stripe]] and [[stripe-index#api/invoices|Stripe Invoices API index]]
- [[source-stripe-ach-direct-debit#Timing and verification|General ACH timing and verification]] and [[source-stripe-ach-direct-debit#Eligibility, billing details, and support|General ACH eligibility and support]]
- [[stripe-ach-direct-debit#Verification|ACH verification routes]]
- [Hosted invoice page](https://docs.stripe.com/invoicing/hosted-invoice-page.md), [Invoicing payment methods](https://docs.stripe.com/invoicing/payment-methods.md) and [Invoicing API](https://docs.stripe.com/api/invoices.md)

## Raw Sources

- [[raw/stripe-invoicing-ach-direct-debit-2026-11-07|November 2026 ACH Direct Debit invoicing guide]]
