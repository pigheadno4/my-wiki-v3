---
title: "Stripe — Disputes in NetSuite"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/stripe-disputes-netsuite"
raw_files:
  - "stripe-use-stripe-apps-netsuite-stripe-disputes-netsuite-2026-11-07.md"
tags: [stripe, netsuite-reconciliation]
---

## Overview

The November 7, 2026 guide described how the Stripe Connector for NetSuite automatically recorded disputes and chargebacks immediately after they occurred in Stripe. It covered invoice credit memos, dispute fees, won disputes and adjustments when the disputed amount differed from the original payment. (L5–L9, L15–L21, L23–L58)

## Key takeaways and detail locators

- When a customer disputed a charge, Stripe charged the merchant a processing fee and withdrew the full charge amount from the merchant’s Stripe balance. The merchant supplied evidence through Stripe for the bank to evaluate. The connector created a customer refund and recorded the fee as a cash-back line on the bank deposit. The fee defaulted to the credit card processing fee account, configurable under **Settings** > **Accounts mapping** > **Dispute fees** in the Stripe app. (L13–L18)
- If the merchant had applied the disputed payment to a NetSuite invoice, the connector always created a credit memo against that invoice, using the original invoice items by default. (L19, L42)
- When the bank ruled in the merchant’s favor, Stripe returned the disputed amount and fee to the merchant’s Stripe balance and included the full original charge in the next payout. NetSuite showed the fee refund and chargeback reversal as separate **Other Deposit** lines. The reversal defaulted to the income account, configurable under **Settings** > **Accounts mapping** > **Dispute reversals**. (L20–L21, L25–L34)
- The connector accounted for reversal cash. The merchant handled income, revenue recognition and cash application manually or through automation. The guide gave posting reversal cash to accounts receivable and creating journal entries or invoices for income as an example. (L32–L36)
- To replace original invoice items with `Stripe Dispute Item`, the merchant needed to ask the implementation partner to enable **Global item for dispute credit memos** and review the accounting and technical implications. This option supported posting to a specific account or avoiding inventory changes. The item defaulted to the income account. The merchant could edit its account and other properties in NetSuite, and the connector preserved those edits. (L40–L46)
- Amount mismatches could arise from external payment calculations or a dispute exceeding the original charge, including in a currency conversion example. For a single-item invoice, the connector adjusted that item to the disputed amount. For multiple items, it used a global `Stripe Dispute Item` for the full disputed amount because it could not identify which items to adjust. The guide did not specify whether this fallback required partner enablement. (L50–L58)
- The guide directed merchants to create a dispute with a test card in their Stripe test environment. (L60–L62)

> [!warning] Contradiction
> The November 7, 2026 [[source-stripe-use-stripe-apps-netsuite-stripe-payouts-netsuite|payout guide]] (L17–L19) places dispute fees and reversals under `Cash Back` on a NetSuite deposit. For a won dispute, the dispute guide (L25–L30) places the chargeback reversal and the fee refund on separate `Other Deposit` lines. The guides leave the reversal’s deposit classification unresolved.

## Related

- [[stripe]]
- [[stripe-netsuite-reconciliation]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-stripe-disputes-netsuite-2026-11-07|use-stripe-apps/netsuite/stripe-disputes-netsuite · 2026-11-07]]
