---
title: "Adyen Payment Method Variants"
type: concept
category: technology
tags: [adyen, payment-methods, variants]
---

## Overview

Adyen distinguishes a setup type from a transaction variant. Send the type in `type` on `POST /merchants/{merchantId}/paymentMethodSettings`. Adyen determines the detailed transaction variant from the shopper’s payment details. Some values, such as `visa`, serve both roles. Configuration can yield additional variants. [[source-adyen-docs-development-resources-paymentmethodvariant]]

> [!warning] Contradiction
> The September 15, 2026 guide called the setup table a list of variants. The December 27 guide lists payment method types with channel-specific conditions. For example, the Management API can retrieve `mbway_pos` once active in Customer Area but cannot add it. The BLIK entry changed from ecommerce only to ecommerce and POS. A table entry does not establish merchant eligibility. [[source-adyen-docs-development-resources-paymentmethodvariant]]

## December 27, 2026 guide revisions

> [!warning] Contradiction
> For merchant payment-method setup, the November 5 Management v3 TEST POST request table required `processingType` within each of `accel`, `nyce`, `pulse` and `star`. December 27 makes it optional there and recommends omission for setup covering all transaction types. The wiki previously described setup too broadly. The POST table’s use of “variant” for `type` does not make every transaction variant available for setup. [[source-adyen-api-explorer-management-latest-post-merchants-merchantid-paymentmethodsettings]]
>
> The earlier wiki also inferred a PATCH reset from the documented country and currency defaults. Neither capture specifies how omitting those fields affects existing restrictions. Neither PATCH request table establishes a top-level `type` field. [[source-adyen-api-explorer-management-latest-patch-merchants-merchantid-paymentmethodsettings-paymentmethodid]]
>
> In both POST captures the JCB parent description exempts merchants outside Japan, yet the child row requires a ten-digit MID in Canada, Australia and New Zealand for `gatewayContract` or `paymentDesignatorContract`. Neither resolves that discrepancy. [[source-adyen-api-explorer-management-latest-post-merchants-merchantid-paymentmethodsettings]]

For the same four networks, the December 27 GET response adds optional `networkProcessingMode`. With `auth`, manual capture of the funds is required unless automatic capture is configured for the transaction. With `sale`, capture occurs automatically at authorization. The response field is distinct from `processingType`. [[source-adyen-api-explorer-management-latest-get-merchants-merchantid-paymentmethodsettings]]

## Sources

- [[source-adyen-api-explorer-management-latest-patch-merchants-merchantid-paymentmethodsettings-paymentmethodid]] — 2026-12-27 · The 2026-12-27 Adyen Management API v3 TEST reference documents how an authorized caller updates merchant payment-method settings through PATCH /merchants/{merchantId}/paymentMethodSettings/{paymentMethodId}.

> [!warning] Contradiction
> The November 5 and December 27 PATCH introductions make additional details conditional on method type. The earlier wiki inferred a top-level `type` request field. Neither request table establishes whether that field is accepted or required. [[source-adyen-api-explorer-management-latest-patch-merchants-merchantid-paymentmethodsettings-paymentmethodid]]


- [[source-adyen-api-explorer-management-latest-get-merchants-merchantid-paymentmethodsettings]] — 2026-12-27 · The 2026-12-27 Adyen Management API v3 TEST reference documents GET /merchants/{merchantId}/paymentMethodSettings for listing a merchant account’s payment method settings and statuses.


- [[source-adyen-api-explorer-management-latest-post-merchants-merchantid-paymentmethodsettings]] — 2026-12-27 · The 2026-12-27 Adyen Management API v3 TEST reference documents how callers request a payment method for a merchant account through POST /merchants/{merchantId}/paymentMethodSettings.


- [[source-adyen-docs-development-resources-paymentmethodvariant]] — 2026-12-27 · Adyen’s PaymentMethodVariant reference distinguishes Management API setup types from transaction variants and explains wallet variants such as mc_applepay in settings responses.
