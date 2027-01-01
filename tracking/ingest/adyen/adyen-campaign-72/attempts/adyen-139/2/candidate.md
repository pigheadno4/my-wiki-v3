---
title: "Adyen Capital grant renewal"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/capital/renew-grant"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/capital/renew-grant/2026-12-27.md"
  - "adyen/docs/capital/renew-grant/2026-09-15.md"
tags: [adyen, capital, platforms, grant-renewal, financing]
---

## Overview

The 2026-12-27 Adyen Capital guide covers renewing an eligible, partially repaid business loan or partially fulfilled merchant cash advance. After acceptance and approval, Adyen pays out the full subsequent grant, reserves the prior loan’s outstanding principal or the prior advance’s remaining amount and marks the prior grant Repaid (lines 19–25, 193–195).

## Key takeaways

The platform needs a Capital-enabled Adyen for Platforms integration, a Balance Platform API key with Capital Configuration and Grant Initiation roles, and Capital, Transfer and Transaction webhook subscriptions. Check the user’s getGrantOffers and receiveGrants capabilities, follow Capital compliance guidance and review renewal eligibility. Only one disbursement per grant is allowed (lines 33–43).

Read renewal.eligible=true, renewal.minimumAmount and the prior grant’s id from balancePlatform.grants.updated or GET /grants. Present dynamic or static offers meeting that minimum and at least 150% of outstanding loan principal or remaining advance amount. Offers are recalculated weekly and expire after seven days (lines 55–63, 106–111).

For POST /grants, supply the Adyen-provided grantAccountId. Set grantOfferId to the selected static offer’s id, including the id returned when creating a static offer from a dynamic offer. Set renewsGrantId to the eligible prior grant’s id. The response’s id identifies the subsequent grant (lines 117–125, 154–181).

Selection blocks receiveGrants until renewed acceptance. Await configuration by webhook before obtaining acceptance for each loan or advance. Track transfer, payout and subsequent payment in full separately (lines 185–207, 521–553).

> [!warning] Contradiction
> Conflict in the order of configuration and consent. The 2026-09-15 guide placed renewed Terms of Service before configuration (lines 52–56, 116–129). The 2026-12-27 guide permits acceptance only after configuration because Adyen determines the required terms type then. Offer selection still blocks receiveGrants until renewed acceptance. December explicitly requires acceptance and approval before payout (lines 49–53, 185–195). September described a limited pilot and directed platforms to request access (2026-09-15 lines 19–24). December omits that notice without establishing general availability (2026-12-27 lines 17–27, 33–43).
> 
> September applied the 150% minimum to the prior grant’s outstanding balance and described reserving outstanding principal (2026-09-15 lines 24, 109–114). December specifies outstanding loan principal or remaining advance amount for both the minimum calculation and reservation, then assigns Repaid status to the prior grant (2026-12-27 lines 21–25, 110–111). Underwriting still determines the fee and maximum amount. December distinguishes the daily loan repayment percentage from the daily earnings deduction for advances (2026-09-15 line 120, 2026-12-27 line 191).
> 
> December clarifies that grantOfferId takes the selected static offer’s id, including one returned when creating a static offer from a dynamic offer. Both guides use the eligible prior grant’s id as renewsGrantId. December adds that omitting transferInstrumentId leaves funds in the balance account. Both retain the primary balance account default when balanceAccountId is omitted (2026-09-15 lines 60–66, 133–137, 166–171, 2026-12-27 lines 57–63, 121–125, 154–159).
> 
> Both guides retain one disbursement per grant, weekly offer recalculation, seven-day expiry, asynchronous configuration and distinct transfer and payout events (2026-09-15 lines 44, 111, 197–209, 2026-12-27 lines 41, 110, 185, 203–207). The final example still concerns the subsequent grant, despite the caption changing from Grant repaid to Grant paid in full (2026-09-15 lines 523–555, 2026-12-27 lines 521–553).

## Related

