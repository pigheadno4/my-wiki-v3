---
title: "Adyen Capital"
type: concept
category: technology
tags: [adyen, capital, platforms, business-financing]
---

## Definition

Adyen Capital is a separate embedded business-financing product for eligible platform or marketplace users. Adyen's 2026-09-15 landing page describes proactive offers presented through APIs or low-code components, possible funding to a balance account or transfer instrument, daily repayment based on a fixed percentage of Adyen-processed volume, and a fixed fee. These are product descriptions in a dated snapshot, not a financing offer or evidence of a particular user's funding or repayment. [[source-adyen-docs-capital]]

## Evidence boundary

The landing page lists supported regions with specific inclusions and exclusions and points to separate integration, resource, lifecycle and reporting guides. It does not establish current jurisdiction or user eligibility, verification/capability status, approved terms, acceptance, grant execution, amount owed, debt completion, bank receipt or legal characterization. Keep Capital distinct from ordinary payment settlement, a user bank payout, Issuing and Business accounts.

## December 27, 2026 guide revisions

The December 27 guide distinguishes business loans from the UK merchant cash advance pilot, which requires enablement through Adyen. Both are grants in the APIs and webhooks. The advance is a purchase of future sales receivables. The revised UK matrix lists organizations for loans only and unincorporated partnerships and sole proprietorships for advances only. Trusts remain ineligible. Meeting the minimum criteria does not guarantee an offer. [[source-adyen-docs-capital-how-capital-works]]

> [!warning] Contradiction
> **Signing and payout.** September 15 materials allowed acceptance before or after offers, while the request guide put signing before configuration. The December 27 guide requires acceptance for each grant after configuration and before payout. For `receiveGrants` to be allowed, acceptance and verification requirements must both be met. Payout requires approval as well as acceptance. An offer alone cannot establish payout readiness. [[source-adyen-docs-capital-terms-of-service]] · [[source-adyen-docs-capital-make-grant-request]] · [[source-adyen-docs-capital-manage-user-capabilities]]
>
> **Higher amounts.** The country thresholds still use inclusive wording in some passages and “exceeds” in the exposure check. Verify exact equality before applying a threshold. The December guide expressly excludes merchant cash advances from AnaCredit requirements. Other verification requirements still need a separate check. [[source-adyen-docs-capital-collect-user-data]]
>
> **Declined UK advance buy-backs.** The December 27 product guide describes a full return on decline. The repayment guide for the same date says Adyen returns all or part of the transfer to the user’s balance account depending on the reason. The guides do not establish a single return amount. A separate case applies on acceptance. If the remaining advance is lower by then, Adyen applies only that remaining amount and releases the excess. [[source-adyen-docs-capital-how-capital-works]] · [[source-adyen-docs-capital-repayment]]
>
> **Account used to send funds.** The September 15 component guide limits unscheduled repayment transfers to an Adyen-verified bank account. The December 27 repayment guide covers API-only and component integrations. It recommends the user’s verified account and allows any bank account subject to financial-crime checks. The disbursement guide gives the same guidance. Confirm the applicable requirement for the deployed component. These captures do not establish a change in a particular version. [[source-adyen-docs-capital-capital-components]] · [[source-adyen-docs-capital-repayment]] · [[source-adyen-docs-capital-manage-disbursements]]

> [!warning] Contradiction
> **Marketplace offer screens.** The September 15 marketplace guide said users accepted terms once. December 27 requires acceptance for each loan or advance after configuration. For a merchant cash advance, describe the sale of future receivables, place the prescribed confirmation immediately above acceptance and omit a separate acknowledgement checkbox. When presenting the offer, omit the loan-only `repayment.term.maximumDays` and `repayment.threshold` fields and show an estimated fulfillment period. Use the required notice at first offer. [[source-adyen-docs-marketplaces-compliance-financial-products-user-interface-capital-requirements]]

> [!warning] Contradiction
> **Adyen for Platforms offer screens.** The September 15 Platforms guide required users to accept Capital terms once. On December 27, users must accept terms for each loan or advance after configuration. Adyen determines the terms type after configuration. Show all relevant terms. The lists of examples do not make every example mandatory for every offer. Both captures specifically require the Canadian fee disclosure. For an advance, show terms up front before acceptance and give an estimated fulfillment period. [[source-adyen-docs-platforms-compliance-financial-products-user-interface-capital-requirements]]

