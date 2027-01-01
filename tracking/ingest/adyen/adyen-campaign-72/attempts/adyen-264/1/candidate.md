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

Adyen distinguishes the payment method type you send in the type field of POST /merchants/{merchantId}/paymentMethodSettings from the detailed variant Adyen determines from the shopper’s payment details. Some values, such as visa, serve both purposes. The variant tables are nonexhaustive and depend on configuration (2026-12-27, lines 16–27 and 54–459).

## Key takeaways

Standard webhooks include additionalData.paymentMethodVariant when you enable Include Subvariant. Variants also appear in Terminal API AdditionalResponse and onBinLookup results. You can send variants in allowedPaymentMethods and blockedPaymentMethods on POST /payments and in the paymentMethod rule field on POST /merchants/{merchantId}/splitConfigurations (lines 30–35).

GET /merchants/{merchantId}/paymentMethodSettings can return wallet variants that Adyen adds for each added card scheme. For a merchant-account wallet, omitting storeId returns the wallet and stores’ variants. Supplying storeId returns that store’s variants without the merchant-account wallet. A wallet added at that store appears alongside its variants when you specify that storeId (lines 37–50).

Check each Management API row for channel and setup conditions. Platforms and Managed model users have separate support lists. MB WAY POS (mbway_pos) is retrievable once active in Customer Area and cannot be added through the API (lines 461–467 and 496–497).

> [!info] Documentation changes
> The 2026-09-15 guide described returned transaction variants and labeled its Management API table as variants available when adding methods (lines 16–18 and 423–428). The 2026-12-27 guide distinguishes setup types from variants, explains request fields and wallet retrieval by storeId, and directs platforms and Managed model users to their respective lists (lines 16–56 and 461–467). The general reference to types you can send at line 56 has an explicit exception. September listed ecommerce mbway only (line 456). December retains it and adds a POS row for mbway_pos, which the API can retrieve once active in Customer Area but cannot add (lines 496–497). BLIK gains a POS check alongside ecommerce (September line 440, December line 480). PayTo was already a transaction variant (September line 382) and now has an ecommerce-only Management API row for AUD (December lines 420 and 509). Afterpay retains additional parameters, separate requests per currency and AUD, CAD, EUR, GBP, NZD and USD. December adds a monitored customer support email requirement and excludes placeholder, no-reply, internal and personal addresses (September line 432, December line 472). Both captures retain configuration-dependent variants, ACH approval and the France-only store condition for Cartes Bancaires (September lines 18, 430 and 441, December lines 54, 470 and 481). These documentation changes establish neither a rollout date nor merchant eligibility.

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
