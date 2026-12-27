---
title: "Stripe — Deposit automation in NetSuite"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/deposit-automation"
raw_files:
  - "stripe-use-stripe-apps-netsuite-deposit-automation-2026-11-07.md"
tags: [stripe, netsuite-reconciliation]
---

## Overview

The November 7, 2026 guide described how the Stripe Connector for NetSuite created bank deposits for Stripe payouts as part of daily bank reconciliation. Deposit automation was included in every automated payment workflow the connector supported (L11–L15).

## Key takeaways and detail locators

- The connector created payment and refund records for Stripe transactions and posted them to Undeposited Funds in NetSuite (L15–L17).
- After Stripe notified the connector that a payout had successfully arrived at the user's bank, the connector created a NetSuite bank deposit containing all payments, refunds and disputes from that day's deposit (L18–L19).
- When adding payments and refunds to the deposit, the connector moved them from Undeposited Funds to the bank account specified on the deposit (L26–L31).
- The connector calculated applicable processing, currency conversion, dispute and refund fees and posted them as separate line items to the user's specified expense accounts (L20).
- The connector ensured that the deposit total and date matched the bank statement. The user still needed to match the NetSuite deposit record to the Stripe deposits on that statement (L11, L21).

## Related

- [[stripe]]
- [[stripe-netsuite-reconciliation]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-deposit-automation-2026-11-07|use-stripe-apps/netsuite/deposit-automation · 2026-11-07]]