**Capital offers.** The December 27 guide limits self-service creation to test. Adyen creates each live offer based on its risk assessment of the user. Test offers do not appear in live. Set up the live resources separately and follow the go-live checklist. [[source-adyen-docs-capital-test-your-integration]]

## Sources

- [[source-adyen-docs-capital-test-your-integration]] — 2026-12-27 · This December 27, 2026 guide covers creating Capital offers in the test Customer Area and testing dynamic or static offers through grant settlement.

- [[source-adyen-api-explorer-capital-latest-patch-grants-grantid-disbursements-disbursementid]] — 2026-11-07-captured Capital API v1 TEST/LIVE reference for updating a grant disbursement's repayment basis points; the response describes configuration and disbursement balances, not booked repayment or bank receipt.

> [!warning] Contradiction
> This source's operation description says net income, but its request and response `basisPoints` rows say incoming net volume. The capture does not resolve the repayment base. [[source-adyen-api-explorer-capital-latest-patch-grants-grantid-disbursements-disbursementid]]


- [[source-adyen-api-explorer-capital-latest-get-grantaccounts-id]] — 2026-11-07-captured Capital API v1 TEST/Live grant-account detail by ID, with optional per-currency aggregate balances, funding balance-account ID and limits; readback does not prove a specific grant disbursement, repayment or bank receipt, and is distinct from the Balance Platform API v2 route of the same relative path.


- [[source-adyen-api-explorer-capital-latest-get-grants-grantid-disbursements-disbursementid]] — 2026-11-07-captured Capital API v1 GET of a disbursement by grant and disbursement IDs, with recipient, amount, fee, repayment and optional collection fields; readback is not bank receipt or completed repayment proof.


- [[source-adyen-api-explorer-capital-latest-get-grants-grantid-disbursements]] — 2026-11-07-captured Capital API v1 Test/Live GET of a grant's disbursement records, recipient balance-account IDs, amounts and repayment configuration; readback is not external bank receipt or repayment completion proof.


- [[source-adyen-api-explorer-capital-latest-get-grants-grantid]] — 2026-11-07-captured Capital API v1 grant-detail GET by grant ID, with balances, offer/grant-account IDs, optional recipient and status/actions; readback alone is not disbursement or bank-receipt proof.


- [[source-adyen-api-explorer-capital-latest-get-grantoffers-id]] — 2026-11-07-captured Capital API v1 TEST/live static grant-offer lookup by ID, with optional amount, fee, validity, contract and repayment details; lookup does not prove acceptance or funding.


- [[source-adyen-api-explorer-capital-latest-post-dynamicoffers-id-grantoffer]] — 2026-11-07-captured Capital API v1 dynamic-offer amount selection to static-offer creation, with TEST/live 30-per-minute limits; an offer is not a grant or disbursement.


- [[source-adyen-api-explorer-capital-latest-post-dynamicoffers-id-calculate]] — 2026-11-07 Capital API v1 TEST/LIVE preliminary calculation from a dynamic offer and selected amount; informational result cannot initiate a grant.


- [[source-adyen-api-explorer-transfers-latest-get-grants-id]] — 2026-11-07-captured Transfers API v4 TEST grant-reference lookup by ID, with grant balances and status readback; neither lookup nor status alone proves disbursement or bank receipt.

> [!warning] Contradiction
> This grant-reference endpoint's title, path parameter, and 200 schema concern a grant, while its introduction says "capital account" and its 404 description says "payment." The capture does not resolve these mismatches. [[source-adyen-api-explorer-transfers-latest-get-grants-id]]


- [[source-adyen-api-explorer-balanceplatform-latest-get-grantoffers-grantofferid]] — 2026-11-03-captured Balance Platform API v2 test-server reference for one grant offer by offer ID, with account-holder identity, optional amount/fee/repayment terms and validity; lookup is not acceptance, funding or repayment proof.


- [[source-adyen-api-explorer-balanceplatform-latest-get-grantaccounts-id]] — 2026-11-03-captured Balance Platform API v2 TEST GET grant-account detail, including optional balances, funding balance-account ID and limits; readback is not grant disbursement or repayment proof.


