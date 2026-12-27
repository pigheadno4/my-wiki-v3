---
title: "Stripe — Charges in NetSuite"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/stripe-charges-netsuite"
raw_files:
  - "stripe-use-stripe-apps-netsuite-stripe-charges-netsuite-2026-11-07.md"
tags: [stripe, netsuite-reconciliation]
---

## Overview

The November 7, 2026 guide described how the Stripe Connector for NetSuite reconciled Stripe charges and payments, mapped them to customers and invoices, and handled deposits, receivables and asynchronous payment failures.

## Key takeaways and detail locators

- NetSuite charges represented the full payment in the customer’s payment method currency. Stripe fees and currency conversion appeared on the deposit record. For Connect charges, the connector added transfer and platform fee details to the charge memo. L11–L13
- For payments initiated through the merchant’s back end or Dashboard, the connector created a NetSuite payment and applied it to an invoice when applicable. The guide described the connector creating a deposit after two days and moving the payment to the appropriate general ledger account. L17–L21
- Stripe Billing subscription charges always had an invoice. The connector synced the billing period invoice before creating and applying the payment. With revenue recognition enabled, it also synced the subscription start and end dates. A one-off charge could be associated with a customer alone. L33–L37
- The connector recorded a `CustomerPayment` under the associated customer and copied any charge `description` into the memo. Charges without a Stripe customer went under the global customer `Stripe Unallocated Charges`. L39–L41, L67–L69
- Invoice transaction records debited accounts receivable. When a charge was neither applied to a Stripe invoice nor created through the invoice payment page, the connector left the payment credit without a matching debit. The guide instructed users to supply the missing debit through a journal entry or a NetSuite invoice for the customer. L43–L52
- For asynchronous methods such as ACH Direct Debit, the guide described immediate syncing of pending payments. It also said the connector could create the NetSuite payment when a balance transaction ID became available, potentially hours later. It left the timing of pending sync before ID availability unresolved. Funds did not transfer immediately. L56–L63
- On asynchronous failure, the connector created a customer refund, applied it to the original charge and recorded the failure reason. If the payment had been applied to a NetSuite invoice, the connector unapplied it and the invoice changed from `Paid in full` to `Open`. If the failed payment generated no balance transaction ID, the connector took no action in NetSuite and could not close the payment with a refund or credit memo. L61–L65

## Related

- [[stripe]]
- [[stripe-netsuite-reconciliation]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-stripe-charges-netsuite-2026-11-07|use-stripe-apps/netsuite/stripe-charges-netsuite · 2026-11-07]]
