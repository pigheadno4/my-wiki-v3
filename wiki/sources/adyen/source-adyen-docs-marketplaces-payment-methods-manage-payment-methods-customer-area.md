---
title: "Adyen Marketplaces: Manage payment methods in Customer Area"
type: source
date_ingested: 2026-10-21
original_format: webpage
canonical_url: "https://docs.adyen.com/marketplaces/payment-methods/manage-payment-methods/customer-area"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/marketplaces/payment-methods/manage-payment-methods/customer-area/2026-12-27.md"
  - "adyen/docs/marketplaces/payment-methods/manage-payment-methods/customer-area/2026-09-15.md"
tags: [adyen, marketplaces, platforms, payment-methods, customer-area]
---

## Overview

The 2026-12-27 Adyen Marketplaces guide covers merchant-account payment methods in Customer Area and currency changes through the Management API. It requires an online payments integration with checkout UI, the Change payment methods and View payments roles, and a Payment method webhook subscription. Methods must support the currency and integration. Availability typically takes up to a day but can take longer (lines 19–40).

## Key takeaways

Switch to the merchant account and open Payments > Payment methods. Select a name for details or use the checkboxes and More actions to activate or deactivate methods. Diners Club International and Discover must change together. Deactivation leaves the method on the account. Automatic deletion follows 90 days continuously inactive and unused. Contact Support for earlier permanent deletion (lines 43–63).

Use Edit > Country/Region to change geographic restrictions. ANY removes that restriction (lines 65–76).

For currencies, the API credential needs Management API—Payment methods read and write. Find the configuration ID, check storeIds for store-level settings and retrieve current currencies (lines 78–100). PATCH replaces the entire list. Include every supported currency to retain. An empty list accepts all supported currencies. To stop payments through the method, set enabled to false. Retrieve details again to verify the exact currency list (lines 102–130).

> [!warning] Contradiction
> Conflict in currency guidance. On 2026-09-15, the overview mentioned currency updates, but the guide directed readers to Support to change method-specific defaults and documented only country/region edits in Customer Area (lines 19–24, 35–37, 58–69). On 2026-12-27, the overview still mentions currency updates, but the detailed procedure uses the Management API with a read/write role, full-list replacement and verification (lines 21–26, 38–40, 78–130). Neither capture establishes a Customer Area currency editor. The December guide adds View payments alongside Change payment methods while retaining the integration, webhook and support limitations (2026-09-15 lines 32–36, 2026-12-27 lines 34–39). Merchant-account viewing, status controls, automatic deletion after 90 days inactive and unused, and country/region selection remain. December clarifies that deactivation does not immediately delete the method, directs earlier permanent deletion to Support and identifies the Diners Club International and Discover bundle (2026-09-15 lines 40–69, 2026-12-27 lines 43–76).

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15-captured [[adyen]] Marketplaces guide describes the **merchant-account** Payment methods overview in Customer Area: view configured methods and their details, activate/deactivate them, and edit country/region settings. Its introduction also mentions currency updates, but the detailed UI procedure does not provide a currency-edit path. This is configuration guidance, not evidence that a method is available to shoppers or has processed a payment. [[adyen-platforms]]

### Requirements and UI route · 2026-09-15

- The page calls for an Adyen **online payments integration with checkout UI**, Customer Area **Change payment methods** role, and **Payment method webhook** subscription. Methods must be supported for the relevant currency and integration; external factors can delay availability, and appearing within a day is stated as typical rather than guaranteed. Currency defaults depend on the method type; for a different currency, the page directs the reader to **Support**. See [[raw/adyen/docs/marketplaces/payment-methods/manage-payment-methods/customer-area/2026-09-15|raw lines 26–37]].
- Switch to the merchant account, open **Payments > Payment methods**, use filters/table columns for the configured-method list, and select a method for its details panel. To change status, select method checkboxes and choose **More actions > Activate** or **Deactivate**. These are UI actions; the source does not show a particular request, approval, webhook outcome or shopper-facing method selection. See [[raw/adyen/docs/marketplaces/payment-methods/manage-payment-methods/customer-area/2026-09-15|raw lines 40–55]].
- The page says payment methods set to **Inactive and unused for 90 days** are automatically deleted. Both conditions appear in this Customer Area wording; do not replace them with the related API page's different “disabled after 90 days” phrasing. For countries/regions, select **Edit > Country/Region**; **ANY** removes the country/region restriction in that UI choice, but supported-method and currency/integration limits still apply. See [[raw/adyen/docs/marketplaces/payment-methods/manage-payment-methods/customer-area/2026-09-15|raw lines 35–37, 49–69]].
- The introductory list says country/region **and currency** can be updated. Its only worked edit steps cover **Country/Region**, while the requirement says to contact Support for a nondefault currency. The page does not establish a self-service currency edit. See [[raw/adyen/docs/marketplaces/payment-methods/manage-payment-methods/customer-area/2026-09-15|raw lines 19–24, 35–37, 58–69]].

### Detail locators · 2026-09-15

- Merchant-account scope, role/webhook requirement and support/availability qualifications: [[raw/adyen/docs/marketplaces/payment-methods/manage-payment-methods/customer-area/2026-09-15|raw lines 15–37]].
- Configured-method list, details panel, activation/deactivation, conditional 90-day deletion and country/region ANY choice: [[raw/adyen/docs/marketplaces/payment-methods/manage-payment-methods/customer-area/2026-09-15|raw lines 40–69]].

### Related · 2026-09-15

- [[adyen-platforms]] — modern Platforms/Marketplace concept.
- [[source-adyen-docs-marketplaces-payment-methods-manage-payment-methods-api]] — merchant-level Management API route with its own deletion wording.
- [[source-adyen-docs-platforms-payment-methods-customer-area]] — broader Platforms store-level guide; do not import its store/capability steps into this page.
- [[adyen]] — provider context.

## Raw Sources

- [[raw/adyen/docs/marketplaces/payment-methods/manage-payment-methods/customer-area/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/marketplaces/payment-methods/manage-payment-methods/customer-area/2026-09-15|Marketplace Customer Area payment-method settings (captured 2026-09-15)]]
