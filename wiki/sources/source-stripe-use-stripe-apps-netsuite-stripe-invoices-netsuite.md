---
title: "Stripe — Invoices in NetSuite"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/stripe-invoices-netsuite"
raw_files:
  - "stripe-use-stripe-apps-netsuite-stripe-invoices-netsuite-2026-11-07.md"
tags: [stripe, netsuite-reconciliation]
---

## Overview

The November 7, 2026 guide described how the Stripe Connector for NetSuite automatically synced invoices originating in Stripe Billing subscriptions or Stripe Invoicing into NetSuite. It covered accounting records for payments, refunds, subscription changes and unpaid invoices, separate from collecting payments on NetSuite invoices (L7–L16).

## Key takeaways and detail locators

- For each subscription billing period, the connector created a NetSuite invoice including product prices. When an invoice was paid, it created and applied a NetSuite customer payment. When a refund was initiated, it created a credit memo and customer refund and applied the memo to the refund to reverse cash and income (L9–L15).
- Subscription changes left the initial Stripe and NetSuite invoices unchanged. Each invoice continued to generate revenue for its own billing period. The next cycle’s invoice included prorations and product changes. Upgrades charged the difference after allowing for unused time. Downgrades credited unused value to the Stripe customer balance without a refund. The connector recorded the credit applied to the next invoice with a credit memo, and excess credit carried forward (L16–L32).
- For a yearly-to-monthly switch, the guide recommended a full refund, cancellation and replacement in Stripe to recognize no revenue on the original yearly subscription. For partial revenue recognition on the new monthly subscription, it described refunding only the prorated unused time before cancellation and replacement. It advised discussing a direct midterm change with the implementation partner (L36–L48).
- The connector could ignore trial invoices whose lines were all zero. Syncing them required the implementation partner to enable `Sync trial invoices` in Stripe app settings. The connector still synced invoices with nonzero lines that netted to zero because those lines could affect the general ledger (L52–L58).
- The guide supported but discouraged paying invoices with Stripe customer credit. A negative balance could cover part or all of an invoice. For multiple lines, the connector used `Stripe Customer Balance Item` because it could not allocate the credit by item. A positive balance below the invoice currency’s payment minimum could appear on the next invoice as `Stripe Customer Balance Debit Item`. An invoice below the minimum was not created in NetSuite (L62–L66).
- Editing a Stripe invoice caused the connector to void the original NetSuite invoice with a credit memo and create a replacement. Because NetSuite did not allow negative invoices, Stripe represented a negative invoice as a zero-dollar invoice in NetSuite and applied the negative amount to the next invoice as a customer balance credit (L70–L74).
- After a failed payment, the invoice remained unpaid in Stripe and open in NetSuite pending payment, voiding or an uncollectible designation. Stripe could be configured to mark the invoice uncollectible after all retries failed. A retry setting that canceled the subscription also marked the associated invoice uncollectible. Without automatic marking or another closing process, unpaid invoices remained open in NetSuite (L78–L84, L100–L113).
- When an open, unpaid invoice on a past-due subscription was marked uncollectible, Stripe stopped collection and treated the subscription as paid for continuation purposes while its status remained `past_due`. By default, the connector closed the NetSuite invoice with a credit memo that reversed accounts receivable and posted to an income account. `Keep unpaid invoices open` disabled automatic closure. The connector did not support reopening invoices marked uncollectible in Stripe (L92–L104).
- Closing credit memos normally used the original items’ revenue recognition schedules. The implementation partner could enable `Global item for unpaid invoices` in Stripe app settings to allow a separate bad debt item and a custom posting account. With that item, the original schedules were not copied (L117–L124).
- The connector reported the dates Stripe recorded `paid`, `uncollectible` or `void`. Custom dunning could cause the invoice closing date to differ from Stripe’s date (L126).
- One-time prices created with `price_data` were archived after use and mapped to the global `Stripe Item`. Shipping costs appeared on a NetSuite invoice line using the `Stripe Shipping` global item (L86–L88, L128–L130).

## Related

- [[stripe]]
- [[stripe-netsuite-reconciliation]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-stripe-invoices-netsuite-2026-11-07|use-stripe-apps/netsuite/stripe-invoices-netsuite · 2026-11-07]]
