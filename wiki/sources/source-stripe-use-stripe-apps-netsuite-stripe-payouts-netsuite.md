---
title: "Stripe — Payouts in NetSuite"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/stripe-payouts-netsuite"
raw_files:
  - "stripe-use-stripe-apps-netsuite-stripe-payouts-netsuite-2026-11-07.md"
tags: [stripe, netsuite-reconciliation]
---

## Overview

The November 7, 2026 guide described how the Stripe Connector for NetSuite reconciled automatic Stripe payouts by validating payments, refunds and disputes against NetSuite records, grouping transactions and fees into one bank deposit per payout, and automating currency conversion (L7–L9, L41–L51, L82–L86).

## Key takeaways and detail locators

- The connector checked that each corresponding NetSuite record was still undeposited, posted to `Undeposited Funds` and equal in amount to the Stripe transaction. When all records passed, it created a linked deposit, changed payments and refunds from `Not Deposited` to `Deposited` and moved them to the bank account specified on the deposit (L28–L36, L41–L51).
- A single failed validation prevented the entire payout from syncing. Administrators received an email identifying the failed records and reasons. The connector retried automatically after validation failure or a Stripe payout update. Users could also retry through the synced records drawer (L53–L57).
- The connector checked the deposit total and transaction date against the bank statement. A deposit that differed from the payout prompted a memo note. Possible causes included unsupported configurations and transactions predating the record sync start date (L20–L23).
- A bank-blocked debit payout could sync to NetSuite as successful while remaining absent from the bank register. The guide instructed users to group the blocked debit payout with the successful Stripe payout (L96).
- Stripe fees and fee refunds used `Cash Back` and `Other Deposit` line items. Dispute fees and reversals used `Cash Back`. Most fees defaulted to `Payment fees`. Stripe service fees shared the processing fee account by default. Users could customize applicable expense accounts under **Settings** > **Accounts mapping** by disabling `Only show accounts used` (L17–L19, L61–L66).
- Third-party application fees were aggregated per payout in a separate expense account by default. Connect users could enable a breakdown under **Bank Deposit Automation** to show transfers and application fees separately for each connected account, with its name and ID in the memo (L67).
- Under Interchange Plus pricing, fees arrived later from card networks and did not appear on Dashboard charges or test payouts. Bank payouts separated network and Stripe fees, which could post to distinct NetSuite income accounts (L68).
- A Stripe account with multiple bank accounts in different currencies required a NetSuite bank account mapping for each Stripe bank account (L70–L72).
- In OneWorld with multiple subsidiaries, the fee and bank account subsidiaries had to match unless the subsidiary was assigned to a parent with `Include Children` enabled. Separately, every payment customer’s subsidiary had to match the bank account subsidiary. The connector handled customer matching automatically when it created both customers and payments (L76–L78).
- Deposit automation required automatic payouts. The guide recommended `Automatic every day` to keep payout volume down given NetSuite’s stated limit of 10,000 transactions for creation and sending. Weekly payouts were also an option for low volumes (L82–L86).
- With manual payouts, deposit automation, fee and dispute recording, and currency conversion were unavailable. NetSuite payments lacked mappings to specific charges, refunds or disputes. Payments, refunds and disputes remained in `Undeposited Funds` for manual handling. The connector could neither select payments for a deposit nor move them to the bank account. Invoices, cash application and refunds still reconciled and synced (L88–L94).
- Test payouts were created automatically. Testing sync required waiting for a payout to bundle test charges and refunds. The guide recommended a test card that moved funds directly to the available balance (L100–L102).

> [!warning] Contradiction
> The November 7, 2026 payout guide (L17–L19) places dispute fees and reversals under `Cash Back` on a NetSuite deposit. For a won dispute, the [[source-stripe-use-stripe-apps-netsuite-stripe-disputes-netsuite|dispute guide]] (L25–L30) places the chargeback reversal and the fee refund on separate `Other Deposit` lines. The guides leave the reversal’s deposit classification unresolved.

## Related

- [[stripe]]
- [[stripe-netsuite-reconciliation]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-stripe-payouts-netsuite-2026-11-07|use-stripe-apps/netsuite/stripe-payouts-netsuite · 2026-11-07]]
