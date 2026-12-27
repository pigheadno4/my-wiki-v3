---
title: "Stripe — NetSuite fields and record references"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/fields-references"
raw_files:
  - "stripe-use-stripe-apps-netsuite-fields-references-2026-11-07.md"
tags: [stripe, netsuite-reconciliation]
---

## Overview

The November 7, 2026 reference documented how the Stripe Connector for NetSuite mapped Stripe objects to NetSuite records, stored identifiers in both systems and used fields on custom NetSuite forms.

## Key takeaways and detail locators

- Charges mapped to customer payments, disputes to customer refunds and payouts to deposits. Credit notes generally mapped to credit memos and sometimes to refunds. Invoices and refunds mapped to invoices and customer refunds respectively, with credit memos in some cases. Monthly invoices represented subscriptions without a separate subscription record. The mapping table also covered customers, coupons, prices and invoice items (L17–L27).
- After a successful sync, the new NetSuite record’s internal ID was saved in the Stripe record’s metadata. NetSuite stored Stripe IDs in `memo` and `externalId` for credit memos, customer payments, deposits, disputes and invoices. For customers, the ID was added to Comments only if `externalId` was empty. Items used Item Name, Item ID, other display name fields and `externalId` (L31–L43).
- Memos containing Stripe IDs used the `Stripe:` prefix. The connector treated memo notes as informational, so users could clear or replace them. Depending on the transaction, notes could include the original transaction date, a charge description when no invoice or order was associated, or details of customer balance changes and payments (L47–L54).
- Stripe-created NetSuite records used the corresponding Stripe ID as the external ID for lookup. Credit memos used the `ns_memo:` prefix. Discount items for Stripe prices used the ID of the price receiving the discount as a prefix. Other integrations must preserve the external IDs Stripe set (L58–L65).
- Custom forms for records the connector created or used had to include the listed default fields. The table identified invoice fields as read-only and `amountRemaining` as Amount Due. It also specified `externalId` for customers, the line items sub-list for credit memos and all payment, other deposit and cash back sub-lists for deposits (L69–L86, L98–L100).
- For both `CustomerPayment` and `CustomerRefund`, the reference instructed users to set `tranDate` to the exact Stripe transaction date and `paymentMethod` to the Stripe payment method automatically created in their account. The connector set `account` to the undeposited funds account (L87–L97).

## Related

- [[stripe]]
- [[stripe-netsuite-reconciliation]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-fields-references-2026-11-07|use-stripe-apps/netsuite/fields-references · 2026-11-07]]
