---
title: "Adyen Alma payment-method overview"
type: source
date_ingested: 2026-10-29
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/alma"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/alma/2026-12-27.md"
  - "adyen/docs/payment-methods/alma/2026-09-15.md"
tags: [adyen, alma, buy-now-pay-later, redirect, installments]
---

## Overview

Adyen’s 2026-12-27 overview describes Alma as a buy now, pay later service popular in France. Shoppers can pay in three or four installments. Alma checks the shopper’s risk before approval. If successful, Alma assumes the full fraud risk for the payment and pays the merchant up front (line 23). The matrix lists a redirect flow, International coverage and EUR without identifying individual eligible countries (lines 27–29).

## Key takeaways

The matrix supports refunds, partial refunds, multiple partial refunds and partial captures. It marks recurring payments and multiple partial captures unsupported. Separate captures carry a checkmark and chargebacks an x, both qualified by “See note”. The capture provides neither note, leaving the exceptions unresolved (2026-12-27, lines 27–29).

Merchants can use the Alma widget to display payment method availability on a product page (line 25). The guide links to prebuilt interfaces for Web, iOS, Android, React Native and Flutter, an API-only route for a custom website or iOS or Android interface, and Pay by Link (lines 31–73).

> [!warning] Contradiction
> Conflict in the country listing. The 2026-09-15 matrix listed FR (lines 27–29). The 2026-12-27 matrix lists International (lines 27–29). Both descriptions say Alma is popular in France (line 23 in each capture). The earlier France-focused summary therefore understates the December matrix’s scope. International supplies no country list and establishes neither universal eligibility nor a rollout date. EUR, the redirect flow, capability markings and unresolved capture and chargeback notes remain unchanged (lines 27–29 in both captures). Both captures retain the same installment and risk terms, optional product-page widget and integration choices (lines 23–25 and 31–73 in each).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 [[adyen|Adyen]] snapshot introduces Alma as a France-focused buy now, pay later method with three or four shopper installments. The page says Alma checks shopper risk before approval and, if successful, takes full fraud risk and pays the merchant up front. See [[adyen-online-payments]]. These statements describe this captured method overview, not present account eligibility, a completed transaction or an unconditional approval guarantee.

### Key takeaways · 2026-09-15

- The capability matrix lists Buy Now Pay Later, redirect, France (FR) and EUR. It marks recurring unsupported; refunds, partial refunds and multiple partial refunds supported; partial captures supported; and multiple partial captures unsupported. Separate captures has a checkmark with a `See note` qualifier, while chargebacks has an `x` with a `See note` qualifier. This captured page does not expand either note, so those two cells should not be presented as unconditional capabilities or exclusions.
- The product description says shoppers can use three or four installments. Alma performs risk checks before approving and takes full fraud risk and pays the merchant up front if successful. This page does not describe settlement timing, the risk decision criteria or authorization/capture sequence.
- An external Alma widget is linked as a way to show method availability on a product page. This is a presentation option, not evidence of merchant account enablement or shopper eligibility.
- Integration navigation covers Web, iOS, Android, React Native, Flutter, API only and Pay by Link. The API-only route is described as building one's own UI for a website or iOS/Android app. The route labels do not define implementation fields or prove supported live account configuration.

### Detail locators · 2026-09-15

- Alma method description, installments, shopper risk and merchant payout wording: pinned raw lines 15–25.
- Country/currency and lifecycle capability matrix, including unresolved `See note` cells: pinned raw lines 27–29.
- Integration routes and platform descriptions: pinned raw lines 31–73. General See also links: lines 75–80.

### Related · 2026-09-15

- [[adyen-online-payments]] — provider integration concept

## Raw Sources

- [[raw/adyen/docs/payment-methods/alma/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/alma/2026-09-15|Alma overview, captured 2026-09-15]]
