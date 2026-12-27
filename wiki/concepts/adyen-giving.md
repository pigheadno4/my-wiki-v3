---
title: "Adyen Giving"
type: concept
category: technology
tags: [adyen, giving, donations, checkout]
---

## Overview

Adyen Giving lets a shopper make a separate donation transaction using the payment method used for an original purchase. The captured Advanced-flow guide covers fixed-amount and round-up donations through either Web Components or a merchant-built API-only form.



## In-person terminal route

For Adyen POS Giving, a merchant runs a Customer Area campaign for an onboarded nonprofit and selected merchant accounts/stores. After an eligible in-store purchase, the terminal initiates a separate donation using the original payment method; Adyen says the full donation settles directly to the nonprofit's bank account with Adyen covering fees. One-step uses one shopper card presentation but remains two transactions; two-step uses two presentations and can expose a donation receipt through Terminal API transaction status. Donation outcome belongs to the merchant `DONATION` webhook, not the purchase `PaymentResponse`; donations cannot complete offline even when the purchase uses offline processing. Terminal software/model, region/currency, method and nonprofit gates remain in the POS source. This route is separate from Web Components, Sessions and Advanced online Giving flows. [[source-adyen-docs-point-of-sale-donate]]
## Advanced-flow routes

The Web Components route presents the Giving Component after the original payment. The API-only route lets the merchant present a donation option before or after checkout, then sends the donation request after the original payment is authorized; a post-checkout request follows shopper confirmation. Both routes depend on supported payment methods, an active campaign, the documented Customer Area role and webhooks, and their stated minimum integration versions. The Adyen Giving merchant `DONATION` webhook provides the donation outcome; iDEAL delivery may take a day or more. The 2026-09-15 guide's Web Components sequence also points to Sessions-flow setup despite its Advanced-flow heading, so exact implementation steps require route-specific verification.

## Sessions-flow routes

The 2026-09-15 Sessions guide covers Web Drop-in and Components on Web v6.36.0 or later with Checkout API v72 or later. After a successful original payment, an eligible shopper can be shown an active donation campaign; the UI handles the separate donation flow without donation-specific `/sessions` parameters. Optional `donation` configuration carries client callbacks, while the Adyen Giving merchant `DONATION` webhook provides the donation outcome. Components can place the donation form in a separate container by disabling `autoMount`; Drop-in manages its form in the Drop-in container. The separate Advanced-flow guide's Component sequence points into Sessions setup, so its explicit API steps should not be read as this Sessions route.

## Web version boundary

The captured Advanced-flow guide lists Web Components v5.0.0 or later and describes a Giving Component. The separate Web v6 upgrade guide says that from v6 onward an Adyen Giving integration must use the Giving Campaign Manager Component. These statements overlap for v6, and the snapshots do not explain how the two Components relate. Treat the Advanced-flow Component steps as guide-scoped and verify the version-specific route before implementation. [[source-adyen-docs-online-payments-donations-integration-options-advanced-flow]] [[source-adyen-docs-online-payments-upgrade-your-integration-upgrade-to-web-v6]]

## Campaign link rendering

In Web 6.50.0, Donation renders the nonprofit link only for a URL that parses with an HTTP or HTTPS scheme. The campaign information remains visible without a link if the URL is missing or invalid. This controls presentation, not campaign eligibility or donation outcome. [[source-github-adyen-web]]

## Sources

- [[source-adyen-api-explorer-management-latest-post-companies-companyid-nonprofits]] — 2026-11-07-captured Management API v3 TEST POST that lists nonprofits compatible with all supplied account holders for campaign selection; it does not create a nonprofit or campaign.


- [[source-adyen-api-explorer-management-latest-post-companies-companyid-campaignmanagement-donationcampaignid-status-status]] — 2026-11-07-captured Management API v3 TEST campaign status POST, allowing `activate` only from inactive or `end` only from active; the returned campaign state is separate from any donation outcome.


- [[source-adyen-api-explorer-management-latest-patch-companies-companyid-campaignmanagement-donationcampaignid]] — 2026-11-07-captured Management API v3 Test donation-campaign properties PATCH; campaign status uses a separate POST route, incompatible account holders fail validation, and `200` campaign readback is not a donation outcome.


- [[source-adyen-api-explorer-management-latest-delete-companies-companyid-campaignmanagement-donationcampaignid]] — 2026-11-07-captured Management API v3 TEST reference for deleting an inactive company donation campaign; its 503 says temporary campaign-management unavailability does not affect donations.


