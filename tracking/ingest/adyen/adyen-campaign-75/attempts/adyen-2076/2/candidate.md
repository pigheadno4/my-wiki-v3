---
title: "Supported payment methods for Adobe Commerce | Adyen Docs"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/plugins/adobe-commerce/supported-payment-methods"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/plugins/adobe-commerce/supported-payment-methods/2026-12-27.md"
  - "adyen/docs/plugins/adobe-commerce/supported-payment-methods/2026-09-15.md"
tags: [adyen, adobe-commerce, magento2, payment-methods, standard, headless]
---

## Overview

The 2026-12-27 Adyen guide lists Adobe Commerce plugin payment methods by country or region and Standard or Headless integration. It describes the latest plugin version without identifying a release. Check the support marks in each row, since the tables also list unsupported methods. Plugin support alone establishes neither merchant eligibility nor payment success (lines 15–19, 47–194).

## Key takeaways

Merchants can request methods in the test or live Customer Area. Switch to the merchant account, open Payments > Payment methods, select Request payment methods, filter by location and type, select methods and choose Add. Choose This merchant account for the whole account or Store for one or more selected stores. Store appears only for accounts with stores. Supply required details if prompted, review and submit the request. The guide also points to Management API instructions for adding methods to stores (lines 25–45).

Cards, cash and ATM, and direct debit appear at lines 47–95. Online banking includes Trustly for DK, FI, NO, SE and additional European markets identified through Support (lines 97–129). Buy now pay later and prepaid or gift cards appear at lines 131–157. The wallet tables distinguish ordinary and Express variants of Apple Pay, Google Pay and PayPal. Offering express checkout requires the express checkout module (lines 159–196).

> [!warning] Contradiction
> Conflict with the 2026-10-16 wiki summary arises from its claim that merchants must request payment methods. Both the 2026-09-15 and 2026-12-27 guides describe a request process merchants can use in the test or live Customer Area (line 27 in each capture). Neither establishes a universal request obligation or automatic approval. The 2026-09-15 guide directed merchants to apply the request to This merchant account (lines 29–38). The 2026-12-27 guide retains that whole-account option and explicitly allows requests for one or more selected stores only when the account has stores. It adds references for store management through the Management API and method-specific information requirements (lines 27–45). The method, market and integration support marks remain unchanged (2026-09-15, lines 40–187 and 2026-12-27, lines 47–194). GrabPay remains checked for both integrations in MY, PH and SG (2026-09-15, line 167 and 2026-12-27, line 174).

## Related

- [[adyen]] · [[adyen-magento2]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 capture of an Adyen Docs page last modified in 2024 lists payment-method support for the Adobe Commerce plugin in **Standard** and **Headless** integrations, with country/region columns and supported/unsupported marks. Its phrase “latest version” does not identify a specific package release or override the separately version-qualified [[adyen-magento2]] GitHub baseline. The matrix describes plugin support by integration type, not a merchant account's enabled methods, live regional eligibility, or a completed payment. [[adyen]]

### Key takeaways · 2026-09-15

- The merchant must separately request methods for its merchant account in test or live Customer Area: switch to the merchant account, inspect available methods, filter by location/type, submit selected methods and supply prompted information. A checked matrix cell alone does not show that a method is available to or configured for that merchant. See raw lines 19–38.
- Each row must be read with its method, **Countries/regions**, **Standard**, and **Headless** cells. The page includes supported and unsupported rows in credit/debit cards, cash and ATM, direct debit, online banking, buy now pay later, prepaid/gift cards and wallets. The raw matrix is the locator for exact method-country-integration answers; a method's presence in the list alone is insufficient. See raw lines 40–187.
- The Trustly row says DK, FI, NO, SE “and more,” with a footnote directing readers to Support for other European countries/regions. Express Apple Pay, Google Pay and PayPal rows have a separate footnote requiring the express checkout module to offer express checkout. These conditions are not a blanket feature claim for every listed method. See raw lines 119–122, 159–179, 189.
- This page gives **country/region**, not currency eligibility, and does not define recurring, refund or partial-payment support per method. It also does not state an exact plugin version. Check method-specific and release-qualified evidence for those questions. See raw lines 15–21, 40–189.

### Detail locators · 2026-09-15

- **Matrix scope and account method-request path:** raw lines 15–38.
- **Cards, cash/ATM and direct debit:** raw lines 40–88.
- **Online banking and Trustly country footnote:** raw lines 90–122.
- **BNPL and prepaid/gift cards:** raw lines 124–150.
- **Wallets and express-checkout module footnote:** raw lines 152–189.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-magento2]]
- [[source-adyen-docs-plugins-adobe-commerce]] — website integration/version overview
- [[source-github-adyen-magento2]] — separately qualified repository implementation baseline

## Raw Sources

- [[raw/adyen/docs/plugins/adobe-commerce/supported-payment-methods/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/plugins/adobe-commerce/supported-payment-methods/2026-09-15|Adobe Commerce supported methods — collected 2026-09-15]]
