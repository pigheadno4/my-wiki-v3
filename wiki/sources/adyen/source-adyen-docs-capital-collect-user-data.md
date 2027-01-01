---
title: "Adyen Capital higher-amount user-data collection"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/capital/collect-user-data"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/capital/collect-user-data/2026-12-27.md"
  - "adyen/docs/capital/collect-user-data/2026-09-15.md"
tags: [adyen, capital, kyc, anacredit, financing]
---

## Overview

The 2026-12-27 Adyen Capital API guide covers additional business KYC for higher capital amounts. Adyen considers the selected offer or the new request plus outstanding principal or remaining advance amount. AnaCredit requirements exclude merchant cash advances. UI components automatically facilitate hosted collection (lines 19–32, 67).

## Key takeaways

Organization reporting thresholds start at EUR 3,000 in Spain and EUR 25,000 or its local equivalent in other applicable markets. Australia and Canada excluding Saskatchewan are marked inapplicable. Exact threshold equality remains ambiguous (lines 25–28, 67–77, 1930–1947).

The platform needs Capital support, specified credentials, roles, account-holder capabilities and webhook subscriptions. Legal entities must have been created with LEM API v3 or later. Higher requests trigger a currently irreversible KYC risk assignment affecting even smaller future loans or advances. Missing the submission deadline requires a new request (lines 40–63).

For recommended hosted onboarding, redirect within four minutes. The single-use link allows one hour of access and expires on refresh. Generate a new link after expiry. The user creates and links separate entities for applicable immediate or ultimate parents on the hosted page (lines 57–60, 85–93, 165, 444–462).

For API-only collection, the platform inspects account-holder problems and PATCHes the main entity. It creates each applicable parent separately and PATCHes the main entity with generated IDs, preserving existing associations because that update replaces the array (lines 466–480, 583–609, 909–913, 1392–1431).

Check capability verification separately from grant approval (lines 103–157, 1796–1808, 1879–1888).

> [!warning] Contradiction
> Conflict over exact threshold equality persists. Both 2026-09-15 (lines 17–26, 65–75, 1481–1498) and 2026-12-27 (lines 19–28, 67–77, 1930–1947) use inclusive wording in the threshold bullets, diagram example and country table alongside an exposure check that says exceeds. Country thresholds and entity restrictions remain unchanged. September described combined business financing and outstanding balance without an explicit merchant cash advance exception. December specifies combined loans and advances, outstanding principal or remaining advance amount, and expressly excludes merchant cash advances from AnaCredit requirements. This does not establish a general KYC exemption or settle how mixed exposure is treated. September's grant instructions used actions.code and actions.resolved despite examples nesting actionCode and resolved under status.actions (2026-09-15 lines 106–108, 135–143, 1437–1439, 1464–1472). December aligns both instructions with those examples (2026-12-27 lines 108–110, 137–145, 1886–1888, 1913–1921). This clarifies the documented field paths without establishing a payload migration. December separates latest and earlier SDK examples, including PHP v30.0.0 to latest and v29.0.0 for hosted links (2026-12-27 lines 169–241, 408–442), where September showed PHP v29.0.0 (2026-09-15 lines 200–218). Neither the LEM creation minimum nor the risk and expiry warnings changed (2026-09-15 lines 49–58 and 2026-12-27 lines 51–60). Both guides assign applicable parent creation and linking to the hosted user or, for API-only collection, to the platform, whose association PATCH replaces the whole array (2026-09-15 lines 361–369, 490–492, 755–759, 1013–1052 and 2026-12-27 lines 454–462, 583–585, 909–913, 1392–1431). Separate account-holder verification and grant approval checks remain in place (2026-09-15 lines 1347–1359, 1430–1439 and 2026-12-27 lines 1796–1808, 1879–1888).

## Related

