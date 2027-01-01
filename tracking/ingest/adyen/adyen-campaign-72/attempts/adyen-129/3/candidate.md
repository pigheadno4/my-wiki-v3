---
title: "Adyen Capital eligibility and financing lifecycle"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/capital/how-capital-works"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/capital/how-capital-works/2026-12-27.md"
  - "adyen/docs/capital/how-capital-works/2026-09-15.md"
tags: [adyen, capital, business-financing, grants, repayment]
---

## Overview

The 2026-12-27 Adyen Capital guide distinguishes business loans from UK-only merchant cash advances. Both are grants in the Capital API and webhooks. Under an advance, Adyen purchases future sales receivables. The advance is neither a loan nor a credit facility. The pilot requires enablement through an Adyen contact (lines 21–32).

## Key takeaways

UK organizations qualify for loans only, unincorporated partnerships and sole proprietorships for advances only, and trusts for neither. Meeting the location, entity, processing and industry minima does not guarantee an offer (lines 38–65).

Adyen assesses payment data. After offer selection, the platform configures the grant, Adyen reviews it and the user accepts product-specific Terms for each grant. Payout requires acceptance and enabled capabilities. Funds first reach the balance account. The same configuration request can instruct a transfer to a verified bank account after settlement (lines 73–76, 84–115, 119–129).

Automatic deductions always apply to daily net captured volume. Only loans have a 30-day threshold and maximum term. Advance buy-backs require Adyen’s agreement and carry no fee discount (lines 29–30, 135–138, 159–165).

Obtaining another grant before completing the prior one requires renewal eligibility, fresh underwriting and new Terms acceptance. Adyen pays out the full subsequent amount and reserves the prior loan’s outstanding principal or the prior advance’s remaining amount (lines 144–151).

> [!warning] Contradiction
> Conflict in UK entity eligibility. The 2026-09-15 matrix marked UK organizations eligible without specifying a product type and excluded unincorporated partnerships, sole proprietorships and trusts (lines 36–48). The 2026-12-27 matrix limits UK organizations to business loans and admits unincorporated partnerships and sole proprietorships only for pilot merchant cash advances. Trusts remain ineligible. Advances are limited to the UK, including the Channel Islands and Isle of Man, and require at least GBP 1,000 in processing volume for at least three consecutive months (lines 23–30, 42–51, 55–65). The 2026-09-15 generic offer structure included a 30-day threshold and maximum repayment period (lines 137–147). The 2026-12-27 guide confines both to loans and distinguishes sales-dependent advance fulfillment from repayment (lines 29–30, 159–165). The 2026-09-15 guide required acceptance for every grant before disbursement (lines 84–100). The 2026-12-27 guide retains that requirement and specifies configuration, Adyen review and product-specific Terms determined only after configuration (lines 75, 103–119). Balance-account-first funding and the optional post-settlement bank transfer remain unchanged (2026-09-15 lines 107–110, 2026-12-27 lines 126–129). The 2026-09-15 guide described scheduled deductions as the default, regional unscheduled repayments requiring platform action and subsequent grants as a pilot (lines 60, 114–135). The 2026-12-27 guide says automatic deductions always apply, describes manual transfers for both products and integration modes, and distinguishes discretionary buy-backs from loan repayments. It adds renewal eligibility notifications without repeating the subsequent-grant pilot label (lines 135–151). These omissions do not establish unrestricted regional access or the end of that pilot.

## Related

- [[adyen]] · [[adyen-capital]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen Capital guide describes minimum eligibility, a risk-assessed financing offer, Terms acceptance, grant disbursement and repayment for platform users. It also describes a pilot path to additional financing and the offer's principal, fixed fee, daily repayment rate, threshold and maximum period. This is a product/lifecycle description, not a current offer, approval, funded grant, debt balance or bank receipt. See [[adyen]], [[adyen-capital]] and [[adyen-financial-products]].

### Key takeaways · 2026-09-15

- **Minimum screen, not approval:** The captured minimum requirements include a supported location and legal-entity type, at least 90 consecutive days of Adyen payment processing, volume of at least 1,000 EUR/GBP/USD/AUD for each of three consecutive months, and exclusion of high-risk industries as categorized by payment risk. The page explicitly says these minima do not guarantee an offer. Its country/legal-entity matrix distinguishes Australia, Canada with Saskatchewan and Quebec qualifications, Finland, France, Sweden, UK including Channel Islands/Isle of Man, and US including Puerto Rico; it is a dated eligibility table, not live access proof. The linked Capital overview lists Netherlands and Spain as supported locations (pinned raw/adyen/docs/capital/2026-09-15.md lines 36–40), although this guide's legal-entity matrix at lines 40–48 omits them. The mismatch does not establish entity-type eligibility or country exclusion; verify current Adyen guidance.
- **Offer to grant:** Adyen configures or requests Capital capabilities in the described integration, underwrites with user payment data, and generates fixed or range offers depending on API-only versus UI-components presentation. An offer includes grant amount, fixed fee and repayment terms. The user must accept Capital Terms of Service for each new grant, even after prior acceptance, before disbursement. API-only integrations present a generated Terms document; UI components include acceptance in their flow. A displayed offer or acceptance step does not itself prove a disbursement.
- **Funding destination:** The grant is initially disbursed to the balance account linked to the user's account holder. The guide says that after this initial disbursement settles, the same grant-configuration API request can instruct a transfer to the user's Adyen-verified bank-account transfer instrument. Treat the balance-account grant and later bank transfer as distinct steps; neither an example nor a request proves beneficiary bank credit.
- **Repayment and renewal:** The default scheduled repayment is described as Adyen reserving/deducting a fixed percentage from processed sales; the offer structure expresses the rate against daily net captured volume. The page describes unscheduled repayment for users in certain regions without naming those regions; where available, it allows early or missed-payment action and requires platform action. Both repayment options are described for UI-components and API-only integrations. Principal plus fixed fee forms total repayment; a 30-day minimum threshold and maximum repayment period qualify the plan, and Adyen may take additional action if the threshold is missed. Subsequent grants are stated to be in pilot: full repayment permits a new-grant path, while partial repayment requires separate eligibility and reserves the prior outstanding principal from the new full grant. A renewal requires fresh underwriting and Terms acceptance; the page does not establish final debt outcome for any user.

### Detail locators · 2026-09-15

- Eligibility minima, no-guarantee warning and country/legal-entity matrix: pinned raw lines 21-48.
- Lifecycle phases, capabilities, underwriting and API/UI offer variants: pinned raw lines 50-82.
- Per-grant Terms acceptance, disbursement ID and conditional bank transfer: pinned raw lines 84-110.
- Scheduled/unscheduled repayment and pilot subsequent grants: pinned raw lines 112-135.
- Offer principal, fee, daily rate, 30-day threshold and maximum period; integration options: pinned raw lines 137-154.

### Related · 2026-09-15

- [[adyen-capital]] — main Capital concept and reciprocal source route.
- [[adyen-financial-products]] — financial-products umbrella.

## Raw Sources

- [[raw/adyen/docs/capital/how-capital-works/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/capital/how-capital-works/2026-09-15|Adyen How Capital works, captured 2026-09-15]]
