---
title: "Adyen Payout Service: Getting paid"
type: source
date_ingested: 2026-10-21
original_format: webpage
canonical_url: "https://docs.adyen.com/payouts/payout-service/getting-paid"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payouts/payout-service/getting-paid/2026-12-27.md"
  - "adyen/docs/payouts/payout-service/getting-paid/2026-09-15.md"
tags: [adyen, payouts, payout-service, balance-platform, transfer-instruments]
---

## Overview

The 2026-12-27 Adyen Payout Service guide follows merchant proceeds from the merchant account to the balance platform. The merchant pays out from its balance account to the company’s bank account on a schedule based on timing and amount or on demand. Third-party payouts have separate guides (lines 19–30, 43).

## Key takeaways

A Payouts integration is required. Managing payout accounts in Customer Area requires Merchant manage bank accounts. Use the verified account when its status is valid. Edits take effect immediately. Deletion is irreversible and payouts using the deleted instrument ID fail. When rotating accounts, add the replacement, redirect dependent payouts and verify receipt before deleting the old instrument (lines 38–68).

Higher priorities cost more. Timing and amount limits vary by location, currency and priority. The SEPA Wire example implies 16:30 ET while the EUR Wire table gives 16:55 CET. The Instant description includes Australia but its AUD priority row omits Instant (lines 72–80, 90–153, 274).

Receiving local and cross-border payouts in one bank account requires two instruments. The general numberAndBic instruction conflicts with mandatory IBAN destinations for EUR, GBP and USD transfers. Cross-border payouts require crossBorder priority. USD payouts to US bank accounts are unsupported for legal entities in Canada or Hong Kong. Geographic restrictions may apply when the bank account is outside the legal entity’s country. Intermediaries may delay or reduce receipt (lines 84, 215–242, 279–285).

For POST /transfers tests, match the listed currency and priority. Successful-flow bank details are expressly TEST-only. Separate unsuccessful-flow examples cover returns and failures (lines 287–295, 362–433).

For Czech CZK payouts, the support table lists only Regular, while the cut-off table and test data also list Wire. This discrepancy leaves live Wire availability unresolved (2026-12-27 lines 121–122, 253, 309–310).

> [!warning] Contradiction
> Conflict within both captures remains unresolved. To receive local and cross-border payouts in one bank account, the guide specifies a local transfer instrument and a second instrument with accountIdentification.type numberAndBic. For transfers in EUR, GBP or USD, the cross-border table requires iban where the counterparty’s country or region mandates IBAN, permits iban or numberAndBic where IBAN is optional and requires numberAndBic elsewhere. The CZK-to-Slovakia example supplies no identification rule for CZK (2026-09-15 lines 219, 236, 281–287 and 2026-12-27 lines 217, 234, 279–285).
>
> The 2026-09-15 cut-off table already included minimum and maximum amounts. Bulgaria BGN Wire and Regular both showed 10:45 CET, same-day settlement and a 1.00 minimum, with respective maxima of 999,999,999.99 and 99,999.99 (lines 112–120). The 2026-12-27 heading explicitly mentions amounts and the table omits both Bulgarian rows. The remaining figures are unchanged (2026-09-15 lines 112–155 and 2026-12-27 lines 112–153). Bulgaria remains a listed destination with BGN success and return test cases in both captures (2026-09-15 lines 166, 305–306, 377–378 and 2026-12-27 lines 164, 303–304, 375–376). Neither withdrawal of BGN support nor continued applicability of September’s BGN terms follows from this evidence.
>
> The summary of the 2026-09-15 capture overstated the scope of the explicit TEST-only warning by applying it to both bank account tables. The warning appears under Successful flow. The separate Unsuccessful flow supplies test details and reason codes without repeating the warning. Both tables serve testing purposes and neither authorizes live use. December retains this distinction (2026-09-15 lines 289–297, 364–366 and 2026-12-27 lines 287–295, 362–364).
>
> The summary of the 2026-09-15 capture gave the Instant geography without explaining the Australian discrepancy. Both descriptions include Australia, but both Australian AUD priority rows list only regular, fast and wire. The description alone cannot establish Australian AUD Instant availability (2026-09-15 lines 76, 276 and 2026-12-27 lines 76, 274). Both captures retain the SEPA Wire example’s implied 16:30 ET cut-off alongside 16:55 CET in the EUR Wire table (2026-09-15 lines 100–101, 139 and 2026-12-27 lines 100–101, 137).
>
> Both captures identify possible geographic restrictions when the bank account is outside the merchant’s legal entity’s country. Both separately exclude USD payouts to US bank accounts for legal entities in Canada or Hong Kong (2026-09-15 lines 236–244 and 2026-12-27 lines 234–242).
>
> Both destination lists include the Channel Islands and Isle of Man under the United Kingdom. The exclusion there concerns in-person payments and store creation. Neither capture describes a pilot or separates payout destinations by product (2026-09-15 lines 157–213 and 2026-12-27 lines 155–211).
>
> Both captures contain the same discrepancy. For Czech CZK payouts, the support table lists only Regular, while the cut-off table and test data also list Wire. This discrepancy leaves live Wire availability unresolved (2026-09-15 lines 123–124, 255, 311–312 and 2026-12-27 lines 121–122, 253, 309–310).

