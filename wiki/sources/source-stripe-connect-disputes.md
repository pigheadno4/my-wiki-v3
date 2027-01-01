---
title: "November 2026 Connect payment disputes"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/disputes"
raw_files:
  - "stripe-connect-saas-tasks-refunds-disputes-2026-12-29.md"
  - "stripe-connect-disputes-2026-12-29.md"
  - "stripe-connect-saas-tasks-refunds-disputes-2026-11-07.md"
  - "stripe-connect-disputes-2026-11-07.md"
tags: [stripe, connect, payments, disputes, transfer-reversals]
---

## December 29, 2026 · Handle refunds and disputes

Stripe does not automatically return application fees on disputed direct charges, whatever the outcome. To return some or all of the fee to the connected account, the SaaS platform must initiate a refund from its own account.

- For a payment refund, use the platform secret key with connected-account `charge_write` and the connected account ID in `Stripe-Account`. Stripe debits the connected balance. The default is a full refund. For a partial refund, supply a positive integer `amount` in the currency’s minor unit. Set `refund_application_fee=true` to return the full or proportional fee. If omitted or false, return the fee separately with platform `application_fee_write` and no `Stripe-Account` header (lines 9–11 and 24–42).
- Stripe first attempts to debit disputed principal from the connected account. If that fails, negative-balance responsibility determines who bears the loss. Dispute fees follow a separate configuration. The platform pays for `application` in v1 `controller.fees.payer` or v2 `defaults.responsibilities.fees_collector`. The connected account pays for v1 `account`, v2 `stripe` and either version’s listed `application_custom` and `application_express` values (lines 55–68).
- Managed Risk still requires the platform and connected accounts to accept disputes or submit evidence before the deadline. Express Dashboard users can issue refunds and respond to disputes there. These features cannot be disabled when Stripe bears negative-balance responsibility. The embedded demo differs from live use. Its production example of no user authentication applies to Custom accounts without Stripe Dashboard access (lines 70–83).

November 7, 2026 explained application-fee returns for payment refunds but did not address them in the dispute instructions (lines 28–42 and 55–74). December 29, 2026 explicitly directs the platform to refund any portion it wants to return on a disputed charge, regardless of outcome (lines 57–59). November listed the connected account as dispute-fee payer for `application_unified_accounts_beta` in both Accounts versions and referred payer changes to Stripe Support (lines 63–74). December omits those rows and referrals while retaining the other assignments (lines 63–68). The omission establishes neither a new beta payer nor withdrawal of the option. The example’s connected-account ID spelling and the fraud-prevention link changed without changing the refund instructions (November lines 26–42 and 95, December lines 26–42 and 89).

Evidence — [[raw/stripe-connect-saas-tasks-refunds-disputes-2026-12-29|Handle refunds and disputes, December 29]] · Lines 9–22 cover direct-charge scope and terminology, 24–42 cover payment and application-fee refunds, 44–53 cover dispute prevention, 55–70 cover disputed amounts, application fees and dispute-fee payers, and 72–83 cover Express Dashboard and embedded components.

Related — [[stripe]] · [[stripe-connect-payments]]

## December 29, 2026 · Disputes on Connect platforms

For a disputed direct charge, Stripe first attempts to debit the connected account. Whatever the outcome, the platform must initiate a refund from its own account to return some or all of the application fee to the connected account.

- For direct charges, use the connected account ID in `Stripe-Account` for API responses. Negative-balance responsibility determines who bears the loss if the debit fails. Dispute fees follow the separate fee-payer configuration.
- For destination charges and separate charges and transfers, respond through the platform account. Stripe debits the platform for the disputed amount and fees with or without `on_behalf_of`. The usual guidance allows immediate reversal on acceptance and advises waiting for a loss when challenging. For destination charges with a transfer, automate either reversal at closure after a loss or reversal on withdrawal paired with repayment after a win and reinstatement. Combining these workflows risks reversing the same transfer twice. Insufficient platform funds or cross-border restrictions can prevent repayment.

November 7, 2026 covered direct-charge debits and dispute fees without addressing application-fee refunds (lines 24–41). December 29, 2026 explains how platforms return application fees regardless of outcome and omits both `application_unified_accounts_beta` payer rows and their Support guidance (lines 24–35). The remaining payer assignments and both destination-charge workflow options are unchanged (November lines 28–41 and 65–70, December lines 30–35 and 59–64).

Evidence — [[raw/stripe-connect-disputes-2026-12-29|Disputes on Connect platforms, December 29]] · Direct charges, lines 24–35. Destination and separate charges and transfers, lines 39–64. Embedded components and Smart Disputes, lines 68–82.

