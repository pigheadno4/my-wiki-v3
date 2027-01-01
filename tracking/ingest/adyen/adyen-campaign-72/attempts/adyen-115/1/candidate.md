---
title: "Adyen Capital additional financing and grant renewal"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/capital/additional-financing"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/capital/additional-financing/2026-12-27.md"
  - "adyen/docs/capital/additional-financing/2026-09-15.md"
tags: [adyen, capital, platforms, additional-financing, grant-renewal]
---

## Overview

The 2026-12-27 Adyen Capital guide covers business loans and merchant cash advances. Full loan repayment or advance fulfillment allows the first-time process again. Partial repayment or fulfillment can qualify for renewal (lines 19–26).

## Key takeaways

Renewal requires a risk-assessed minimum completion percentage that varies by balance platform, at least 90 days of history and matching currency. Loans must have no outstanding missed repayments, measured against a 30-day threshold. Advances behind schedule cannot renew early (lines 34–37).

The offer minimum is 150% of outstanding loan principal or remaining advance amount. The UI separately shows that amount plus EUR 500 or equivalent. The guide does not reconcile the formulas (lines 38, 62).

Underwriting can change fees, maximum amount and daily repayment percentage or earnings deduction. Offers refresh weekly and expire after seven days (line 46).

Offer selection blocks receiveGrants until renewed acceptance. UI creation or API configuration precedes new terms. Use adyenCapital for loans and adyenCapitalCashAdvance for advances (lines 47–48, 63–64, 73–74).

After user acceptance and Adyen approval, Adyen pays out the full amount and simultaneously reserves the prior outstanding principal or remaining advance amount, reducing available funds. Renewal waives the prior unpaid or unfulfilled fee and applies the new fee percentage to the entire new principal or advance amount (lines 49–52, 65, 75).

> [!warning] Contradiction
> Conflict over the order of renewal steps. On 2026-09-15, lines 64–67 and 73–77 placed user acceptance and signature of new terms before automatic UI creation or platform API configuration. On 2026-12-27, lines 47–48, 62–65 and 71–75 place creation after offer acceptance or configuration after selection, followed by new terms and explicit Adyen approval before payout. The earlier sequence would present terms too soon under the December guide.
> 
> The 2026-09-15 guide described a limited pilot requiring contact for access and distinguished fully from partially repaid grants (lines 19–29). The 2026-12-27 guide distinguishes loan repayment from advance fulfillment and names both products (lines 15–26). Omission of the pilot notice does not establish unrestricted access.
> 
> The risk-based completion threshold, 90-day minimum age, matching currency, 150% offer rule and separate UI addition of EUR 500 or equivalent persist. December specifies the product-specific amount bases, defines missed loan repayments and adds an advance progress check. Neither capture reconciles the two minimum formulas (2026-09-15 lines 37–41, 64 and 2026-12-27 lines 34–38, 62).
> 
> Weekly recalculation, seven-day expiry, renewed acceptance, the receiveGrants restriction, prior fee waiver and full new fee base persist. December distinguishes daily loan repayments from advance earnings deductions and names separate terms documents. September called payout and reservation atomic. December describes simultaneous actions without repeating that guarantee (2026-09-15 lines 49–54 and 2026-12-27 lines 46–52).

## Related

- [[adyen]] · [[adyen-capital]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen Capital guide distinguishes a **new grant after full repayment** from a **subsequent grant after partial repayment** (renewal). The latter is described as a limited-availability pilot, subject to prior-grant eligibility, a renewal offer and new Terms of Service. It states how principal reservation, prior-fee waiver and new-fee application are intended to work; the page is a product/flow description, not proof of an individual's eligibility, accepted terms, settled prior balance or funded subsequent grant.

### Key takeaways · 2026-09-15

- After the prior grant is **100% repaid**, the user may receive a new grant through the first-time grant process. A **partially repaid** prior grant can instead be renewed only if it meets specific conditions; the guide says Adyen disburses the full subsequent grant amount and reserves prior outstanding principal for repayment. Renewal is a **pilot** requiring contact with Adyen for access. The page does not itself specify platform API roles or country availability; those must be checked in the relevant Capital integration and product guides.
- Renewal eligibility requires a risk-assessed, balance-platform-varying minimum repayment percentage, no outstanding missed repayments, prior-grant age of at least **90 days**, same currency for prior grant and renewal offer, and a renewal offer of at least **150%** of prior outstanding balance. Eligibility is separate from an offer selected by the user and from actual funding.
- Current underwriting determines the renewal's repayment percentage, fee and maximum amount, which may differ from the prior grant. Offers are recalculated weekly and expire after **seven days**. For each subsequent grant the user must accept new ToS; after selecting the renewal offer, `receiveGrants` is disallowed until that acceptance. A stale displayed offer or prior ToS acceptance does not establish permission to fund the renewal.
- The guide describes full subsequent-grant disbursement and reservation of prior outstanding principal for repayment as a **single atomic action**. At renewal, any unpaid fee from the prior grant is fully waived, while the new fee percentage applies to the entire subsequent principal. It defines effectively available funds as new principal minus prior outstanding principal. These stated mechanics do not supply a transaction record proving a real reservation, fee waiver, repayment or receipt of funds.
- The UI-component route shows a renewal notification, updated minimum, new ToS and automatic subsequent-grant creation after offer acceptance/signature. The API-only route obtains eligibility and minimum from a webhook or GET `/grants`, gets and presents qualifying offers, obtains new ToS acceptance, and configures the subsequent grant with prior ID `renewsGrantId`. The UI description says its minimum loan amount updates to outstanding balance plus **EUR 500** (or equivalent), while the eligibility table separately requires **150%** of outstanding balance; the page does not reconcile these thresholds. Preserve both statements and do not infer one universal minimum formula. UI creation/configuration is not disbursement proof.

### Detail locators · 2026-09-15

- Opening and `## Eligibility`: fully repaid new grant versus partially repaid renewal, pilot and five prior-grant/offer eligibility conditions.
- `## Renewal conditions`: weekly/seven-day offer validity, new ToS/capability gate, atomic disbursement/reservation, prior fee waiver, new fee and effectively available-funds formula.
- `## How renewal works` / `### Tab: UI components`: UI notification, outstanding-plus-EUR-500 statement, new ToS and automatic configuration path.
- `### Tab: API-only`: eligibility webhook/GET, offer presentation, ToS and `renewsGrantId` handoff.

### Related · 2026-09-15

- [[adyen-capital]] — main Capital concept.
- [[source-adyen-docs-capital-renew-grant]] — separate step-by-step pilot API renewal flow.
- [[source-adyen-docs-capital-grant-lifecycle-and-status]] — separate status evidence.
- [[adyen]] — provider profile.

## Raw Sources

- [[raw/adyen/docs/capital/additional-financing/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/capital/additional-financing/2026-09-15|Adyen Capital additional-financing guide (fetched 2026-09-15)]]
