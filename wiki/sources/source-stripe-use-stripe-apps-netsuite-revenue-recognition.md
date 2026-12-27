---
title: "Stripe — Revenue recognition with the NetSuite connector"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/revenue-recognition"
raw_files:
  - "stripe-use-stripe-apps-netsuite-revenue-recognition-2026-11-07.md"
tags: [stripe, netsuite-reconciliation]
---

## Overview

The November 7, 2026 guide described how the Stripe Connector for NetSuite synchronized Stripe Billing subscription invoice periods to NetSuite for revenue recognition. It covered NetSuite Advanced Revenue Management (ARM), a separate data import option for users without ARM, and the accounting treatment of refunds and discounts.

## Key takeaways and detail locators

- The connector supported NetSuite ARM only for the documented engine integration. It excluded NetSuite classic or legacy revenue recognition and Stripe Revenue Recognition. Without ARM, users could import line-item revenue periods into NetSuite and arrange their own manual or custom automated recognition process. (L9–L11, L62–L64)
- During onboarding, users specified the recognition rule the connector applied when creating an item. They could use a field mapping for the rule. By default, the connector copied each Stripe invoice line’s period dates to the corresponding NetSuite line’s Stripe start and end date fields. A script or workflow could copy them to other fields. (L15–L16, L26–L28)

> [!warning] Contradiction
> The guide described Stripe’s end date as exclusive and NetSuite’s as inclusive. It said NetSuite’s last day was one day earlier than Stripe’s end date, but also said the connector added one day to Stripe’s end date. The adjustment direction remained unresolved. (L22–L24)

- For full or partial subscription invoice refunds, the connector created a credit memo and customer refund. The memo copied the invoice’s recognition schedule regardless of revenue already earned. Later edits to the memo’s schedule did not change the invoice, even before the invoice’s first recognition journal entry. Credit memos representing customer balance payments also copied the invoice schedule. (L32–L34, L54, L58–L60)
- In the guide’s example, September was still open on October 15. A full credit memo for a September USD 120 invoice on a 12-month straight-line schedule allocated USD 10 each to September and October. In the closed-period example, September closed before memo creation, so September’s refund revenue shifted to October and the schedule showed two identical October entries. (L38–L40, L56)
- Users had to create recognition journal entries manually at each period end before closing it to move deferred revenue to earned income. Skipping that step left the period’s revenue deferred and omitted refund revenue for credit memos created after the last journal entry against invoices that earned revenue in the closing period. Recognition could appear to attempt a posting to a closed month. (L18, L42–L46)
- Coupons appeared as non-posting discounts bundled with the applicable NetSuite item and reduced its total for recognition calculations. Users could customize the deferred revenue account through field mappings. The example mapped `metadata.netsuite_deferred_revenue_account` to `deferred_revenue_account_id` using the account’s internal ID. (L50, L68–L74)

## Related

- [[stripe]]
- [[stripe-netsuite-reconciliation]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-revenue-recognition-2026-11-07|use-stripe-apps/netsuite/revenue-recognition · 2026-11-07]]
