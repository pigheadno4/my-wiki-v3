---
title: "Adyen Adobe Commerce payment-method setup"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/plugins/adobe-commerce/set-up-the-payment-methods-in-adobe-commerce"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/plugins/adobe-commerce/set-up-the-payment-methods-in-adobe-commerce/2026-12-27.md"
  - "adyen/docs/plugins/adobe-commerce/set-up-the-payment-methods-in-adobe-commerce/2026-09-15.md"
tags: [adyen, adobe-commerce, payment-methods, checkout-configuration]
---

## Overview

The 2026-12-27 guide covers payment-method setup in the Adyen Adobe Commerce plugin. Add methods in Customer Area first, then set Payment methods enabled to Yes in Adobe Commerce to retrieve and enable them for checkout. Some methods need further configuration (lines 19–37).

## Key takeaways

Visa requires both showing and requiring the holder-name field. Installments have limited regional availability and require per-card setup if enabled (lines 41–61). Gift-card refund strategies cover mixed-method payments. Headless gift cards need additional setup (lines 70–76). If the headless frontend URL differs from the store base URL, set Payment Origin URL to the origin loading the 3D Secure Component (lines 94–96).

Match PayPal Express phone requirements across PayPal Business and Adobe Commerce. For PayPal HUF payments, rounded line items must total the rounded transaction amount or PayPal rejects the transaction (lines 111–121).

Admin Pay by Link requires Customer Area permissions. Plugin cron closes unfinished orders if shoppers do not complete payment (lines 138–154). For MOTO, request a merchant account in Customer Area with the reason “MOTO transactions”, then configure the account, keys and Test or Live mode after creation (lines 167–176).

Giving defaults on and displays active Customer Area campaigns. Shopper-selected donations use the original payment method (lines 189–193).

> [!info] Documentation changes
> On 2026-09-15, line 167 required a MOTO merchant account and linked to request instructions. On 2026-12-27, line 167 tells merchants to enter “MOTO transactions” as the reason when requesting the account in Customer Area. Both captures require account creation before plugin configuration and specify the account name, Client Key, API Key and Test or Live mode (lines 169–176 in each). The new wording does not establish when the request procedure began or guarantee approval. Other internal links became absolute without changing the setup instructions. The 2026-10-16 wiki summary overstated the PayPal Express warning by extending the order-creation risk to any phone-setting mismatch. Both 2026-09-15 line 111 and 2026-12-27 line 111 require matching settings but describe that risk specifically when Adobe Commerce requires a number and PayPal Express omits it because PayPal Business makes it optional. The earlier wiki also understated the HUF consequence. Both captures distinguish a possible rounding discrepancy from PayPal’s rejection when a discrepancy occurs (2026-09-15 lines 119–121 and 2026-12-27 lines 119–121).

## Related

- [[adyen]] · [[adyen-magento2]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen webpage describes configuring payment methods and their checkout presentation in the Adobe Commerce plugin's admin panel. A method must first be added in Adyen Customer Area, then enabled in Adobe Commerce to render it in checkout. The page's configuration descriptions do not establish current merchant eligibility, successful payment, capture or settlement. See [[adyen]] and [[adyen-magento2]]. The retained [[source-github-adyen-magento2]] is a separate exact-version repository baseline; this webpage does not pin a plugin release.

### Key takeaways · 2026-09-15

- The general **Payment methods enabled** setting retrieves methods already added in Customer Area. Availability and rendering remain method- and account-dependent. For card checkout, the guide says **Visa support requires both showing and requiring the holder-name field**. Installments are limited by country/region and need per-card rules when enabled.
- Alternative-method settings include a gift-card refund strategy for mixed-method payments, a configurable country used to determine methods shown (defaulting to shopper billing address), locale, Boleto settings and Apple Pay domain-association download. Headless gift cards have extra steps in the linked headless guide. These are configuration choices, not proof of a specific refund allocation or available method in a live checkout.
- Online checkout return-path fields differ from **headless** Payment Origin URL, Payment Return URL and Customer Success Redirect Path. If the headless frontend origin differs from the Adobe Commerce base URL, set the origin where the 3D Secure Component loads. A success redirect path or Order Increment ID parameter is navigation configuration, not payment confirmation.
- Express module settings include placement options and Apple Pay button color. For **PayPal Express**, PayPal Business and Adobe Commerce phone-number requirements must agree; a mismatch can prevent order creation. For HUF PayPal transactions, the guide says transaction and line-item amounts must round to whole amounts and add up, or PayPal may reject the transaction after Adyen rounding causes a discrepancy.
- **Admin orders** are separate paths. Pay by Link requires Customer Area link-creation permissions and remains unfinished until the shopper follows the link and pays; the guide says plugin cron closes unfinished orders. MOTO requires a MOTO merchant account and related Client/API keys with Test or Live mode selection. Neither setup creates a paid order by itself.
- **Giving** is described as enabled by default, using active Customer Area campaigns and fixed-amount or round-up post-checkout donations; a shopper choice would charge the same method used for the original transaction. The page routes stored payment methods to a separate tokenization guide and gives testing/go-live links. It states no capture configuration, token-consent contract or live donation outcome.

### Detail locators · 2026-09-15

- Customer Area prerequisite and plugin enablement: pinned raw lines 19–37.
- Card holder-name, installments and alternative-method settings: pinned raw lines 39–76.
- Online versus headless return/origin fields: pinned raw lines 78–96.
- Express placement, PayPal phone mismatch and HUF amounts: pinned raw lines 98–121.
- In-person/admin order, Pay by Link permissions and MOTO account/credential steps: pinned raw lines 123–185.
- Giving defaults/campaigns, separate tokenization route and test/go-live pointers: pinned raw lines 187–213.

### Related · 2026-09-15

- [[adyen-magento2]] — Adobe Commerce plugin concept and version boundary.
- [[source-adyen-docs-plugins-adobe-commerce-headless-integration]] — headless checkout route for separate gift-card steps.
- [[source-github-adyen-magento2]] — independently versioned implementation evidence.

## Raw Sources

- [[raw/adyen/docs/plugins/adobe-commerce/set-up-the-payment-methods-in-adobe-commerce/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/plugins/adobe-commerce/set-up-the-payment-methods-in-adobe-commerce/2026-09-15|Adyen payment-method setup guide, captured 2026-09-15]]
