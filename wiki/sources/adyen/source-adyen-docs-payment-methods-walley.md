---
title: "Adyen Walley payment method overview"
type: source
date_ingested: 2026-10-29
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/walley"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/walley/2026-12-27.md"
  - "adyen/docs/payment-methods/walley/2026-09-15.md"
tags: [adyen, walley, buy-now-pay-later, b2c, b2b, nordics]
---

## Overview

Adyen’s 2026-12-27 overview describes Walley as a Nordic buy now, pay later method. Both consumer and business payments use a redirect. The payment method type is walley for B2C and walley_b2b for B2B (lines 23–28).

## Key takeaways

The B2C row lists DK, FI, NO and SE with DKK, EUR, NOK and SEK. The B2B row lists FI, NO and SE with EUR, NOK and SEK. Payments in Denmark or in DKK are B2C only. The table does not specify every valid country and currency pairing (2026-12-27, lines 25–28 and 32).

For both variants, the matrix marks refunds, partial refunds, multiple partial refunds, separate captures, partial captures, multiple partial captures and chargebacks as supported. It excludes recurring payments. Authorised Walley payments must be captured within 90 days (2026-12-27, lines 25–30).

The overview links to Web, iOS, Android and API-only integration guides (2026-12-27, lines 34–58).

> [!warning] Contradiction
> Conflict. The 2026-09-15 matrix marked multiple partial refunds as unsupported for both Walley B2C and B2B (lines 25–28). The 2026-12-27 matrix marks them as supported for both variants (lines 25–28). The September summary accurately described its capture, but its restriction no longer matches the December guide. Both captures retain the same redirect types, markets, currencies and other capability indicators (lines 23–28 in each), the 90-day capture requirement and the B2C-only rule for Denmark or DKK (lines 30–32 in each). The integration choices remain unchanged (lines 34–58 in each). Neither capture establishes when support changed or whether a particular merchant account can issue multiple partial refunds.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen Docs Walley overview was last modified 2024-07-17 and captured 2026-09-15. It describes Walley as a Nordic buy now, pay later redirect method supporting both B2C and B2B. Its matrix gives distinct payment method types and regional scopes; the page routes to Web, iOS, Android and API-only guides. It does not establish current merchant eligibility, account enablement or a successful transaction. See [[adyen]] and [[adyen-online-payments]].

### Key takeaways · 2026-09-15

- The **B2C** row uses payment method type `walley` and lists DK, FI, NO, SE with DKK, EUR, NOK, SEK. The **B2B** row uses `walley_b2b` and lists FI, NO, SE with EUR, NOK, SEK. Both are redirect flows. The page explicitly limits payments in Denmark **or** with DKK currency to B2C. The rows list countries and currencies but do not explicitly pair each other country with a currency (pinned raw lines 23–32).
- For both rows, the capability matrix marks recurring and multiple partial refunds unavailable; it marks refunds, partial refunds, separate captures, partial captures, multiple partial captures and chargebacks available. These are overview indicators, not a complete API recipe or proof of merchant-specific entitlement (lines 25–28).
- **Authorised payments must be captured within 90 days** (line 30). The page does not detail the consequence of missing the deadline; follow the relevant child or capture guide for implementation and outcome handling.
- Platform routes are Web, iOS, Android and API-only (lines 34–58). These child guides own the request fields and integration-specific prerequisites.

### Detail locators · 2026-09-15

- Method description, B2C/B2B types, regional and capability rows, capture window: pinned raw lines 23–32.
- Web, iOS, Android and API-only routes: lines 34–58.

### Related · 2026-09-15

- [[adyen-online-payments]] — provider online-payments concept

## Raw Sources

- [[raw/adyen/docs/payment-methods/walley/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/walley/2026-09-15|Walley overview, captured 2026-09-15]]
