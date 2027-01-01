---
title: "Adyen Surcharging"
type: concept
category: technology
tags: [adyen, online-payments, surcharge, cards, compliance]
---



## POS methods and boundary

Adyen's point-of-sale surcharge guide describes configuration-based rules at account, store, or terminal scope and dynamic surcharges calculated by the merchant or a third party for an integrated payment request. Standalone terminals support configuration-based surcharges only. When both methods are present, a dynamic request amount overrides the configured surcharge; they are not added together. The POS guide excludes surcharge plus DCC on one transaction, and its terminal confirmation screen is unavailable in the Mobile solution, where another disclosure form remains necessary. These POS methods and their hardware/settings boundaries are separate from online API-only card surcharging.
## Definition

Adyen’s December 27 online guide covers API-only card integrations using raw, encrypted or stored card details. The merchant server retrieves card characteristics through `/cardDetails`, determines eligibility and calculates the surcharge. The checkout page displays the amount before the shopper proceeds. The server then submits `surcharge.value` while setting `amount.value` to the original amount plus the surcharge.



## In-person configuration-based surcharge

Adyen's separate point-of-sale guide configures automatic surcharge rules through Management API terminal settings at company, merchant-account, store or terminal scope for eligible Terminal API, Tap to Pay Mobile, or standalone solutions. The ordered rules use the first matching brand, funding-source, issuer-country, currency and optional commercial-card condition; fixed amounts and caps use minor units. The commercial-card check is unavailable on Mobile solutions and when a terminal is offline. Tap to Pay has no surcharge confirmation screen and requires Support-enabled single tap plus another form of disclosure. From terminal software v1.117, configured rules also cover MOTO/MKE, creating a double-surcharge risk when the merchant already charges those flows separately. Firmware gates, hardware exclusions, credential roles and applicable legal/scheme constraints remain qualified in the linked 2026-09-15 source; configuration is not proof of current eligibility or payment outcome. [[source-adyen-docs-point-of-sale-surcharge-configuration]]
## Compliance and lifecycle boundaries

The feature does not automate global compliance enforcement. The retained snapshot says schemes require signage that tells customers which payment methods are subject to surcharges and the related costs, such as the surcharge percentage. Surcharging remains subject to applicable legal, regulatory, local, and card-scheme rules; the snapshot gives EEA-issued consumer cards in the EEA and US debit cards as examples where surcharging is not allowed. These statements are snapshot evidence, not exhaustive or current legal advice, and current scheme and local rules require verification.

The guide says surcharges cannot be applied to authorization adjustments or overcaptures, and the surcharge cannot exceed the amount disclosed at purchase. Capture and refund requests for a surcharged transaction use the full amount including the surcharge. Documentation and API examples do not prove current availability, merchant eligibility, production enablement, compliant configuration, or transaction success.

> [!warning] Contradiction
> **Online scope.** September 15 described a pilot. December 27 adds stored cards and lists Canada, Europe, Great Britain, New Zealand and the United States. The missing pilot label does not establish individual eligibility or a rollout date. The online guide says the main Australian card networks no longer permit surcharging. The separate compliance guide below keeps prospective wording. Verify applicability before charging.
>
> **Stored cards.** The `API tokenise payment details` role applies when sending `storedPaymentMethodId` to `/cardDetails`. For stored-card one-click payments include the encrypted CVC unless `skipCvcForOneClick` is enabled. Never store the CVC. [[source-adyen-docs-online-payments-surcharge]]

## December 27, 2026 guide revisions

The September 15 guide attributed the Australian no-surcharge announcement to the main card networks. The December 27 guide attributes it to AusPayNet. Both give October 1, 2026 for the listed networks and card types. The December wording remains prospective and does not establish implementation or automatic enforcement by Adyen. [[source-adyen-docs-development-resources-surcharge-compliance]]

> [!warning] Contradiction
> **Platforms dynamic surcharges.** In both September and December the platform obtains the calculation from its own system or a third party, then submits the Terminal API payment request itself. The guide suggests considering skipping card acquisition in Australia and says Mobile solutions lack acquisition support. Its documented payment request still requires an acquisition timestamp and transaction ID. The guide gives no alternative for that gap. Provide separate disclosure on Mobile or when hiding the confirmation screen. The December guide directs the platform to check the terminal settings PATCH response and allow time for the settings to take effect. A successful response alone cannot confirm activation at the terminal. [[source-adyen-docs-platforms-in-person-payments-surcharge-dynamic]]

## Sources

- [[source-adyen-docs-marketplaces-surcharge]] — 2023-modified, 2026-09-15-captured Marketplace-path pilot online-card surcharge guide for user/liable booking, API-only eligibility, compliance limits, split-field example discrepancy and transfer/report reconciliation.


- [[source-adyen-docs-platforms-in-person-payments-surcharge-configuration]] — 2026-09-15 Platforms guide to automatic in-person surcharge rules and a single user-balance-account `Surcharge` split item in a Terminal API payment request.


- [[source-adyen-docs-platforms-in-person-payments-surcharge-dynamic]] — 2026-12-27 · The December 27, 2026 Adyen for Platforms guide explains how to submit a dynamic in-person surcharge through Terminal API and direct it to one of the platform user's balance accounts.


- [[source-adyen-docs-point-of-sale-surcharge]] — Adyen POS website overview of configuration-based and dynamic surcharge methods, device/region limits, disclosure, DCC exclusion, and optional reporting (2026-09-15 snapshot).


- [[source-adyen-docs-point-of-sale-surcharge-configuration]] — Adyen in-person Management API surcharge-configuration guide captured 2026-09-15 for scope, rule precedence, feature gates, disclosure and MOTO/MKE opt-out


- [[source-adyen-docs-point-of-sale-surcharge-dynamic]] — Adyen Docs website guide to merchant-calculated Terminal API POS surcharge, card acquisition, confirmation/disclosure and response fields (2026-09-15 snapshot).


- [[source-adyen-docs-development-resources-surcharge-compliance]] — 2026-12-27 · Adyen’s 2026-12-27 surcharge compliance guide covers merchant and platform responsibilities for API-only ecommerce and configured in-person surcharges.


- [[source-adyen-docs-online-payments-surcharge]] — 2026-12-27 · Adyen’s December 27, 2026 guide covers API-only online card surcharges for new card details and stored-card one-click payments.
