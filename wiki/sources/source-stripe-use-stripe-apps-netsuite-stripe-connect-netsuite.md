---
title: "Stripe — Connect reconciliation in NetSuite"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/stripe-connect-netsuite"
raw_files:
  - "stripe-use-stripe-apps-netsuite-stripe-connect-netsuite-2026-11-07.md"
tags: [stripe, netsuite-reconciliation]
---

## Overview

The November 7, 2026 guide described public-preview support in the Stripe Connector for NetSuite for automatically reconciling Connect charges, refunds, disputes, transfers and application fees for platforms and connected accounts (L9–L28).

## Key takeaways and detail locators

- The account type needed full access to the Stripe-hosted Dashboard to install and use the Stripe App. The connector required automatic bank payouts and did not support manual payout scheduling (L20–L22, L30–L32).
- Direct and destination charges synced like regular charges. The connector added transfer and platform fee details as applicable to the `CustomerPayment`, `CustomerDeposit` or `CashSale` memo. Refund and dispute records retained the original Connect memo (L26–L27, L36–L45).
- On each payout’s NetSuite bank deposit, platforms saw outgoing transfers to connected accounts as negative amounts and application fees collected from them as positive amounts. Connected accounts saw incoming transfers as positive amounts. Platform fees deducted from their payouts typically appeared in the charge’s `fee_details` rather than as separate application fee balance transactions (L17–L18, L49–L52).
- By default, the connector grouped deposit activity into two summary lines for transfers and application fees. Under **Settings** > **Bank Deposit Automation**, users could enable **Break down Connect transactions per connected account** to show separate transfer and fee lines with each connected account’s business name and ID in the memo (L54–L63).
- Under **Settings** > **Accounts mapping**, transfers posted to `Connect transfers`. Platform application fees posted to `Connect application fees collected` or, if that mapping was unset, to `Connect transfers` (L70–L77).
- For Stripe Billing with Connect, the connector included application fee information for the billing period in the corresponding NetSuite invoice memo (L79–L81).

## Related

- [[stripe]]
- [[stripe-netsuite-reconciliation]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-stripe-connect-netsuite-2026-11-07|use-stripe-apps/netsuite/stripe-connect-netsuite · 2026-11-07]]
