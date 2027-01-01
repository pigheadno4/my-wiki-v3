---
title: "Stripe — How Capital Affects Connect Integrations"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/capital/connect-integration"
raw_files:
  - "stripe-capital-connect-integration-2026-12-29.md"
  - "stripe-capital-connect-integration-2026-11-07.md"
tags: [stripe, capital, connect, payouts, financing, reconciliation]
---

## December 29, 2026 · How Capital affects your Connect integration

Connect platforms that calculate or trigger payouts themselves should consult Stripe’s Withholding and manual payouts guidance. When Stripe disburses Capital financing, the separate financing balance is unavailable for platform-initiated payouts.

- Stripe records the financing credit and independent Capital payout separately, potentially at different times. Direct partner disbursements bypass the connected account’s Stripe balance and payout activity.
- Stripe withholds from eligible direct charges including application fees, the amount transferred for destination charges regardless of `on_behalf_of`, or each eligible transfer for separate charges and transfers.

On November 7, 2026, Stripe identified custom payout logic as a reason to review the guide and directed custom reporting users to reconciliation guidance (lines 13–15, 142). On December 29, 2026, it added a direct link to Withholding and manual payouts for platforms that calculate or trigger payouts themselves (line 142). The financing balance restriction and withholding bases were unchanged in both captures (lines 110–112, 118–122).

Evidence — [[raw/stripe-capital-connect-integration-2026-12-29|How Capital affects your Connect integration, December 29]] · Connected accounts receive the financing funds, lines 92–112. Connected accounts pay the financing, lines 116–122 and 140–142.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Dashboard and offer delivery

The November 7, 2026 [[stripe|Stripe]] guide describes how [[stripe-capital|Capital]] affects Connect accounts. Stripe hosts discovery, application, reporting and servicing in the full Stripe Dashboard and Express Dashboard. For connected accounts without a hosted Dashboard, the platform first sets up Capital, then uses an embedded component or Stripe-hosted flow (raw lines 9–46).

With Stripe-managed offer email, Stripe sends the message. A platform managing its own offer emails handles `capital.financing_offer.created`, verifies the webhook signature, sends the notice and marks the offer delivered. This applies to embedded components with Custom email management and the custom API integration. After application submission, Stripe decides the application, can request more information directly, and says review can take up to 30 days (raw lines 48–80).

## Capital requirements and account capabilities

Starting or restarting an application requests or resets `loans` or `cash_advances` according to product and jurisdiction. Capital-specific requirements can make an account appear restricted without disabling payments or payouts. Use `charges_enabled` and `payouts_enabled` for those capabilities. Stripe collects the Capital-only requirements directly (raw lines 82–86).

When the platform manages Account or Person information, monitor `account.updated` and `person.updated` for application-time changes and reconcile with its system of record. Account edits such as changes to TIN can separately trigger requirements affecting other capabilities. Continue handling those through the ordinary Connect integration (raw line 88).

## Financing balance and payout records

When **Stripe disburses**, it first creates a positive connected-account balance transaction with both `type` and `reporting_category` set to `financing_payout`. The separate financing source balance is unavailable to platform-initiated payouts. Stripe then initiates an independent Capital payout. The financing credit and bank payout are distinct records and can have different timing. When a **partner disburses directly**, the amount does not appear in the connected account's Stripe balance or payout activity (raw lines 90–112).

## Withholding and servicing

| Connect charge type | Withholding base documented by Stripe |
| --- | --- |
| Direct charges | The connected account's eligible charge amount, including the application fee. |
| Destination charges | The amount transferred to the connected account, regardless of whether `on_behalf_of` is set. |
| Separate charges and transfers | Each eligible transfer to the connected account. |

The guide separately describes manual payments and possible bank debits for periodic shortfalls. Use the dedicated reconciliation guide for transaction types and reversal rules. Stripe services financing until fully repaid. In the Express Dashboard flow, disabling Capital leaves existing offers available until expiration and existing financing active through completion (raw lines 114–158).

## Related Pages

- [[stripe-capital#Disbursement and servicing]] — platform disbursement and servicing routes.
- [[source-stripe-capital-api-integration]] — custom platform email, Account Links and report access.
- [[source-stripe-api-capital-financing-offers-mark-delivered]] — delivery acknowledgment.
- [[stripe-connect-transfers#Transfers]] — Connect transfers.
- [[stripe-payouts#Supported Bank Account Types]] — payout and approved direct financing destination scope.
- [Capital reporting and reconciliation](https://docs.stripe.com/capital/reporting-and-reconciliation.md) — separate reconciliation instructions.

- [[raw/stripe-capital-reporting-and-reconciliation-2026-11-07]] — Capital reporting and reconciliation navigation.

## Raw Sources

- [[raw/stripe-capital-connect-integration-2026-12-29|December 29, 2026 · How Capital affects your Connect integration]]

- [[raw/stripe-capital-connect-integration-2026-11-07|Stripe — How Capital Affects Connect Integrations, captured November 7, 2026]]
