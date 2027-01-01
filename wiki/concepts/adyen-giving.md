---
title: "Adyen Giving"
type: concept
category: technology
tags: [adyen, giving, donations, checkout]
---

## Overview

Adyen Giving lets a shopper make a separate donation transaction using the payment method used for an original purchase. The captured Advanced-flow guide covers fixed-amount and round-up donations through either Web Components or a merchant-built API-only form.



## In-person terminal route

During an eligible in-store purchase, the terminal can offer a donation. The shopper can decline with `Not now`. Only if the shopper opts in does the terminal initiate a separate donation using the purchase payment method. One-step uses one card presentation for two transactions. Two-step requires a second presentation to donate. Adyen covers fees and settles the full donation directly to the nonprofit’s bank account. Check the merchant `DONATION` webhook for the outcome. An offline terminal declines the donation even when the purchase can proceed. See [[source-adyen-docs-point-of-sale-donate]] for model, payment method, nonprofit, region and currency requirements.

A campaign manager selects an onboarded nonprofit, merchant accounts and stores in Customer Area. For changes to campaign details or status, September described terminal updates at the next maintenance call. December points to the usual terminal configuration process without a schedule. Online Giving has separate instructions. [[source-adyen-docs-point-of-sale-donate]]

> [!warning] Correction to the October 13, 2026 wiki summary
> The wiki comparison found a discrepancy in both captures. The earlier summary gave `RepeatedMessageResponse.PaymentReceipt` as a direct lookup for the two-step Terminal API donation receipt. Both guides use that shorthand in prose, but both transaction status examples show `RepeatedMessageResponse.RepeatedResponseMessageBody.PaymentResponse.PaymentReceipt`. See [[source-adyen-docs-point-of-sale-donate]] at September lines 344–350, 448 and 468–487 and December lines 346–352, 450 and 470–489.
## Advanced-flow routes

The Web Components route presents the Giving Component after the original payment. The API-only route lets the merchant present a donation option before or after checkout, then sends the donation request after the original payment is authorized; a post-checkout request follows shopper confirmation. Both routes depend on supported payment methods, an active campaign, the documented Customer Area role and webhooks, and their stated minimum integration versions. The Adyen Giving merchant `DONATION` webhook provides the donation outcome; iDEAL delivery may take a day or more. The 2026-09-15 guide's Web Components sequence also points to Sessions-flow setup despite its Advanced-flow heading, so exact implementation steps require route-specific verification.

## Sessions-flow routes

The 2026-09-15 Sessions guide covers Web Drop-in and Components on Web v6.36.0 or later with Checkout API v72 or later. After a successful original payment, an eligible shopper can be shown an active donation campaign; the UI handles the separate donation flow without donation-specific `/sessions` parameters. Optional `donation` configuration carries client callbacks, while the Adyen Giving merchant `DONATION` webhook provides the donation outcome. Components can place the donation form in a separate container by disabling `autoMount`; Drop-in manages its form in the Drop-in container. The separate Advanced-flow guide's Component sequence points into Sessions setup, so its explicit API steps should not be read as this Sessions route.

## Web version boundary

The captured Advanced-flow guide lists Web Components v5.0.0 or later and describes a Giving Component. The separate Web v6 upgrade guide says that from v6 onward an Adyen Giving integration must use the Giving Campaign Manager Component. These statements overlap for v6, and the snapshots do not explain how the two Components relate. Treat the Advanced-flow Component steps as guide-scoped and verify the version-specific route before implementation. [[source-adyen-docs-online-payments-donations-integration-options-advanced-flow]] [[source-adyen-docs-online-payments-upgrade-your-integration-upgrade-to-web-v6]]

## Campaign link rendering

In Web 6.50.0, Donation renders the nonprofit link only for a URL that parses with an HTTP or HTTPS scheme. The campaign information remains visible without a link if the URL is missing or invalid. This controls presentation, not campaign eligibility or donation outcome. [[source-github-adyen-web]]