- [[source-adyen-api-explorer-capital-latest-post-grants]] — 2026-09-15-captured Capital API v1 grant request for a selected offer and grant account, with optional owned destination, grant/status response and 422 validation error; HTTP 200 is not disbursement or bank-receipt proof.


- [[source-adyen-api-explorer-capital-latest-get-grants]] — 2026-09-15-captured Capital API v1 `GET /grants` reference for an account-holder-filtered grant list with grant, offer and grant-account IDs, balances, optional recipient and status/actions; readback is not funding or repayment proof.


- [[source-adyen-api-explorer-capital-latest-get-grantoffers]] — 2026-09-15-captured Capital API v1 GET `/grantOffers` list for a required account-holder ID, including static offers derived from dynamic selections; offer readback is separate from grant acceptance or funding.


- [[source-adyen-api-explorer-capital-latest-get-dynamicoffers]] — 2026-09-15-captured Capital `/capital/v1` GET dynamic-offer list for a required account-holder ID, with optional financing-type filter, offer ranges and validity; lookup does not prove accepted terms or funding.


- [[source-adyen-api-explorer-capital-latest-overview]] — 2026-09-15-captured Capital API v1 endpoint catalog for offer, grant, grant-account and disbursement routes, with API-key/role and TEST/live-server prerequisites; the catalog does not establish grant funding.


- [[source-adyen-api-explorer-capital-webhooks-latest-post-balanceplatform-grants-updated]] — 2026-09-15-captured Capital incoming grant-updated webhook reference with grant balance, recipient and status fields; disbursement/repayment are illustrative triggers, while `2xx` acceptance is not funding or repayment proof.


- [[source-adyen-api-explorer-capital-webhooks-latest-post-balanceplatform-capital-dynamicoffer-created]] — 2026-09-15-captured account-holder dynamic-offer creation event with range, validity and repayment-term fields; offer creation is separate from formal-offer selection, grant acceptance and funding.


- [[source-adyen-api-explorer-capital-webhooks-latest-post-balanceplatform-grants-created]] — 2026-09-15-captured Capital grant-created webhook schema for offer/grant-account IDs, principal/fee/total, optional destination and status/actions; creation alone is not disbursement or receipt proof.


- [[source-adyen-api-explorer-capital-webhooks-latest-post-balanceplatform-balanceaccountholder-capitaloffer-created]] — 2026-09-15-captured Capital static-offer-created webhook contract for an account holder, with optional amount, fee, contract type, validity and repayment terms; an offer is separate from grant acceptance or disbursement.


- [[source-adyen-api-explorer-capital-webhooks-latest-overview]] — 2026-09-15-captured Capital webhooks v1 catalog for static/dynamic-offer creation and grant creation/update; event listing supplies no payload or funding-transfer outcome.


- [[source-adyen-api-explorer-transfers-latest-post-grants]] — 2026-09-15-captured Transfers API v4 TEST `POST /grants` reference for requesting payout of a selected Capital offer, with grant/status readback; a 200 or Pending grant is not final disbursement or repayment proof, and the 404 payment wording is mismatched.


- [[source-adyen-api-explorer-transfers-latest-get-grants]] — 2026-09-15-captured Transfers API v4 TEST `GET /grants` list contract for optional counterparty-holder filter, grant/offer/account IDs, balances and statuses; title and 404 wording conflict with the grant-list body, and a read is not disbursement or repayment proof.


- [[source-adyen-api-explorer-balanceplatform-latest-get-grantoffers]] — 2026-09-15-captured Balance Platform API `/bcl/v2` test-server GET grant-offer list contract for required `accountHolderId`; query description conflicts with account-holder wording, and generic payment-instrument error examples are not offer-specific evidence.


- [[source-adyen-docs-marketplaces-compliance-financial-products-user-interface-capital-requirements]] — 2026-12-27 · The December 27, 2026 marketplace Capital interface guide covers business loan and merchant cash advance offers, acceptance and user reporting.


- [[source-adyen-docs-marketplaces-components-overview-after-payment-capital-component]] — 2026-09-15 Marketplace-path Platform Experience Capital component guide for conditional financing offers, required actions, grant status and repayment display; UI does not prove funding or repayment.


- [[source-adyen-docs-capital-keeping-records]] — 2024-modified, 2026-09-15-captured Capital service-record retention and categories, with API-only UI screenshot exception and UK/Ireland vulnerability-record scope; not legal advice or retention proof.


