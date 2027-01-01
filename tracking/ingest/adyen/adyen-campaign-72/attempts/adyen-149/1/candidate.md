---
title: "Capital fund transfer-related webhooks | Adyen"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/capital/webhook-types/fund-transfers-webhooks"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/capital/webhook-types/fund-transfers-webhooks/2026-12-27.md"
  - "adyen/docs/capital/webhook-types/fund-transfers-webhooks/2026-09-15.md"
tags: [adyen, capital, webhooks, transfers, transactions, disbursements, repayments]
---

## Overview

The 2026-12-27 Adyen Capital guide illustrates grant disbursements, automatic daily deductions and manual transfers for loan repayment or partial or full buy-back of remaining future sales under a merchant cash advance. Examples focus on successful transfers. Adyen returns a transfer if it declines the buy-back request or the transfer does not match the request. Only Transfer webhooks report these returns, so monitoring Capital webhooks alone misses them (lines 19–34).

## Key takeaways

After grant configuration and completion of the user's required actions, Adyen initiates an incoming grant transfer. Automatic daily deductions are outgoing repayment transfers. Both use the grant ID as reference. The guide describes transfer creation at received, then updates for authorization and booking (lines 36–44, 106–114, 190–198, 291–300, 361–370, 445–454).

Manual transfers first enter Adyen's internal Capital collection account as capitalFundsCollection. The reference and description identify that account. Booking this leg alone does not complete payment. After processing, an outgoing transfer follows the daily deduction stages to complete the payment on the grant (lines 546–556, 617–627, 702–712).

For recorded balance-account grant payouts, manual loan repayments and merchant cash advance buy-back transfers, Adyen describes a separate balancePlatform.transaction.created webhook with transfer and grant IDs. This record alone establishes neither external bank receipt nor full discharge of the grant (lines 804–838).

> [!warning] Contradiction
> Conflict within both captures persists. Authorization prose uses authorized while JSON uses authorised, and the booked deduction prose names balancePlatform.transfer.updated while the envelope says balancePlatform.transfer.created (2026-09-15 lines 112–123, 368–379, 445–452, 538, 625–636 and 2026-12-27 lines 114–125, 370–381, 447–454, 540, 627–638). The grant transaction example still shows a negative amount against an incoming credit and a 2023 booking date alongside a 2025 value date (2026-09-15 lines 207–234, 806–832 and 2026-12-27 lines 209–236, 808–834). Neither capture establishes universal parsing, sign or timing rules from these examples. On 2026-09-15 the guide described scheduled and unscheduled repayments and referred generally to recorded repayments (lines 17–32, 289–298, 544–554, 802–804). On 2026-12-27 it calls these flows automatic daily deductions and manual transfers, distinguishes manual loan repayments from merchant cash advance buy-backs, and adds the Transfer-only return reporting rule for declined or unmatched buy-backs (lines 19–34, 291–300, 546–556, 804–806). The outgoing repayment and two-leg collection flow remain. The revised transaction paragraph explicitly names manual repayments and buy-backs alongside balance-account grant payouts. It does not settle whether automatic deductions also trigger that webhook.

## Related

- [[adyen]] · [[adyen-capital]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] Capital page, captured 2026-09-15, illustrates balance-platform **transfer** events for grant disbursement and scheduled/unscheduled repayment, then a separate **transaction.created** event for recorded fund movement. Examples focus on successfully processed cases; the page directs readers to the Transfer webhook `status` reference for other outcomes. The samples show event structure and joins, not any live grant, final debt balance or bank receipt. See [[adyen-capital]].

### Key takeaways · 2026-09-15

- Grant disbursement transfer events use `category=grants`, `type=grant`, **incoming** direction and a `reference` holding the related grant ID. The illustrated sequence is `balancePlatform.transfer.created` at `received`, then `balancePlatform.transfer.updated` at authorised/booked stages. A `received` or authorised transfer is not a booked credit; a booked transfer is a balance-platform accounting state, not proof of an external beneficiary bank deposit. [Raw: lines 34–42, 104–112, 188–196]
- Scheduled repayment transfer events use `category=grants`, `type=repayment`, **outgoing** direction and grant-ID `reference`. The guide shows received, authorised and booked stages, with example balance mutations moving from received through reserved to a negative booked balance change. The `description` prose shows grant/account/date material, but its JSON samples mask the date differently; use IDs and actual event fields rather than parsing the prose example as a guaranteed format. [Raw: lines 289–298, 359–368, 443–536]
- Unscheduled repayment has **two legs**: an incoming `capitalFundsCollection` transfer associated with Adyen's internal Capital collection account, then an outgoing `repayment` transfer that follows the scheduled repayment flow. The collection leg's `reference` is an internal Capital collection ID, not the grant ID; match the later repayment leg separately. The captured page illustrates received, authorised and booked stages for the collection leg. A booked collection leg alone is not final repayment of the grant. [Raw: lines 544–554, 615–625, 700–710]
- Once a grant disbursement or repayment transfer is recorded, the page describes a distinct `balancePlatform.transaction.created` carrying its own transaction `id`, `transferId`, grant `reference`, balance account, amount and booking/value dates. Use the transfer ID and grant ID to relate transaction and transfer events; the transaction is a booking-level record, not a grant-balance/status check or bank-receipt confirmation. [Raw: lines 802–836]
- **Sample conflicts:** the authorised-stage prose spells `authorized` while JSON status values spell `authorised`; scheduled-repayment booked prose says `transfer.updated` but its JSON envelope says `transfer.created`; the sample labelled a grant-disbursement transaction shows a **negative** amount on the balance account although the grant transfer is marked incoming, and its booking date is 2023 while its value date is 2025. Do not derive a universal status spelling, event type, disbursement sign or chronology from those conflicting examples; consult the current API schema and actual events. [Raw: lines 106–123, 359–379, 443–463, 538–540, 804–836]

### Detail locators · 2026-09-15

- Event list and successful-example limitation: raw lines 15–32.
- Grant disbursement transfer received/authorised/booked stages and IDs: raw lines 34–287.
- Scheduled repayment transfer stages, sign mutations and example-description conflict: raw lines 289–542.
- Unscheduled collection leg and its distinct reference: raw lines 544–800.
- Separate transaction event and conflicting illustrative amount/dates: raw lines 802–836.

### Related · 2026-09-15

- [[adyen-capital]] — Capital grant/repayment context
- [[adyen-reporting]] — booking and reconciliation evidence boundary
- [Webhook structures and types for Capital](https://docs.adyen.com/capital/webhook-types) — broader event reference
- [Grant lifecycle and status](https://docs.adyen.com/capital/grant-lifecycle-and-status) — grant-state meanings
- [Capital reporting and reconciliation](https://docs.adyen.com/capital/reporting-and-reconciliation) — report/ID joins

## Raw Sources

- [[raw/adyen/docs/capital/webhook-types/fund-transfers-webhooks/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/capital/webhook-types/fund-transfers-webhooks/2026-09-15|Adyen Capital fund transfer-related webhooks — collected 2026-09-15]]
