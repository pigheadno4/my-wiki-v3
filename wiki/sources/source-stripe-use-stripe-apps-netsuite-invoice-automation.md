---
title: "Stripe — Billing and Invoicing automation with NetSuite"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/invoice-automation"
raw_files:
  - "stripe-use-stripe-apps-netsuite-invoice-automation-2026-11-07.md"
tags: [stripe, netsuite-payments]
---

## Overview

The November 7, 2026 guide described how the Stripe Connector for NetSuite automatically synced invoices from Stripe Billing subscriptions and Stripe Invoicing into NetSuite. It covered customer matching, payment application, failed payments, refunds, disputes and bank deposit reconciliation at the transaction level (L11–L24).

## Key takeaways and detail locators

- When a customer provided payment information through a Stripe payment flow on the business’s website, Stripe created a `Customer` object. The connector created a NetSuite customer or linked an existing one when creating the invoice (L19–L20, L31–L33).
- The billing workflow described Stripe creating an invoice at the beginning of each billing period. The invoice diagram separately showed the business initiating the flow through its back end or Dashboard, Stripe finalizing the invoice and the connector then creating the NetSuite invoice (L20, L41–L43).
- Synced details included credit notes, discounts, uncollectible invoices, taxes and prorations. If NetSuite revenue recognition was enabled, the connector allocated revenue over the appropriate period for each line item (L11, L21).
- After successful payment, Stripe applied the charge to the invoice. The connector created a NetSuite `Customer Payment`, posted it to Undeposited Funds and applied it to the corresponding invoice (L22, L51–L53).
- If a failed payment resulted in subscription cancellation, the connector could close the NetSuite invoice automatically with a credit memo or take the configured action for failed payments (L22).
- The connector automatically synced refunds and disputes from Stripe to NetSuite. The refund or chargeback diagram showed a credit memo and customer refund, with posting to Undeposited Funds specified for full or partial refunds (L23, L62–L64).
- The connector reconciled Stripe payments against a NetSuite bank deposit and calculated and recorded applicable processing and currency conversion fees. Both payment and refund diagrams showed the connector moving the settled deposit from the bank to a general ledger account (L24, L54, L65).

## Related

- [[stripe]]
- [[stripe-netsuite-payments]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-invoice-automation-2026-11-07|use-stripe-apps/netsuite/invoice-automation · 2026-11-07]]