- [[source-adyen-api-explorer-management-latest-get-companies-companyid-campaignmanagement-accountholders-accountholderid]] — 2026-11-07-captured Management API v3 TEST list of an account holder's donation campaigns under a company, with optional status/pagination filters; a 503 limits campaign management for the account without affecting donations themselves, and readback is not a donation outcome.


- [[source-adyen-api-explorer-management-latest-post-companies-companyid-campaignmanagement]] — 2026-11-07-captured Management API v3 TEST company-path Giving campaign creation contract for online and in-person settings, nonprofit cause and returned campaign identity/status; creation is not activation or donation proof.


- [[source-adyen-api-explorer-payment-latest-post-donate]] — 2026-09-15-captured inactive Payment API v68 `POST /donate` reference for scheduling a separate donation request from an original payment; its response acknowledges receipt for processing, not the donation outcome.


- [[source-adyen-api-explorer-checkout-latest-post-donations]] — 2026-09-15-captured Checkout API v72 test-server donation request/response reference for token or stored-method examples, conditional original-payment identity, donation status and nested payment result; merchant `DONATION` webhook remains the Giving outcome route.


- [[source-adyen-api-explorer-checkout-latest-post-donationcampaigns]] — 2026-09-15-captured Checkout API v72 POST /donationCampaigns reference for active-campaign discovery, request context, conditional platform store, and optional campaign details.


- [[source-adyen-docs-standard-integration-drop-in-donations]] — 2026-09-15 Standard Drop-in Giving guide for post-payment campaign presentation, donation callbacks, separate DONATION-webhook outcome, and test/live checks.


- [[source-adyen-docs-platforms-donations]] — 2026-09-15 Platforms Giving overview for account-holder campaigns, separate online/POS donations, nonprofit settlement model, eligibility, lifecycle and terminal-version gates; no observed donation outcome.


- [[source-adyen-docs-platforms-in-person-payments-donations-in-person]] — 2026-09-15 Platforms terminal/standalone Giving guide for a separate donation after an eligible sale, campaign and software prerequisites, two-step receipt lookup and merchant `DONATION` webhook outcome.


- [[source-adyen-docs-platforms-online-payments-donations-online]] — 2026-09-15 Platforms API-only online Giving guide for account-holder campaigns, separate donation requests after original payment/token, nonprofit UI and merchant DONATION-webhook outcome; examples do not prove receipt.


- [[source-adyen-docs-platforms-donations-create-manage-campaigns]] — 2026-09-15 platform account-holder Giving campaign setup and lifecycle guide for Customer Area and Management API, channel-specific configuration, eligibility and one-way status transitions.


- [[source-adyen-docs-industries-peak-season-giving]] — 2026-09-15 peak-season Giving overview for nonprofit campaign selection, in-person terminal prompt versus online donation request, and channel-support navigation.


- [[source-adyen-docs-online-payments-donations-integration-options]] — 2026-09-15 Adyen Giving navigation page selecting Sessions versus Advanced online-donation guides by server-side flow and interface category.


- [[source-adyen-docs-point-of-sale-donate]] — Adyen POS Giving guide (2026-09-15 webpage snapshot) for terminal campaigns, distinct purchase/donation transactions, nonprofit settlement, eligible methods/models and outcome webhook.


- [[source-adyen-docs-online-payments-donations-terms-and-conditions]] — Giving page requiring display of the partner nonprofit's Privacy Policy and Terms and Conditions, with flexible presentation and an illustrative fill-in template (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-online-payments-donations-testing]] — Adyen Giving test-and-live verification guide (webpage snapshot, 2026-09-15) for campaign activation, donation fixtures or live donation, and outcome checks.


- [[source-adyen-docs-online-payments-donations]] — Giving overview for nonprofit and campaign setup, eligibility, donation options, campaign lifecycle, and terms (webpage snapshot, 2026-09-15).

- [[source-adyen-docs-online-payments-donations-integration-options-sessions-flow]] — 2026-09-15 Adyen webpage guide to Web Drop-in and Components donations using Sessions, optional UI callbacks and the merchant `DONATION` webhook.

- [[source-adyen-docs-online-payments-donations-integration-options-advanced-flow]] — Adyen Advanced-flow donations guide for Web Components and API-only presentation, prerequisites, campaign/request flow, and webhook outcome (webpage snapshot, 2026-09-15).
- [[source-adyen-docs-online-payments-upgrade-your-integration-upgrade-to-web-v6]] — Web v5-to-v6 migration guide; Step 8 requires the Giving Campaign Manager Component from v6 onward (webpage snapshot, 2026-09-15).
