---
title: "Adyen online payment-method catalog"
type: source
date_ingested: 2026-10-24
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/2026-12-27.md"
  - "adyen/docs/payment-methods/2026-09-15.md"
tags: [adyen, online-payments, payment-methods, catalog]
---

## Overview

Adyen’s December 27, 2026 catalog helps merchants compare payment methods for online Drop-in, Components and API-only integrations. It directs readers to separate resources for Pay by Link, in-person payments and plugins. Merchants can filter by country or region, processing currency, settlement currency, feature and supported integration (lines 20–26).

## Key takeaways

The catalog lists method types, flows, markets, currencies, features and integration options where available (lines 30–142). Processing and settlement currencies can differ. Convenience stores Indonesia lists IDR processing and USD settlement (line 47). DuitNow lists MYR processing without specifying a settlement currency (line 63).

Alipay+ lists separate processing and settlement currency sets (line 36). Alma and Billie have distinct market lists (lines 37 and 48). Revolut Pay appears as a redirect wallet with Web, iOS and Android Drop-in and Components links plus API-only. Its row includes SEK for settlement only (line 121). Samsung Pay lists only API-only (line 123).

A catalog entry does not establish merchant eligibility, account activation, checkout procedures or successful authorization, capture, refund or settlement. An omitted field leaves that detail unresolved.

> [!info] Documentation changes
> The 2026-09-15 and 2026-12-27 captures retain the same title, online scope, separate channel references and five filters (lines 6 and 20–26 in both). The catalog grows from 112 rows (2026-09-15, lines 30–141) to 113 (2026-12-27, lines 30–142). Revolut Pay appears between Ratepay Direct debit and Riverty in December (2026-09-15, lines 120–121 versus 2026-12-27, lines 120–122). Its new listing does not establish a launch date or unrestricted access.
>
> Alipay+ adds HUF, IDR, KRW, PHP and THB to processing and HUF and THB to settlement, with the same country list (2026-09-15 and 2026-12-27, line 36). Alma expands from France alone to include Belgium, the Netherlands, Luxembourg, Italy, Spain and Portugal, retaining EUR for processing and settlement (both dates, line 37). Billie adds Denmark, Finland, Italy, Spain and Switzerland and adds CHF and DKK to both currency lists (both dates, line 48).
>
> December uses absolute documentation links where September used relative paths (both dates, lines 22 and 30). SEPA Direct Debit changes the capitalization of its flow label from direct to Direct (2026-09-15, line 124 versus 2026-12-27, line 125). Neither edit establishes a different payment procedure.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2023-modified, 2026-09-15-captured [[adyen]] catalog is a navigation and comparison entry for payment methods in **online** integrations using Drop-in, Components or API-only. It points to separate catalogs for Pay by Link, in-person payments and plugins. Its method rows describe snapshot-level type, flow, country/region, processing and settlement currencies, listed features and supported integration links where present. Use it with [[adyen-online-payments]] to find a method guide; a catalog listing alone does not establish current merchant enablement, country eligibility, payment execution or funds settlement.

### Key takeaways · 2026-09-15

- **Scope and filters:** The page's filters are Country/Region, Processing currency, Settlement currency, Feature and Supported integration. The scope sentence expressly separates this online catalog from Pay by Link, in-person and plugin support. See pinned raw lines 20–28.
- **Row-level differences:** Individual entries vary by method and may omit some fields. For example, the captured Convenience stores Indonesia row lists IDR processing and USD settlement (raw line 47), while the captured Samsung Pay row lists API-only as its supported integration (raw line 122). These are dated catalog labels, not authorization to configure either method or proof of successful processing. Consult the specific linked method and integration guide before applying a row.
- **Interpretation boundary:** A listed flow label (such as Direct, Redirect or Additional action), feature label (such as recurring or refunds), or settlement-currency field is catalog metadata. It does not define the full checkout steps, prove that a merchant account has the feature, or show authorization, capture, refund completion or recipient funds. The raw catalog is the locator for individual method rows; linked child pages were not used as behavioral evidence here.

### Detail locators · 2026-09-15

- Purpose, online integration scope and other-channel links: pinned raw lines 18–22.
- Available filter names and start of the catalog: pinned raw lines 24–30.
- Individual method rows, with their exact country, currency, feature and integration labels: pinned raw lines 30–141.

### Related · 2026-09-15

- [[adyen-online-payments]] — online integration and lifecycle context.
- [[source-adyen-docs-standard-integration-payment-method-setup]] — separate setup-route overview; this catalog does not perform setup.
- [[adyen-payment-method-variants]] — transaction variant and adding-method reference, distinct from this shopper-facing catalog.

## Raw Sources

- [[raw/adyen/docs/payment-methods/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/2026-09-15|Online payment-method catalog, captured 2026-09-15]]
