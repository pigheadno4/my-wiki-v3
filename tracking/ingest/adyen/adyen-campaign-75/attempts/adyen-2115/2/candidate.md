---
title: "Adyen Salesforce Commerce Cloud supported payment methods"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/plugins/salesforce-commerce-cloud/supported-payment-methods"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/plugins/salesforce-commerce-cloud/supported-payment-methods/2026-12-27.md"
  - "adyen/docs/plugins/salesforce-commerce-cloud/supported-payment-methods/2026-09-15.md"
tags: [adyen, salesforce-commerce-cloud, payment-methods, plugin]
---

## Overview

Adyen’s 2026-12-27 guide compares payment-method support and starting versions for Salesforce Commerce Cloud Storefront Reference Architecture (SFRA) and Composable Storefront. For country, region and feature coverage, it directs readers to Web Components for SFRA and Web Drop-in for Composable. Anyone seeking to add a new payment method to an Adyen plugin should open a GitHub issue (lines 19–26).

## Key takeaways

In the test or live Customer Area, switch to the merchant account, open Payments > Payment methods, select Request payment methods, filter by location and type, select methods and choose Add. Choose the whole merchant account or one or more selected stores. Store appears only for accounts with stores. Supply required details if prompted, review and submit the request. Submission does not establish activation. The guide separately references adding payment methods to stores through the Management API (lines 30–48).

The eight category tables span lines 50–213. Composable lists Scalapay, MobilePay, Rakuten Pay and Vipps at 4.6.0+ and NaverPay at 4.7.0+. SFRA marks Rakuten Pay unsupported and leaves NaverPay unspecified (lines 146, 182, 185, 194, 198, 204).

Apple Pay Express lists base versions 23.1.0 for SFRA and 1.2.0 for Composable. Product detail page support starts at SFRA v25.1.0 and Composable package v4.2.0 (lines 167–168, 202).

> [!warning] Contradiction
> Conflict identified by the wiki between the dated Composable Storefront entries for Scalapay, MobilePay and Vipps. The 2026-09-15 capture marked all three unsupported (lines 139, 175, 189). The 2026-12-27 capture lists all three at 4.6.0+, retaining their respective SFRA versions of 21.2.0+, 22.2.2+ and 20.1.3+ (lines 146, 182, 198). The entries differ across snapshots and establish neither a simultaneous contradiction nor a rollout date.
>
> December adds two wallet rows absent from the September wallet table. Rakuten Pay is listed at Composable 4.6.0+ with SFRA explicitly unsupported. NaverPay is listed at Composable 4.7.0+ with SFRA support unspecified (2026-09-15 lines 152–191, 2026-12-27 lines 185, 194, 204). GrabPay remains at SFRA 20.1.2+ and unsupported on Composable (2026-09-15 line 170, 2026-12-27 line 177).
>
> Apple Pay Express retains its base versions of SFRA 23.1.0 and Composable 1.2.0. September’s product detail page note gave v25.1.0 or later without naming a storefront (2026-09-15 lines 161, 193). December explicitly assigns that threshold to SFRA and specifies Composable package v4.2.0 or later (2026-12-27 lines 168, 202).
>
> September directed test or live Customer Area users to apply payment-method requests to the merchant account (2026-09-15 lines 30–41). December retains that choice and adds one or more selected stores for accounts with stores. It adds references for adding payment methods to stores through the Management API and for checking method-specific information requirements. Review and submission remain part of the procedure (2026-12-27 lines 30–48). Neither capture dates the introduction of store selection.
>
> The wiki summary of the 2026-09-15 capture overstated the SFRA destination as prefiltered. Both captures label it for Web Components, but only the Composable Web Drop-in URL contains an explicit integration filter (2026-09-15 lines 21–24, 2026-12-27 lines 21–24). The earlier wiki also placed the request before offering a method. Neither guide prescribes that timing (2026-09-15 lines 28–41, 2026-12-27 lines 28–48). Both retain 2025-08-04 last-modified metadata despite differing tables and SFRA V26 entries (2026-09-15 lines 11, 105, 202, 2026-12-27 lines 11, 112, 213). The wiki therefore treats that metadata as insufficient to date the changes.

## Related

- [[adyen]] · [[adyen-salesforce-commerce-cloud]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen webpage snapshot compares payment-method support and starting versions for two Salesforce Commerce Cloud storefront types: **Storefront Reference Architecture (SFRA)** and **Composable Storefront**. The table is an integration/version matrix, not a statement that a particular merchant, country, currency, shopper, or live order can use every listed method. See [[adyen]] and [[adyen-salesforce-commerce-cloud]].

### Key takeaways · 2026-09-15

- The page states that its **Version** column indicates the version from which each method is supported. For country/region and feature support, it routes **SFRA** readers to the Web Components-filtered payment-method overview and **Composable Storefront** readers to the Web Drop-in-filtered overview (raw lines 19–24). This page does not provide a full country/currency eligibility matrix. Its two-column comparison should not be applied to **SiteGenesis**, which has no column here.
- Before offering a method, a merchant can **request** it for the merchant account in test or live Customer Area (raw lines 28–41). That request flow is distinct from plugin compatibility and does not prove merchant enablement or a processed payment.
- Support differs by storefront and version. For example, **iDEAL** is listed at SFRA `24.3.0+` and Composable `2.0.0+` (raw line 103), while **BACS Direct Debit** is listed for SFRA `21.1.0+` and marked unsupported in the Composable column (line 90). Similar SFRA-only entries appear across cash/ATM, banking, wallets, and real-time payments; use the pinned table for a particular method rather than assuming parity.
- **Apple Pay Express** has table versions `23.1.0` for SFRA and `1.2.0` for Composable without a `+` in that row. A separate product-detail-page note gives **v25.1.0 or later** (raw lines 160–163, 193). That version number aligns with SFRA versioning, but the note does not explicitly name a storefront; do not transfer the threshold or infer product-detail-page support for Composable. Keep this distinct from generic Apple Pay and the base support row.
- Rows span cards, cash/ATM, direct debit, online banking, buy now pay later, prepaid/gift cards, wallets, and instant real-time payments (raw lines 43–202). **Provenance caution:** raw frontmatter says last modified **2025-08-04** (line 11), yet this captured table includes SFRA `26.1.0+` and `26.2.0+` rows (lines 202 and 105); the separately retained [[source-adyen-docs-plugins-salesforce-commerce-cloud]] overview places SFRA V26 in January 2026. Preserve the captured rows without inferring an exact table publication or update date. The matrix does not specify checkout capture, order, refund, or settlement behavior.

### Detail locators · 2026-09-15

- Intro and account setup, raw lines 15–41: matrix interpretation, storefront-specific feature links, and merchant-account method requests.
- Category tables, raw lines 43–202: method-by-method SFRA and Composable support flags and version thresholds.
- Apple Pay Express note, raw line 193: product-detail-page threshold with no explicit storefront label; compare the version number with the separate SFRA and Composable table columns at line 161.
- Provenance, raw lines 11, 105, 202: 2025 last-modified metadata versus SFRA V26 rows; related overview dates V26 to January 2026.

### Related · 2026-09-15

- [[adyen-salesforce-commerce-cloud]] — SFRA versus Composable integration and feature boundary.
- [[adyen-online-payments]] — provider-wide payment-method and outcome context.

## Raw Sources

- [[raw/adyen/docs/plugins/salesforce-commerce-cloud/supported-payment-methods/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/plugins/salesforce-commerce-cloud/supported-payment-methods/2026-09-15|Supported payment methods, fetched 2026-09-15]]
