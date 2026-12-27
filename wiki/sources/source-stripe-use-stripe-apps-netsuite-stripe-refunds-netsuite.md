---
title: "Stripe — Refunds in NetSuite"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/stripe-refunds-netsuite"
raw_files:
  - "stripe-use-stripe-apps-netsuite-stripe-refunds-netsuite-2026-11-07.md"
tags: [stripe, netsuite-reconciliation]
---

## Overview

The November 7, 2026 guide described how the Stripe Connector for NetSuite synced Stripe refunds into NetSuite, selected accounting records according to how the payment was applied, and reconciled refunds to bank deposits.

## Key takeaways and detail locators

- For a refund issued through the Stripe API or Dashboard, the connector created a customer refund directly against an unapplied payment. For an invoice payment, it created a credit memo and customer refund, applying the memo to the refund rather than the invoice. It used the new invoice if the payment had been reassigned and omitted the memo if the payment had been removed from the invoice. Cash sales were unsupported. Stripe did not identify which invoice lines a refund covered. (L15–L28)
- The connector immediately applied delayed-notification payments such as ACH Direct Debit and treated them as successful until failure. On failure, it unapplied the payment from the invoice and applied a NetSuite refund to the payment to reverse the ledger impact. The refund showed Stripe’s payment failure details. (L30–L39)
- When a Stripe refund itself failed, the connector posted the reversed income amount to the **Refund failures** account configured in Account Mapping, falling back to **Income** if no account was configured. (L41–L43)
- The implementation partner could set the account’s record sync start date to include historical transactions. For a transaction created before that date, the manual process required creating the refund in Stripe, creating a credit memo and customer refund in NetSuite, and reconciling the refund to the bank deposit manually because the connector skipped it. (L45–L53)
- Alternatively, the implementation partner could enable `Summarize transactions before backfill` in Stripe app settings. After the refund was created in Stripe, the connector could represent it on the deposit using a single income account, without linking it to the original invoice or creating a credit memo or customer refund. The guide advised reviewing the accounting and technical implications with the partner. (L55–L57)
- The connector posted `CustomerRefund` records to `Undeposited Funds`. Once Stripe included the refund in a payout, the connector linked it to a NetSuite deposit and moved the amount to cash. Stripe fee refunds appeared separately under `Other Deposits` on the deposit, outside `CustomerRefund` and `CreditMemo` records. (L59–L65)
- For a partial refund on a single-item invoice, the credit memo used the original line item and refund amount. For multiple items, the connector used the non-inventory `Stripe Partial Refund Item` because it could not identify the affected lines. With revenue recognition enabled, that item used the configured schedule and deferred revenue account. (L67–L72)
- The general credit memo default was to reuse original invoice items, reversing revenue in their original accounts. NetSuite did not allow a separate refund account per item. An implementation partner could enable **Global item for refund credit memos** to substitute `Stripe Refund Item`, allowing a specific posting account or avoiding inventory changes. The global item initially posted to the default income account. The connector preserved edits to the item’s account, name and other properties in NetSuite. (L74–L86)

## Related

- [[stripe]]
- [[stripe-netsuite-reconciliation]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-stripe-refunds-netsuite-2026-11-07|use-stripe-apps/netsuite/stripe-refunds-netsuite · 2026-11-07]]