## December 27, 2026 guide revisions

The December 27 peak-season guide describes Adyen matching donations made through its platform in 2026. The revised guide retains coverage of fees and direct settlement of the full donation to the nonprofit. Keep the matching claim tied to 2026. [[source-adyen-docs-industries-peak-season-giving]]

> [!warning] Contradiction
> **Platforms terminal donations.** In both September and December the one-step flow puts card presentation before the donation prompt, while the API field description places it afterward. The illustrated two-step option combines round-up with one fixed amount. The separate round-up screen shows round-up alone. For `inPerson.donationType` set to `fixedAmountsRoundup`, the API table permits one or two fixed amounts. The illustration sets no maximum. The campaign list example shows 60,000 ms despite the field table’s 5–15 second range and 10-second default. The example alone cannot establish the supported timeout. [[source-adyen-docs-platforms-donations-create-manage-campaigns]]

**Platforms account-holder campaigns.** The overview describes immediate online updates for campaign details and status changes. The management guide discusses timing for Customer Area changes saved to inactive or active campaigns. Neither API editing section specifies PATCH propagation time. September described terminal updates at the next maintenance call, usually overnight. December points to the ordinary terminal configuration process without a schedule. Neither a guaranteed overnight update nor a change in the actual delay follows from that revision. [[source-adyen-docs-platforms-donations]] [[source-adyen-docs-platforms-donations-create-manage-campaigns]]

> [!warning] Contradiction
> The wiki found a field-path discrepancy in the September 15 Checkout v72 TEST reference. A 422 example reports `additionalData.donationAccount` as invalid. This error supplies no alternative request instruction. Both request tables put `donationAccount` at the top level. December 27 omits that 422 example and retains the generic missing-return-URL example. The shorter example set does not establish withdrawal of other flows. [[source-adyen-api-explorer-checkout-latest-post-donations]]
>
> The October 30 wiki summary incorrectly attributed the optional `donationToken` marker to the stored-method example. September’s example uses `paymentMethod.recurringDetailReference` without `donationToken`. Both request tables mark the token optional and require the original transaction’s `donationOriginalPspReference` when the merchant supplies it. Neither explains the optional marker. [[source-adyen-api-explorer-checkout-latest-post-donations]]

Read the donation status separately from the nested payment result. [[source-adyen-api-explorer-checkout-latest-post-donations]]

## Sources

- [[source-adyen-api-explorer-management-latest-post-companies-companyid-nonprofits]] — 2026-11-07-captured Management API v3 TEST POST that lists nonprofits compatible with all supplied account holders for campaign selection; it does not create a nonprofit or campaign.


- [[source-adyen-api-explorer-management-latest-post-companies-companyid-campaignmanagement-donationcampaignid-status-status]] — 2026-11-07-captured Management API v3 TEST campaign status POST, allowing `activate` only from inactive or `end` only from active; the returned campaign state is separate from any donation outcome.


- [[source-adyen-api-explorer-management-latest-patch-companies-companyid-campaignmanagement-donationcampaignid]] — 2026-11-07-captured Management API v3 Test donation-campaign properties PATCH; campaign status uses a separate POST route, incompatible account holders fail validation, and `200` campaign readback is not a donation outcome.


- [[source-adyen-api-explorer-management-latest-delete-companies-companyid-campaignmanagement-donationcampaignid]] — 2026-11-07-captured Management API v3 TEST reference for deleting an inactive company donation campaign; its 503 says temporary campaign-management unavailability does not affect donations.


- [[source-adyen-api-explorer-management-latest-get-companies-companyid-campaignmanagement-accountholders-accountholderid]] — 2026-11-07-captured Management API v3 TEST list of an account holder's donation campaigns under a company, with optional status/pagination filters; a 503 limits campaign management for the account without affecting donations themselves, and readback is not a donation outcome.


- [[source-adyen-api-explorer-management-latest-post-companies-companyid-campaignmanagement]] — 2026-11-07-captured Management API v3 TEST company-path Giving campaign creation contract for online and in-person settings, nonprofit cause and returned campaign identity/status; creation is not activation or donation proof.


