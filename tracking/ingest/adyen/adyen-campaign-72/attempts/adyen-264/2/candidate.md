---
title: "Adyen PaymentMethodVariant Reference"
type: source
date_ingested: 2026-10-12
original_format: webpage
canonical_url: "https://docs.adyen.com/development-resources/paymentmethodvariant"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/development-resources/paymentmethodvariant/2026-12-27.md"
  - "adyen/docs/development-resources/paymentmethodvariant/2026-09-15.md"
tags: [adyen, payment-methods, variants, management-api]
---

## Overview

Adyen distinguishes the payment method type you send in the type field of POST /merchants/{merchantId}/paymentMethodSettings from the detailed transaction variant Adyen determines from the shopper’s payment details. Some values, such as visa, serve both roles. Configuration can produce unlisted variants (2026-12-27, lines 16–27 and 54–56).

## Key takeaways

Standard webhooks include additionalData.paymentMethodVariant when you enable Include Subvariant. Variants also appear in Terminal API AdditionalResponse and onBinLookup results. You can send variants in allowedPaymentMethods and blockedPaymentMethods on POST /payments and in the paymentMethod rule field on POST /merchants/{merchantId}/splitConfigurations (lines 30–35).

GET /merchants/{merchantId}/paymentMethodSettings can return wallet variants Adyen adds for each added card scheme. For a merchant-account wallet, omitting storeId returns the wallet and stores’ variants. Specifying storeId returns that store’s variants without the merchant-account wallet. A wallet added at the selected store appears alongside its variants (lines 37–50).

Check the Management API type table for channel-specific conditions. Platforms and Managed model users have separate support lists. The API can retrieve MB WAY POS (mbway_pos) once active in Customer Area but cannot add it (lines 461–467 and 496–497).

> [!warning] Contradiction
> Conflict in the documented BLIK channel indicators. The 2026-09-15 Management API table marked ecommerce only (line 440). The 2026-12-27 table marks both ecommerce and POS (line 480). This establishes a documentation change without establishing a rollout date or merchant eligibility.
> 
> The 2026-09-15 guide described returned transaction variants and labeled the Management API table as variants available when adding methods (lines 16–18 and 423–428). The 2026-12-27 guide distinguishes setup types from detailed variants, identifies request and response fields, explains wallet retrieval by storeId and directs platforms and Managed model users to separate support lists (lines 16–56 and 461–467). September listed ecommerce mbway (line 456). December retains it and adds mbway_pos with an explicit retrieval-only exception to the general guidance at line 56 (lines 496–497).
> 
> PayTo already appeared as a transaction variant on 2026-09-15 (line 382). On 2026-12-27 it also has an ecommerce-only Management API row for AUD (lines 420 and 509). Afterpay retains additional parameters, separate requests per currency and AUD, CAD, EUR, GBP, NZD and USD. December adds the requirement for a monitored customer support address in afterpayTouch.supportEmail and excludes placeholder, no-reply, internal and personal addresses (2026-09-15, line 432, 2026-12-27, line 472). Both captures retain configuration-dependent variants, ACH approval and the France-only store condition for Cartes Bancaires (2026-09-15, lines 18, 430 and 441, 2026-12-27, lines 54, 470 and 481).
> 
> Replace the Adyen Payment Method Variants concept overview with the following paragraph.
> 
> Adyen determines a transaction’s payment method variant from the shopper’s payment details. Configuration can yield additional variants. To add a payment method through POST /merchants/{merchantId}/paymentMethodSettings, send a payment method type such as applepay in the type field. Adyen can return a more detailed variant such as mc_applepay. Some values, including visa, serve both roles. The Management API table lists payment method types with channel-specific conditions. The API can retrieve MB WAY POS (mbway_pos) when active in Customer Area but cannot add it. A returned variant alone does not establish merchant eligibility.

## Related

- [[adyen]] · [[adyen-payment-method-variants]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's `PaymentMethodVariant` reference maps `paymentMethodVariant` values to the payment method type used in a transaction. The listed values are not exhaustive: Adyen says other variants can be returned depending on configuration. The same snapshot also contains a separate Management API table of payment method variants available when **adding** a method, with distinct ecommerce and point-of-sale columns and method-specific notes. A transaction's returned variant is a classification; it does not by itself establish that a merchant can add or offer that method.

### Key takeaways · 2026-09-15

- The reference groups card-network, wallet and other method variants in tables, including card subtype and wallet-on-card variants. Preserve exact case and spelling when matching a returned value; use the raw table for a particular code rather than treating the list as a closed enum.
- The `## Management API` table is about adding payment methods through the Management API. Its ecommerce/POS indicators and notes vary by method; some rows specify extra parameters, shopper interaction, currencies, approval or regional limits. Check the relevant row and linked method/API documentation for an actual setup decision. The snapshot is documentation, not evidence of merchant enablement or live availability.

### Detail locators · 2026-09-15

- `## American Express` through `## Others`: transaction `paymentMethodVariant` names and descriptions, including card subtype and ecommerce/POS variants.
- `## Management API`: adding-method variants, ecommerce versus point-of-sale columns, and row-specific conditions. For example, the ACH Direct Debit row notes approval, and the Cartes Bancaires row limits support to stores in France.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-payment-method-variants]]

## Raw Sources

- [[raw/adyen/docs/development-resources/paymentmethodvariant/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/development-resources/paymentmethodvariant/2026-09-15|Adyen PaymentMethodVariant webpage snapshot (2026-09-15)]]