- [[source-adyen-docs-capital-get-grant-offers]] — 2026-12-27 · The 2026-12-27 Adyen Capital guide compares dynamic and static offers for business loans and merchant cash advances.


- [[source-adyen-docs-capital-webhook-types]] — 2026-12-27 · The 2026-12-27 Adyen Capital webhook structures and types guide distinguishes grant lifecycle notifications from fund movements and balance-account bookings.


- [[source-adyen-docs-capital-download-offers]] — 2026-12-27 · The 2026-12-27 Adyen Capital guide covers the Customer Area CSV download of offer ranges for eligible account holders on a selected balance platform.


- [[source-adyen-docs-capital-additional-financing]] — 2026-12-27 · The 2026-12-27 Adyen Capital guide covers additional business loans and merchant cash advances after completion or through early renewal using UI components or an API-only integration.


- [[source-adyen-docs-capital-pricing-and-eligibility]] — 2024-modified, 2026-09-15-captured Capital fee prohibition alongside broader Platforms fee notices and eligibility-criteria review; dated guideline, not approved pricing or user eligibility.


- [[source-adyen-docs-capital-reporting-to-adyen]] — 2026-12-27 · The 2026-12-27 Adyen Capital guide covers platform notifications to Adyen and periodic complaint reporting, including UK and Ireland vulnerability reporting.


- [[source-adyen-docs-capital-customer-service-support]] — 2024-modified, 2026-09-15-captured Capital-route financial-products support guideline for platform first/second-line ownership, accessible/free channels, 24/7 critical-notification intake and UK/Ireland vulnerable-customer measures; not legal advice or performance proof.


- [[source-adyen-docs-capital-get-grant-balances]] — 2026-12-27 · Adyen Capital’s 2026-12-27 GET guide covers account-holder grant lists, individual grant details before or after payout and platform grant-account balances.


- [[source-adyen-docs-capital-manage-disbursements]] — 2026-12-27 · The 2026-12-27 Adyen Capital guide covers post-payout grant disbursement management and manual transfer details for business loans and merchant cash advances.


- [[source-adyen-docs-capital-customer-complaints]] — 2024-modified, 2026-09-15-captured financial-services complaint identification, handling, escalation and UK/Ireland additions under Capital; dated guidance, not legal advice or case-resolution proof.


- [[source-adyen-docs-capital-get-grant-offers-static-offers]] — 2026-12-27 · The 2026-12-27 Adyen Capital guide covers retrieving and displaying static offers for business loans and UK merchant cash advances.


- [[source-adyen-docs-capital-make-grant-request]] — 2026-12-27 · The 2026-12-27 Adyen Capital guide covers POST /grants configuration, subsequent Terms of Service acceptance and payout updates for business loans and merchant cash advances.


- [[source-adyen-docs-capital-user-interface]] — 2026-12-27 · Adyen Capital’s December 27, 2026 interface guide covers business loan and merchant cash advance offers, acceptance and ongoing reporting.


- [[source-adyen-docs-capital-webhook-types-fund-transfers-webhooks]] — 2026-12-27 · Adyen Capital’s 2026-12-27 fund transfer webhook guide covers grant payouts, automatic daily deductions and manual loan repayment or merchant cash advance buy-back transfers.


- [[source-adyen-docs-capital-renew-grant]] — 2026-12-27 · The 2026-12-27 Adyen Capital guide explains how platforms renew eligible partially repaid business loans and partially fulfilled merchant cash advances.


- [[source-adyen-docs-capital-vulnerable-users]] — 2026-09-15 UK/Ireland Capital staff guidance for recognizing vulnerability, consent-sensitive tailored support and factual privacy-aware records; expressly not legal advice or proof of compliant service.


- [[source-adyen-docs-capital-terms-of-service]] — 2026-12-27 · Adyen Capital’s 2026-12-27 guide covers per-grant Terms of Service acceptance for business loans and merchant cash advances.


- [[source-adyen-docs-capital-get-grant-offers-dynamic-offers]] — 2026-12-27 · The 2026-12-27 Adyen Capital guide covers dynamic offers for business loans and UK merchant cash advances, from amount selection to a formal static offer for review.