## Related

- [[adyen]] · [[adyen-payouts]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] Payout Service guide, last modified 2024-06-06 and captured 2026-09-15, explains how funds from payments processed for a merchant move from its merchant account to its balance platform and are held in its balance account before payout to its company bank payout account (a transfer instrument). Scheduled and on-demand payouts are the two routes. It belongs under [[adyen-payouts]], while its Payout Service/balance-platform model is distinct from the legacy Online Payout API described elsewhere in that concept. A request, schedule or processing estimate does not prove beneficiary bank receipt.

### Key takeaways · 2026-09-15

- The page requires a **Payouts integration**. Managing payout accounts in Customer Area requires **Merchant manage bank accounts**. The company's payout account is a transfer instrument; it can be created for a first account or additional currencies and used once its status is **valid** after verification. The source describes bank-login verification as instant, but a valid status is still the stated use gate. See raw lines 23–56.
- Editing a transfer instrument takes effect instantly. Deleting it stops future payouts to that instrument and **cannot be undone**; schedules and on-demand payouts still referencing the deleted ID fail. For rotation, the page instructs adding a new instrument, updating dependent schedules/requests, verifying receipt on the new one, then deleting the old. See raw lines 58–68.
- The guide distinguishes Regular, Instant, Fast, Wire, Cross-border and Internal priorities; higher priority may incur higher fees. Cross-border can involve intermediary delays, lifting fees and beneficiary receipt below the instructed amount. Its “Instant” description is geographically scoped to US, Australia, UK and SEPA, not a general arrival guarantee. See raw lines 70–86.
- Cut-off times, settlement delays, amount bounds and priorities vary by recipient location and currency. Before/after cut-off examples are illustrative. The SEPA wire example uses a 16:30 PM ET cut-off, while the table lists SEPA EUR Wire at 16:55 CET; do not reconcile these into a single operational cut-off. Consult the dated table and current provider settings before relying on a time or limit. See raw lines 88–155.
- For both local and cross-border payouts to the same bank account, raw line 219 instructs creating separate transfer instruments, one local and one `numberAndBic`. However, the cross-border destination table requires `iban` for some destinations, allows `iban` or `numberAndBic` for others, and requires `numberAndBic` elsewhere; the scope of the blanket line-219 instruction is unresolved. Select formats against the applicable destination requirements rather than treating `numberAndBic` as universal (raw lines 219, 281–287). Local payouts are within the same country/currency, and cross-border supports only `crossBorder` priority here. **USD payouts to US bank accounts are unsupported when the legal entity is in Canada or Hong Kong** (raw line 236). Arrival times are not guaranteed, and correspondent-bank fees/geographic restrictions may apply. See raw lines 215–287.
- Recipient-country/region and currency/priority/account-format tables are snapshot-specific (raw lines 157–213 and 246–287). The bank account data in the success/failure tables is **TEST-environment only**, for POST `/transfers` test flows; examples include return and failure reason codes, not live recipient instructions or real payout outcomes. See raw lines 289–435.

### Evidence boundary · 2026-09-15

The page opens with a link to separate third-party bank/card payout guides (raw lines 19–21). Its principal “getting paid” flow is the company's own payment proceeds to its payout-account transfer instrument, so references to a “user's account” in the priority paragraph (raw line 72) do not redefine the principal owner or authorize third-party disbursement by this page. The source does not establish current integration approval, payout eligibility, a live priority SLA, booking, final bank credit or bank receipt.

### Detail locators · 2026-09-15

- Own-account funds path, requirements, verification and irreversible deletion: raw lines 19–68.
- Priorities and dated cut-off table: raw lines 70–155.
- Supported destination regions and local/cross-border formats: raw lines 157–287.
- TEST payout and return/failure account fixtures: raw lines 289–435.

### Related · 2026-09-15

- [[adyen-payouts]]
- [[adyen-platforms]]

## Raw Sources

- [[raw/adyen/docs/payouts/payout-service/getting-paid/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payouts/payout-service/getting-paid/2026-09-15|Payout Service getting-paid guide, 2026-09-15 capture]]
