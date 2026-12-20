---
title: "November 2026 Connect payment disputes"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/disputes"
raw_files:
  - "stripe-connect-disputes-2026-11-07.md"
tags: [stripe, connect, payments, disputes, transfer-reversals]
---

## November 2026 Connect payment disputes

The November 7, 2026 [[stripe|Stripe]] guide separates which account responds through the API, where Stripe first debits the disputed amount, and who pays the dispute fee (raw lines 9–20).

### API context, disputed amount and fee payer

For direct charges, respond in the connected account context using its ID in `Stripe-Account`. Stripe first attempts to debit the disputed amount from the connected balance. If that fails, ultimate responsibility follows the loss-liability setting. The separate dispute fee matrix bills the platform for `application` in either Accounts v1 `controller.fees.payer` or Accounts v2 `defaults.responsibilities.fees_collector`. It bills the connected account for v1 `account`, v2 `stripe`, and the listed legacy `application_custom` and `application_express` values. The unified accounts beta rows also bill the connected account for dispute fees and direct platforms to Stripe Support about changing the payer (raw lines 16–41).

For destination charges and separate charges and transfers, respond through the platform account. Stripe debits both disputed principal and fees from the platform, with or without `on_behalf_of` (raw lines 16–20 and 43–45).

### Transfer reversal timing and destination workflows

Listen for `charge.dispute.created`. The guide says a platform accepting the dispute can reverse the transfer immediately. When challenging, wait for the outcome and reverse only on a loss. If the platform already reversed and then wins, insufficient platform funds or cross-border restrictions can prevent paying the connected account back. In a separate failure path, if Stripe bears connected-account negative balances, insufficient connected available funds can block reversal. Retry when funds become sufficient. External debit of a negative connected balance has its own `debit_negative_balances=true` condition (raw lines 47–63).

For a destination charge with a Transfer, either use the lost-dispute workflow at closure or the pair that reverses on withdrawal and returns funds after winning and reinstatement. The guide warns that combining these approaches can reverse the same Transfer twice. An inquiry does not trigger the withdrawal workflow because Stripe has not withdrawn funds. The reinstatement transfer is still subject to the repayment limits. Embedded dispute-management components and Smart Disputes are separate routes. The capture gives no observed dispute or reversal result (raw lines 65–95).

## Related Pages

- [[source-stripe-connect-charges#Refunds and disputes]] — Charge-specific debits and refunds.
- [[stripe-connect-transfers#Transfer Reversals]] — Transfer reversal operation and scopes.
- [[source-stripe-connect-accounts-v2-connected-account-configuration#Fees and losses]] — Separate responsibility configuration.

## Raw Sources

- [[raw/stripe-connect-disputes-2026-11-07|Disputes on Connect platforms, captured 2026-11-07]]