- [[source-adyen-api-explorer-payment-latest-post-donate]] — 2026-09-15-captured inactive Payment API v68 `POST /donate` reference for scheduling a separate donation request from an original payment; its response acknowledges receipt for processing, not the donation outcome.


- [[source-adyen-api-explorer-checkout-latest-post-donations]] — 2026-12-27 · The 2026-12-27 Adyen Checkout API v72 test-server reference covers merchant donation requests through POST /donations and distinguishes donation status from the nested payment result.


- [[source-adyen-api-explorer-checkout-latest-post-donationcampaigns]] — 2026-09-15-captured Checkout API v72 POST /donationCampaigns reference for active-campaign discovery, request context, conditional platform store, and optional campaign details.


- [[source-adyen-docs-standard-integration-drop-in-donations]] — 2026-09-15 Standard Drop-in Giving guide for post-payment campaign presentation, donation callbacks, separate DONATION-webhook outcome, and test/live checks.


- [[source-adyen-docs-platforms-donations]] — 2026-12-27 · The 2026-12-27 Adyen for Platforms Giving overview covers account-holder donation campaigns for online and in-person payments.


- [[source-adyen-docs-platforms-in-person-payments-donations-in-person]] — 2026-09-15 Platforms terminal/standalone Giving guide for a separate donation after an eligible sale, campaign and software prerequisites, two-step receipt lookup and merchant `DONATION` webhook outcome.


- [[source-adyen-docs-platforms-online-payments-donations-online]] — 2026-09-15 Platforms API-only online Giving guide for account-holder campaigns, separate donation requests after original payment/token, nonprofit UI and merchant DONATION-webhook outcome; examples do not prove receipt.


- [[source-adyen-docs-platforms-donations-create-manage-campaigns]] — 2026-12-27 · The 2026-12-27 Adyen Giving guide covers online and in-person campaign setup and management for platform account holders through Customer Area or the Management API.


- [[source-adyen-docs-industries-peak-season-giving]] — 2026-12-27 · Adyen Giving’s peak-season guide covers nonprofit campaign selection and donation prompts for in-person and online purchases.


- [[source-adyen-docs-online-payments-donations-integration-options]] — 2026-09-15 Adyen Giving navigation page selecting Sessions versus Advanced online-donation guides by server-side flow and interface category.


- [[source-adyen-docs-point-of-sale-donate]] — 2026-12-27 · The 2026-12-27 Adyen POS Giving guide covers in-store donation campaigns on standalone and Terminal API payment terminals.


- [[source-adyen-docs-online-payments-donations-terms-and-conditions]] — Giving page requiring display of the partner nonprofit's Privacy Policy and Terms and Conditions, with flexible presentation and an illustrative fill-in template (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-online-payments-donations-testing]] — Adyen Giving test-and-live verification guide (webpage snapshot, 2026-09-15) for campaign activation, donation fixtures or live donation, and outcome checks.


- [[source-adyen-docs-online-payments-donations]] — Giving overview for nonprofit and campaign setup, eligibility, donation options, campaign lifecycle, and terms (webpage snapshot, 2026-09-15).

- [[source-adyen-docs-online-payments-donations-integration-options-sessions-flow]] — 2026-09-15 Adyen webpage guide to Web Drop-in and Components donations using Sessions, optional UI callbacks and the merchant `DONATION` webhook.

- [[source-adyen-docs-online-payments-donations-integration-options-advanced-flow]] — Adyen Advanced-flow donations guide for Web Components and API-only presentation, prerequisites, campaign/request flow, and webhook outcome (webpage snapshot, 2026-09-15).
- [[source-adyen-docs-online-payments-upgrade-your-integration-upgrade-to-web-v6]] — Web v5-to-v6 migration guide; Step 8 requires the Giving Campaign Manager Component from v6 onward (webpage snapshot, 2026-09-15).
