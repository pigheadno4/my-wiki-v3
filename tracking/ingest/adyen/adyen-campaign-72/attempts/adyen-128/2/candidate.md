---
title: "Capital grant lifecycle and status | Adyen"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/capital/grant-lifecycle-and-status"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/capital/grant-lifecycle-and-status/2026-12-27.md"
  - "adyen/docs/capital/grant-lifecycle-and-status/2026-09-15.md"
tags: [adyen, capital, grants, lifecycle, statuses, webhooks]
---

## Overview

The 2026-12-27 Adyen Capital guide separates grant initiation from management. Platforms can monitor status.code through the Capital API or listen to Capital webhooks. Initiation triggers only Capital webhooks and involves no transfers or transactions. Management also triggers transfer and transaction webhooks. Automatic activation of approved grants starts the transfer process. Active indicates Adyen has paid out the grant (lines 19–30, 55).

## Key takeaways

Offer acceptance leads to secondary review. When Adyen requires business information, the user must submit it before offer expiry. The typical EUR 25,000 threshold concerns total exposure. Users can withdraw during initiation until Pending (lines 40–45).

Pending indicates Adyen approval and awaits required user actions, booking to the user's balance account and any security cooldown. Users must accept the grant terms. Although Reviewing lists SignTermsOfService, Pending limits that action to platforms in the merchant cash advance pilot. The 72-hour wait illustrates a bank account change (lines 41–42, 51–53).

After Failed, users can request another grant if their offer remains valid. Repaid also applies to the prior grant on renewal. Revocation depends on regional rules and timing. Failed and Revoked leave future eligibility unaffected. Written Off prevents qualification for a period determined by Adyen's risk appetite (lines 54–58).

> [!warning] Contradiction
> Conflict between the 2026-09-15 and 2026-12-27 definitions of Pending affects how platforms interpret approval and cancellation. Both captures associate offer acceptance with Reviewing (2026-09-15 line 41 and 2026-12-27 line 41). On 2026-09-15, Pending also indicated user acceptance. Cancelled tied entry into Pending to booking, while Pending still awaited booking (lines 44, 50–52). On 2026-12-27, Pending indicates Adyen approval, withdrawal ends at Pending and booking remains a condition for leaving Pending (lines 45, 51–53). The earlier booking conflict no longer appears. Both captures retain the two monitoring routes, stage-specific webhooks, automatic activation and the bank-change cooldown example (2026-09-15 lines 19–30, 52 and 2026-12-27 lines 19–30, 53).
> 
> The 2026-09-15 guide tied the information deadline to higher grant requests and called for signing terms under Pending (lines 41, 52). The 2026-12-27 guide applies the deadline when Adyen requires information, retains the typical total-exposure threshold and lists SignTermsOfService under Reviewing, with a pilot-only qualification under Pending (lines 41–42, 51–53).
> 
> Compared with 2026-09-15 lines 53–57, the 2026-12-27 guide adds that a new grant request from the legal entity while a previous grant is not yet active can cause Failed. A user with a still-valid offer can request another grant after failure (line 54). December also distinguishes business loans from merchant cash advances in settlement, revocation and write-off, and identifies renewal as another route to Repaid for the prior grant (lines 56–58).

## Related

- [[adyen]] · [[adyen-capital]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] Capital status reference, captured 2026-09-15, separates **grant initiation** from **grant management** and defines status meanings. A platform can inspect a grant's `status.code` through the Capital API or subscribe to Capital webhooks; grant management also produces transfer and transaction webhook types. The page defines status semantics, not the observed state of any particular grant. See [[adyen-capital]].

### Key takeaways · 2026-09-15

- Grant initiation prepares a requested offer while the user applies. Its status updates trigger Capital webhooks only, with **no transfers or transactions** during that stage. Grant management concerns funds disbursed to the user and can trigger Capital, transfer and transaction webhooks. An `Approved` grant is automatically activated by background processing that initiates disbursement, but approval alone is not proof of a booked transfer or beneficiary receipt. [Raw: lines 19–32]
- Initiation statuses are `Requested` (formal request submitted), `Reviewing` (offer accepted and secondary Adyen review), `Approved` (Adyen final approval), `Rejected` (declined) and `Cancelled` (user withdrew the request). In `Reviewing`, changed finances/eligibility may require more business information; the page cites a typical EUR 25,000 total-exposure threshold and says required information for a higher grant must arrive before offer expiry. Do not treat offer acceptance or a typical threshold as guaranteed approval. [Raw: lines 36–44]
- The page describes `Pending` as an accepted offer awaiting required user actions, booking of the grant transaction to the user's balance account, and any security cooldown; signing Terms of Service is called out. A changed bank account has a **72-hour cooldown example**, not a universal timing promise. The `Cancelled` row says cancellation is possible until the grant transaction is booked and transitions to `Pending`, whereas the `Pending` row says the grant remains pending until booking. That booking/status boundary is inconsistent within this captured page; verify the observed API/webhook state and current provider guidance before using it as a transition rule. [Raw: lines 44, 46–52]
- `Failed` means unsuccessful disbursement, including missed required actions before offer expiry or technical/administrative issues; the page says it does not affect future eligibility. `Active` means Adyen says the grant has been disbursed to the user. `Repaid` means repayment obligations were met. `Revoked` is a user-requested, region-rule-dependent legal revocation within a specified post-acceptance window, with principal paid off and fees waived; the page says future eligibility is unaffected. `Written Off` denotes a low-likelihood-of-recovery classification and a period of ineligibility based on risk appetite. These are provider status definitions, not legal advice, current eligibility or evidence of a specific user's final financing/debt outcome or bank receipt. [Raw: lines 53–57]

### Detail locators · 2026-09-15

- API/webhook observation route and initiation versus management event classes: raw lines 19–34.
- Initiation status table, secondary review, information threshold/expiry and cancellation: raw lines 36–44.
- Management status table, Terms of Service/cooldown, failure, disbursement, repayment, revocation and write-off: raw lines 46–57.
- Related webhook and reconciliation guides: raw lines 59–62.

### Related · 2026-09-15

- [[adyen-capital]] — Capital product and financing evidence boundary
- [Capital webhook types](https://docs.adyen.com/capital/webhook-types) — linked event structures
- [Capital reporting and reconciliation](https://docs.adyen.com/capital/reporting-and-reconciliation) — linked booked-repayment evidence
- [Collect user data](https://docs.adyen.com/capital/collect-user-data) — linked secondary-review information route

## Raw Sources

- [[raw/adyen/docs/capital/grant-lifecycle-and-status/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/capital/grant-lifecycle-and-status/2026-09-15|Adyen Capital grant lifecycle and status — collected 2026-09-15]]
