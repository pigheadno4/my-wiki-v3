---
title: "Adyen Marketplaces: Manage payment methods through API"
type: source
date_ingested: 2026-10-21
original_format: webpage
canonical_url: "https://docs.adyen.com/marketplaces/payment-methods/manage-payment-methods/api"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/marketplaces/payment-methods/manage-payment-methods/api/2026-12-27.md"
  - "adyen/docs/marketplaces/payment-methods/manage-payment-methods/api/2026-09-15.md"
tags: [adyen, marketplaces, platforms, payment-methods, management-api]
---

## Overview

The 2026-12-27 Adyen Marketplaces guide covers listing, reading and updating payment methods configured for a merchant account through the Management API. The marketplace needs an online payments integration with a checkout UI and the Management API—Payment methods read and write role on its credential. Methods must support the currency and integration. External factors can delay availability. Adyen recommends requesting methods at least a day before opening (lines 19–37).

## Key takeaways

GET /merchants/{merchantId}/paymentMethodSettings returns up to 10 methods per page by default. Set pageSize for up to 100. If pagesTotal exceeds 1, advance pageNumber until you find the configuration or exhaust the pages (lines 39–45).

For currency changes, identify the configuration ID and, for a store-level configuration, verify the intended store in storeIds. GET /merchants/{merchantId}/paymentMethodSettings/{paymentMethodId} to inspect currencies. Leave an empty list unchanged to retain all supported currencies. Otherwise, PATCH the same path with the complete desired list of supported currencies. A nonempty list excludes omitted currencies. An empty list restores all supported currencies without disabling the method. Repeat GET to verify the exact list or an empty result for all supported currencies (lines 240–242, 696–740).

PATCH also accepts countries and enabled. Empty countries selects all supported countries. Setting enabled to false disables the method. Disabled methods are automatically deleted after 90 days (lines 419–431).

> [!info] Documentation changes
> On 2026-09-15, SDK examples included pageSize and pageNumber, but the list instructions gave no page limits or traversal rule (lines 37–50, 83–87, 157–165). On 2026-12-27, the guide specifies up to 10 methods per page by default, up to 100 with pageSize and how to advance pageNumber when pagesTotal exceeds 1 (lines 39–45). Both captures describe merchant-account GET and PATCH operations, empty lists covering all supported countries or currencies, and automatic deletion after 90 days disabled (2026-09-15 lines 203–205, 351–363 and 2026-12-27 lines 240–242, 419–431). The earlier Visa example showed EUR and USD together without explaining replacement (2026-09-15 lines 365–385, 575–593). The same example remains (2026-12-27 lines 433–454, 676–694). The new currency instructions explain how to select the configuration, check storeIds where applicable, replace the entire currency list and verify it by GET (2026-12-27 lines 696–740). These clarifications do not establish when API behavior changed.

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15-captured [[adyen]] Marketplaces guide uses the **Management API at merchant-account level** to list configured payment methods, read one method's details, and update an existing method's enabled state, country/region or currency settings. It is configuration guidance, not proof that a method is approved, available to shoppers, or used in a successful payment. [[adyen-platforms]]

### Requirements and API route · 2026-09-15

- The guide requires an **online payments integration with checkout UI** and a Management API credential with **Management API—Payment methods read and write** role. Only methods supported for the merchant's currency and integration may be configured. The source warns that external factors can delay availability; methods **typically** appear within a day and it recommends requesting them at least one day before opening. This timing is advice, not an activation SLA. See [[raw/adyen/docs/marketplaces/payment-methods/manage-payment-methods/api/2026-09-15|raw lines 26–35]].
- At merchant level, GET `/merchants/{merchantId}/paymentMethodSettings` lists configured methods; GET `/merchants/{merchantId}/paymentMethodSettings/{paymentMethodId}` retrieves one. PATCH on the latter path updates its settings. The examples use the **TEST** `management-test.adyen.com/v3` endpoint and dated library snippets, not an account-specific operation. See [[raw/adyen/docs/marketplaces/payment-methods/manage-payment-methods/api/2026-09-15|raw lines 37–56, 203–216, 351–376]].
- The PATCH field table lists optional `countries`, `currencies` and `enabled`. An **empty** country or currency list means all countries/currencies **supported by that payment method**, not unrestricted global coverage. `enabled=false` disables it; the page states that **disabled payment methods are automatically deleted after 90 days**, a material lifecycle effect. The test Visa sample sends `countries=[NL, US]` and `currencies=[EUR, USD]`; it does not send `enabled`, while the sample response reports `enabled=true`. These samples illustrate settings, not method activation or transaction success. See [[raw/adyen/docs/marketplaces/payment-methods/manage-payment-methods/api/2026-09-15|raw lines 351–390, 575–593]].

### Detail locators · 2026-09-15

- Scope, prerequisites, supported-method limitation and availability caveat: [[raw/adyen/docs/marketplaces/payment-methods/manage-payment-methods/api/2026-09-15|raw lines 15–35]].
- Merchant-level list and detail reads, TEST API and language-library examples: [[raw/adyen/docs/marketplaces/payment-methods/manage-payment-methods/api/2026-09-15|raw lines 37–350]].
- PATCH fields, empty-array semantics, 90-day disabled deletion, Visa example and illustrative response: [[raw/adyen/docs/marketplaces/payment-methods/manage-payment-methods/api/2026-09-15|raw lines 351–593]].

### Related · 2026-09-15

- [[adyen-platforms]] — modern Platforms/Marketplace concept.
- [[source-adyen-docs-platforms-payment-methods-api]] — related Platforms store-level Management API guide; keep merchant-versus-store scope distinct.
- [[adyen]] — provider context.

## Raw Sources

- [[raw/adyen/docs/marketplaces/payment-methods/manage-payment-methods/api/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/marketplaces/payment-methods/manage-payment-methods/api/2026-09-15|Marketplace Management API payment-method settings (captured 2026-09-15)]]