- [[source-adyen-docs-capital-collect-user-data]] — 2026-12-27 · The 2026-12-27 Adyen Capital API guide covers higher-amount KYC through hosted onboarding or API-only collection and the merchant cash advance exception to AnaCredit requirements.


- [[source-adyen-docs-capital-compliance-guidelines]] — 2022-modified, 2026-09-15-captured Capital compliance-guidelines overview for conditional material review and topic routes, including France-specific guidance; not legal advice or compliance proof.

- [[source-adyen-docs-capital-french-intermediary]] — 2026-09-15 Capital-specific France/French-user ORIAS intermediary-registration guide for director capacity, category, Adyen mandate, post-approval disclaimer and renewal; not legal advice or registration proof.


- [[source-adyen-docs-capital-marketing-user-communication]] — 2026-12-27 · The 2026-12-27 Adyen Capital marketing guide covers collateral approval and separate UK disclosure rules for business loans and merchant cash advances.



- [[source-adyen-docs-capital-repayment]] — 2026-12-27 · Adyen Capital’s December 27 guide covers business loan repayment and merchant cash advance fulfillment, including UK advance buy-back requests.


- [[source-adyen-docs-capital-get-started]] — 2026-12-27 · The 2026-12-27 Adyen Capital getting-started guide covers platform integration through UI components or an API-only interface, from design to live setup.


- [[source-adyen-docs-capital-manage-access]] — 2023-modified, 2026-09-15-captured Capital Customer Area and API credential role guide, including view-only Capital base role, BCL/conditional PCI access and Capital configuration/initiation role descriptions; listed roles do not prove live authorization.


- [[source-adyen-docs-capital-grant-lifecycle-and-status]] — 2026-12-27 · Adyen Capital's 2026-12-27 guide explains grant initiation and management statuses for business loans and merchant cash advances.

- [[source-adyen-docs-capital-webhook-types-capital-webhooks]] — 2026-12-27 · Adyen Capital’s 2026-12-27 webhook guide covers dynamic and static offers and grant lifecycle events for business loans and merchant cash advances.



- [[source-adyen-docs-capital-account-structure-resources]] — 2026-12-27 · Adyen Capital’s account structure guide maps platform resources and grant accounting for business loans and merchant cash advances.


- [[source-adyen-docs-capital-how-capital-works]] — 2026-12-27 · The 2026-12-27 Adyen Capital guide covers eligibility and the lifecycle of business loans and UK-only pilot merchant cash advances.


- [[source-adyen-docs-platforms-compliance-financial-products-user-interface-capital-requirements]] — 2026-12-27 · The 2026-12-27 Adyen for Platforms Capital UI guide distinguishes offer, acceptance and reporting requirements for business loans and merchant cash advances.


- [[source-adyen-docs-capital-integration-checklist]] — 2026-12-27 · The 2026-12-27 Adyen Capital integration checklist covers UI component and API-only implementations for Adyen for Platforms, from prerequisites through testing and launch.


- [[source-adyen-docs-capital-manage-user-capabilities]] — 2026-12-27 · The 2026-12-27 Adyen Capital guide covers account holder capability management and the Terms of Service requirement for each new grant.


- [[source-adyen-docs-capital-reporting-and-reconciliation]] — 2026-12-27 · Adyen Capital’s 2026-12-27 guide covers webhook and report reconciliation for business loan repayments and merchant cash advance fulfillment.


- [[source-adyen-docs-platforms-components-overview-after-payment-capital-component]] — 2026-09-15 Capital Overview/Offer component guide for dated disclosure and eligibility/term/status UI; application, signature and screen state are not grant/debt proof.

- [[source-adyen-docs-capital-capital-components]] — 2026-09-15 Capital Overview/Offer component guide for provider disclosures, supported-region financing screens, variable terms, grant status and term-sheet fields; UI state is not funded-grant or repayment proof.


- [[source-adyen-docs-capital-integration-steps-components]] — 2026-09-15 Capital Overview/Offer component integration guide for account-holder-scoped session role, getGrantOffers prerequisite, versioned UI states/callbacks and balance-account-only component payout path.



- [[source-adyen-docs-capital]] — 2026-12-27 · The 2026-12-27 Adyen Capital overview covers business loans and merchant cash advances for eligible platform and marketplace users.

## Related

- [[adyen-financial-products]] — umbrella product family.
- [[adyen-platforms]] — platform context.
