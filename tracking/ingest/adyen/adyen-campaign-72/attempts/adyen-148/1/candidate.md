---
title: "Grant lifecycle-related events | Adyen Capital"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/capital/webhook-types/capital-webhooks"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/capital/webhook-types/capital-webhooks/2026-12-27.md"
  - "adyen/docs/capital/webhook-types/capital-webhooks/2026-09-15.md"
tags: [adyen, capital, webhooks, grants, lifecycle]
---

## Overview

Adyen Capital maps dynamic and static offers and grant lifecycle events to server webhooks for business loans and merchant cash advances. The guide provides test examples for selected events and identifies separate fund-transfer notifications for payout (2026-12-27, lines 21–49, 51–159, 425–471).

## Key takeaways

Both offer types require acceptance before expiry. Estimated days describe loan repayment or advance fulfillment. For advances, never display maximumDays on either offer or the static offer’s 30-day repayment threshold, even though the webhook includes them. Static basisPoints describe daily deductions from net captured volume (lines 53–63, 103–114).

User selection through components or API triggers grants.created with Requested. Grant, offer, grant account, account holder and payout balance account have distinct identifiers (lines 161–199, 387–421).

During Reviewing, collect and submit additional business data when Adyen requires it. Users must accept product-specific terms for each configured grant. Only merchant cash advance pilot platforms receive the SignTermsOfService action. Other platforms must use GET /legalEntities/{id}/termsOfServiceStatus to identify the required type (lines 201–219, 258–319).

Approved precedes payout. Pending awaits outstanding user actions, balance-account booking and any applicable cooldown. Active follows payout. Renewal eligibility leaves the grant Active. Repaid follows the last payment and corresponding transfer booking, with zero fee, principal and total (lines 336–343, 376–391, 425–439, 473–483, 524–536).

> [!info] Documentation changes
> The 2026-09-15 guide described both offer types as loan and presented maximum repayment days and the static 30-day minimum without a product distinction (lines 51–61, 101–112). The 2026-12-27 guide covers loan and cashAdvance, prohibits displaying those loan-only fields for advances despite their presence, distinguishes fulfillment from repayment and specifies net captured volume for static daily deductions (lines 53–63, 103–114, 435–439). Both December offer samples still show loans (lines 72–90, 124–150). September described additional KYC during Reviewing and signing as an example after approval (lines 199–210, 231–239, 289–296). December aligns the KYC action description with the existing status.actions array, adds pilot-only signing notifications during review and a GET alternative for other platforms, and requires acceptance after approval only if still outstanding for that grant (lines 201–219, 241–248, 258–272, 314–334, 376–383). Payout, renewal eligibility and final transfer booking retain their distinct roles. The heading changed from Grant repaid to Grant paid in full while the status remains Repaid (2026-09-15, lines 338–352, 386–396, 437–449 | 2026-12-27, lines 425–439, 473–483, 524–536).

## Related

- [[adyen]] · [[adyen-capital]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen Capital reference maps offer and grant-lifecycle events to Capital webhooks and sample payloads. It identifies account holder, dynamic/static offer, grant, grant account and balance account at different grains, and points to separate fund-transfer webhooks for money movement. It is a schema/event guide, not evidence that an event was delivered for a real user, grant funds were booked, a bank received money or a debt was finally settled. See [[adyen]], [[adyen-capital]], and [[adyen-webhooks]].

### Key takeaways · 2026-09-15

- The event list spans dynamic/static offers, requested, assessed, reviewing, approved, rejected, canceled, pending, failed, active, renewal-eligible, repaid, revoked and written-off stages; detailed samples are given only for some of them. Do not infer an undocumented payload or event type for the unsampled stages (raw lines 19–47).
- Dynamic offer creation uses `balancePlatform.capital.dynamicOffer.created` and includes account-holder/offer IDs, minor-unit minimum/maximum, terms and validity dates. Static offer creation uses `balancePlatform.balanceAccountHolder.capitalOffer.created` and adds fixed amount, fee, basis-point repayment and 30-day threshold fields. An offer-created event is not a grant request or approval (raw lines 49–157).
- Offer selection through component or API creates a `balancePlatform.grants.created` grant with `Requested`; `grantOfferId` identifies the selected offer, `counterparty.accountHolderId` identifies the user, and `grantAccountId` is distinct from grant `id` and, later, `counterparty.balanceAccountId`. Reviewing/Approved/Pending/Active/Repaid use `balancePlatform.grants.updated` with stage-specific `status.code` (raw lines 159–383, 437–480). The sample zero balances at Requested/Reviewing/Approved/Pending are test examples, not an account ledger.
- Reviewing can require additional business data at a typical EUR 25,000 exposure threshold and shows an unresolved `AnaCreditCapabilityRule` action. Approved follows secondary review but is before payout. Pending still awaits required actions, grant transaction booking and any security cooldown; the page then points to separate fund-transfer webhooks at disbursement. Active is described after disbursement with principal plus fee total, but a grant-status event alone should be reconciled to the corresponding transfer/booking evidence rather than treated as a beneficiary-bank receipt (raw lines 199–383).
- Renewal eligibility is an `Active` grant update with `renewal.eligible` and minimum amount, not a new grant automatically funded (raw lines 386–435). Repaid is described after the last repayment and corresponding transfer booking, with zero fee/principal/total in the grant event; test sample values do not prove final debt state for a named grant (raw lines 437–480). The sample renewal minimum (9,440,625 minor units) exceeds the example active principal (629,375), so treat sample numbers as illustrative rather than a reusable threshold (raw lines 368–377, 412–427).

### Detail locators · 2026-09-15

- Event inventory and offer identifiers/amounts: raw lines 19–157.
- Requested/Reviewing/Approved grant status and identifiers: raw lines 159–287.
- Pending/Active and separate disbursement transfer route: raw lines 289–384.
- Renewal and Repaid semantics/samples: raw lines 386–480.

### Related · 2026-09-15

- [[adyen-capital]]
- [[source-adyen-docs-capital-grant-lifecycle-and-status]]
- [[source-adyen-docs-capital-webhook-types-fund-transfers-webhooks]]

## Raw Sources

- [[raw/adyen/docs/capital/webhook-types/capital-webhooks/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/capital/webhook-types/capital-webhooks/2026-09-15|Pinned Adyen Capital grant lifecycle webhooks]]