- [[adyen]] · [[adyen-capital]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Capital guide describes additional business KYC collection for certain legal entities when a selected financing offer or the new offer plus outstanding balance reaches a country-specific combined-financing threshold. It links the process to AnaCredit data collection. The instructions are for a Capital API integration; the page says UI components facilitate collection through Adyen-hosted onboarding. This dated guide does not prove a user's current country/entity eligibility, a verified capability, an approved offer or grant, legal compliance, disbursement or bank receipt. See [[adyen]], [[adyen-capital]] and [[adyen-platforms]].

### Key takeaways · 2026-09-15

- **Trigger and country grain:** The introduction says the selected offer or new offer plus existing outstanding balance “meets” a threshold, usually EUR 25,000 or equivalent; the later configuration-flow paragraph says Adyen requires data when total exposure “exceeds” the country/region threshold. Do not resolve that equality boundary from this page alone. Its table applies additional reporting to organizations from EUR 25,000 in Finland, France, Netherlands, Sweden, UK and US (local equivalent where shown), but lists Spain from EUR 3,000; Australia and Canada excluding Saskatchewan are marked not applicable. These are dated product/reporting conditions, not universal financing eligibility or current law.
- **Prerequisites and durable consequence:** The API path calls for a Capital-supporting Adyen for Platforms integration; Balance Platform Capital configuration and grant-initiation roles, a Legal Entity Management API key, getGrantOffers and receiveGrants account-holder capabilities, and Capital/configuration webhooks. The feature supports legal entities created with LEM API v3 or later. The guide says requesting a higher amount automatically assigns an additional-KYC risk level that is currently irreversible, so data is required before future grants even below the threshold. Required data must arrive before the offer expires or a new grant request is needed.
- **Collection routes:** After a selected offer and grant-configuration request, Adyen checks total exposure, signals an unresolved AnaCreditCapabilityRule and Reviewing grant status, and the platform gathers data. Hosted onboarding uses a one-time link for the main legal entity; the page gives four minutes to redirect, one click, one-hour access, and expiry on refresh. The hosted flow collects user submission, including separate parent-company legal entities where relevant. The API-only path reads account-holder capability problems, gathers required fields, PATCHes the main legal entity and, where relevant, creates and associates immediate/ultimate-parent legal entities. Its association PATCH replaces the whole array, so existing entries must be included. These are alternative integration paths, not proof of successful verification.
- **Resolution and status:** The page's API-only example distinguishes capability verification errors and remediation codes from grant action state. It says account-holder verification errors and grant-related actions must be resolved before approval; check account-holder verificationStatus valid/allowed true separately from grant AnaCreditCapabilityRule resolved true/status Approved through the respective webhooks or GETs. The examples are TEST payloads and do not establish a real offer, grant disbursement, final debt or bank credit. The errors table includes a noPossibleRemediation code for CNAE_NUMBER; do not assume every error is fixed by submitting another field.

### Detail locators · 2026-09-15

- Scope, selected/new-plus-outstanding threshold wording and API/component split: pinned raw lines 15–30.
- Roles, credentials, capabilities, webhooks, LEM version, irreversible risk level and link/offer expiry: pinned raw lines 32–61.
- Configure-grant exposure check and Reviewing/AnaCredit status: pinned raw lines 63–110 and 150–175.
- Hosted link and parent-company path: pinned raw lines 176–365; API-only capability errors and legal-entity field conditions: pinned raw lines 366–518.
- Parent-company create/associate and whole-array PATCH warning: pinned raw lines 755–1052.
- Verification-versus-grant status, country/organization thresholds and error/remediation table: pinned raw lines 1347–1513.

### Related · 2026-09-15

- [[adyen-capital]] — main Capital concept and reciprocal source route.
- [[adyen-platforms]] — platform account/capability context.

## Raw Sources

- [[raw/adyen/docs/capital/collect-user-data/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/capital/collect-user-data/2026-09-15|Adyen Capital higher-amount KYC guide, captured 2026-09-15]]
