---
title: "Connect Risk Management Best Practices"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/risk-management/best-practices"
raw_files:
  - "stripe-connect-risk-management-best-practices-2026-11-07.md"
tags: [stripe, connect, risk, webhooks, negative-balances]
---

## November 2026 Connect risk management practices

The November 7, 2026 [[stripe|Stripe]] guide advises new platforms to leave connected-account negative-balance liability with Stripe. For either liability model, it describes using Radar, responding to Connect webhooks, resolving failed verification through the applicable onboarding flow, and monitoring restricted or soon-to-be restricted accounts in the Dashboard. [Raw lines 11–29](../../raw/stripe-connect-risk-management-best-practices-2026-11-07.md#L11-L29) and [53–59.](../../raw/stripe-connect-risk-management-best-practices-2026-11-07.md#L53-L59)

### Rejection notifications and sanctions review

The guide says Stripe rejections emit only the v1 `account.updated` event, including for Accounts v2 users. Inspect the v1 Account in the event or retrieve the Account directly. Stripe also notifies platform Admins and Risk Analysts by email in this flow. [Raw lines 31–51.](../../raw/stripe-connect-risk-management-best-practices-2026-11-07.md#L31-L51)

| Account property | Guide’s use |
| --- | --- |
| `requirements.disabled_reason` | Rejection categories include `rejected.fraud`, `rejected.listed`, `rejected.terms_of_service`, `rejected.incomplete_verification` and `rejected.other`. |
| `requirements.errors` | Entries contain `code`, `reason` and `requirement`. For prohibited or restricted businesses, `reason` contains the category. |
| `requirements.currently_due` | An unacceptable-credit-risk rejection includes `interv_*.rejection_appeal.challenge`. |

For a possible sanctions concern, the guide describes Stripe emailing the platform for additional information and pausing the connected account’s payouts until the review clears. [Raw lines 35–51](../../raw/stripe-connect-risk-management-best-practices-2026-11-07.md#L35-L51) and [61–67.](../../raw/stripe-connect-risk-management-best-practices-2026-11-07.md#L61-L67)

### Platform-liable accounts

The platform-liable guidance adds merchant screening, alerting and interventions, staffed risk operations, and defenses against account takeover such as two-factor authentication and anomalous-login monitoring. It describes dispute activity above 0.75% as generally excessive for monitoring. For riskier accounts, defer manual payouts via payout creation logic or extend the automatic schedule per account. The guide also discusses refunds, transfer reversals and adding funds to cover negative balances. [Raw lines 69–141.](../../raw/stripe-connect-risk-management-best-practices-2026-11-07.md#L69-L141)

Automatic external-account debit is described for eligible connected accounts in Australia, Canada, Europe (SEPA, including the UK), New Zealand and the US. New Zealand requires Stripe to collect updated information when requirements come due or change, including for Standard and Express accounts. The guide says automatic debit defaults to false when the platform is responsible for that information, including for Custom accounts. It lists `settings.payouts.debit_negative_balances` and the Dashboard control. [Raw lines 143–151.](../../raw/stripe-connect-risk-management-best-practices-2026-11-07.md#L143-L151)

The guide’s intervention sequence includes pausing payouts, pausing payments, rejecting an account and closing or deleting as a last resort. In that summary, it calls rejection permanent and describes pausing payouts. The guide provides no actual intervention result. [Raw lines 153–173.](../../raw/stripe-connect-risk-management-best-practices-2026-11-07.md#L153-L173)

The separate November [[source-stripe-api-account-reject#Parameters and payout ambiguity|v1 Reject reference]] documents `payouts_action`, with `pause` as the default and `none` to leave payouts enabled. Its sample omits the parameter and shows payouts enabled, while its Returns prose says success disables payouts. That discrepancy remains unresolved. The separate [[source-stripe-api-account-unreject#Restoration and failure outcomes|v1 Unreject reference]] applies to accounts previously rejected by the calling platform and leaves independently imposed pauses in effect. Those API references provide no observed Dashboard reversal. [Reject request raw lines 11–18](../../raw/stripe-api-account-reject-2026-11-07.md#L11-L18), [sample line 85](../../raw/stripe-api-account-reject-2026-11-07.md#L85), [parameter and Returns lines 186–210](../../raw/stripe-api-account-reject-2026-11-07.md#L186-L210) and [Unreject raw lines 5–11.](../../raw/stripe-api-account-unreject-2026-11-07.md#L5-L11)

## Related Pages

- [[stripe-accounts-v2#Requirements and events|Accounts v2 requirements and events]]
- [[source-stripe-connect-risk-management#November 2026 Connect risk management options|Connect liability models]]
- [[source-stripe-connect-account-balances#Loss responsibility and external debit|Connected-account balances and external debits]]
- [[source-stripe-api-account-reject#Parameters and payout ambiguity|Account Reject API and payout scope]]
- [[source-stripe-api-account-unreject#Restoration and failure outcomes|Account Unreject API and restoration scope]]

## Raw Sources

- [[raw/stripe-connect-risk-management-best-practices-2026-11-07|November 7, 2026 Connect risk management best practices capture]]