Related — [[stripe]] · [[stripe-disputes]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Connect payment disputes

The November 7, 2026 [[stripe|Stripe]] guide separates which account responds through the API, where Stripe first debits the disputed amount, and who pays the dispute fee (raw lines 9–20).

### API context, disputed amount and fee payer

For direct charges, respond in the connected account context using its ID in `Stripe-Account`. Stripe first attempts to debit the disputed amount from the connected balance. If that fails, ultimate responsibility follows the loss-liability setting. The separate dispute fee matrix bills the platform for `application` in either Accounts v1 `controller.fees.payer` or Accounts v2 `defaults.responsibilities.fees_collector`. It bills the connected account for v1 `account`, v2 `stripe`, and the listed legacy `application_custom` and `application_express` values. The unified accounts beta rows also bill the connected account for dispute fees and direct platforms to Stripe Support about changing the payer (raw lines 16–41).

For destination charges and separate charges and transfers, respond through the platform account. Stripe debits both disputed principal and fees from the platform, with or without `on_behalf_of` (raw lines 16–20 and 43–45).

#### November 2026 direct charge refunds and disputes for Connect SaaS

The November 7, 2026 SaaS task covers direct charges, including connected accounts that use Express Dashboard with Managed Risk under either pricing model. Stripe debits refunds from the connected balance and first attempts to debit disputed principal there. If the disputed-amount debit fails, ultimate responsibility follows the negative-balance liability setting. The dispute fee follows a separate matrix. It bills the platform for `application` on v1 `controller.fees.payer` or v2 `defaults.responsibilities.fees_collector`; the connected account pays for v1 `account`, v2 `stripe`, the listed legacy Custom and Express values, and `application_unified_accounts_beta`. For the unified beta, the task routes fee-payer changes to Stripe Support. [SaaS raw lines 5–22](../../raw/stripe-connect-saas-tasks-refunds-disputes-2026-11-07.md#L5-L22) and [55–74.](../../raw/stripe-connect-saas-tasks-refunds-disputes-2026-11-07.md#L55-L74)

For the payment refund, use the platform key with connected-account `charge_write` and the connected account ID in `Stripe-Account`. The default is a full refund. A partial refund uses a positive integer amount in the currency’s minor unit. To refund the application fee in the same request, use `refund_application_fee=true`. This returns the entire fee for a full refund and a proportional amount for a partial one. If omitted or false, a separate application-fee refund uses the platform key with platform `application_fee_write` and omits the connected-account header. The guide shows a v1 refund request and no execution result. [SaaS raw lines 24–42.](../../raw/stripe-connect-saas-tasks-refunds-disputes-2026-11-07.md#L24-L42)

Managed Risk still requires the platform and its connected accounts to accept disputes or submit evidence by the deadline. Express users can refund and respond from their Dashboard. When Stripe is responsible for negative balances, the guide requires those Express capabilities and says they cannot be disabled. The separate embedded surfaces are Payments, Payment details, Disputes list and Disputes for a payment. The preview/demo caveat gives an example of Custom accounts without Stripe Dashboard access requiring no user authentication in production. It does not establish authentication for other account types or a live refund or dispute outcome. [SaaS raw lines 76–89.](../../raw/stripe-connect-saas-tasks-refunds-disputes-2026-11-07.md#L76-L89)

See [[source-stripe-connect-charges#Refunds and disputes|refund and dispute behavior by charge type]] and [[source-stripe-connect-accounts-v2-connected-account-configuration#November 2026 Connect direct charge fee payer behavior|the fee-payer matrix]].

### Transfer reversal timing and destination workflows

Listen for `charge.dispute.created`. The guide says a platform accepting the dispute can reverse the transfer immediately. When challenging, wait for the outcome and reverse only on a loss. If the platform already reversed and then wins, insufficient platform funds or cross-border restrictions can prevent paying the connected account back. In a separate failure path, if Stripe bears connected-account negative balances, insufficient connected available funds can block reversal. Retry when funds become sufficient. External debit of a negative connected balance has its own `debit_negative_balances=true` condition (raw lines 47–63).

For a destination charge with a Transfer, either use the lost-dispute workflow at closure or the pair that reverses on withdrawal and returns funds after winning and reinstatement. The guide warns that combining these approaches can reverse the same Transfer twice. An inquiry does not trigger the withdrawal workflow because Stripe has not withdrawn funds. The reinstatement transfer is still subject to the repayment limits. Embedded dispute-management components and Smart Disputes are separate routes. The capture gives no observed dispute or reversal result (raw lines 65–95).

- [[source-stripe-api-account-sessions-object#November 2026 embedded disputes for an individual payment]] — Embedded per-payment dispute scope, Account Session permission and evidence context.

- [[source-stripe-api-account-sessions-object#November 2026 Connect embedded disputes list]] — Embedded account disputes list, direct and indirect charge scope and permissions.

- [[source-stripe-connect-supported-embedded-components-payment-details#November 2026 Connect embedded payment details]] — Connect Payment Details overlay, Account Session scope and payment actions.

## Related Pages

- [[source-stripe-connect-charges#Refunds and disputes]] — Charge-specific debits and refunds.
- [[stripe-connect-transfers#Transfer Reversals]] — Transfer reversal operation and scopes.
- [[source-stripe-connect-accounts-v2-connected-account-configuration#Fees and losses]] — Separate responsibility configuration.

## Raw Sources

- [[raw/stripe-connect-saas-tasks-refunds-disputes-2026-12-29|December 29, 2026 · Handle refunds and disputes]]

- [[raw/stripe-connect-disputes-2026-12-29|December 29, 2026 · Disputes on Connect platforms]]

- [[raw/stripe-connect-disputes-2026-11-07|Disputes on Connect platforms, captured 2026-11-07]]
- [[raw/stripe-connect-saas-tasks-refunds-disputes-2026-11-07|November 7, 2026 Connect SaaS direct-charge refunds and disputes]]