- [[adyen]] · [[adyen-capital]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen Capital guide describes a **limited-availability pilot** for configuring a subsequent grant while a prior grant is partially repaid. Subject to separate renewal eligibility and offer conditions, Adyen says it disburses the full subsequent grant amount and reserves the prior grant's outstanding principal for repayment. The prior and subsequent grants remain distinct. This is a documented flow, not evidence that a particular user qualifies, that principal was settled, or that new funds were paid out.

### Key takeaways · 2026-09-15

- Pilot access requires contacting Adyen. Prerequisites include an Adyen for Platforms integration supporting Capital, Balance Platform API credentials with Capital Configuration and Grant Initiation roles, user `getGrantOffers` and `receiveGrants` capabilities, Capital/Transfer/Transaction webhooks, and Capital compliance and renewal-eligibility review. The page says only **one disbursement per grant** is supported at this snapshot.
- Observe the prior grant's `balancePlatform.grants.updated` webhook or GET `/grants` for `renewal.eligible=true`, `renewal.minimumAmount`, and the prior-grant `id`. The page also points to separate eligibility requirements. These signals do not themselves supply a selected valid offer or prove that the user can receive new funds.
- For the account holder, obtain dynamic or static financing offers and present offers meeting the webhook's `renewal.minimumAmount`. The guide separately says a renewal offer must be at least **150% of the prior grant's outstanding balance**; available offers are recalculated weekly and expire after seven days. Do not treat a previously viewed offer as still valid. After selection, `receiveGrants` is disallowed until the user accepts **new** Terms of Service. Underwriting can change repayment percentage, fee, maximum amount and terms from the prior grant.
- Configure the subsequent grant by POST `/grants` with the selected `grantOfferId`, Adyen-provided `grantAccountId`, and `renewsGrantId` identifying the prior grant. The guide shows a recipient balance account or transfer instrument; omitted `counterparty.balanceAccountId` pays to the account holder's primary balance account according to its parameter table. A `Requested` API response is asynchronous acknowledgment, **not** final grant configuration or payout; wait for relevant webhook evidence.
- Track `balancePlatform.grants.created` for configuration, transfer-created/updated events for received, authorised and booked transfer stages, and `balancePlatform.transaction.created` for the described payout to a balance account or payment instrument. A later `balancePlatform.grants.updated` can report full repayment, reconfiguration or write-off. These are distinct observations; a booked transfer or sample transaction is not bank-receipt proof, and the page does not show a separate accounting record that the prior principal was actually repaid from reserved funds.
- The JSON snippets are **test examples**, not a single internally consistent live trace. The eligibility sample has `renewal.minimumAmount.value=9440625` while the illustrated transfer amount is `1850000`; grant-event outer and nested IDs also differ in ways that should not be normalized into a guaranteed join. Use actual grant, transfer, transaction, status and amount records for a real case.

### Detail locators · 2026-09-15

- Opening, `## Requirements`, and `## How it works`: pilot, prior/subsequent distinction, principal reservation, roles/capabilities/webhooks, one-disbursement limit and sequence.
- `## 1. Get a notification of grant eligibility for grant renewal`: eligibility flag, minimum amount, prior-grant ID, GET alternative and test example.
- `## 2. Get financing offers` and `## 3. Present the user with the new Terms of Service`: 150% rule, weekly recalculation, seven-day expiry, offer presentation and renewed consent.
- `## 4. Configure a subsequent grant`: POST identifiers/counterparty, `Requested` response and asynchronous final-result warning.
- `## 5. Get updates` and its five tabs: configured grant, received/authorised/booked transfer, payout transaction and subsequent-grant repayment examples.

### Related · 2026-09-15

- [[adyen-capital]] — main Capital concept.
- [[source-adyen-docs-capital-grant-lifecycle-and-status]] — grant-status reference.
- [[adyen-platforms]] — platform/account-holder context.
- [[adyen]] — provider profile.

## Raw Sources

- [[raw/adyen/docs/capital/renew-grant/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/capital/renew-grant/2026-09-15|Adyen Capital renew-a-grant guide (fetched 2026-09-15)]]
