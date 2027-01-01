---
title: "Adyen Capital financing-offer options"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/capital/get-grant-offers"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/capital/get-grant-offers/2026-12-27.md"
  - "adyen/docs/capital/get-grant-offers/2026-09-15.md"
tags: [adyen, capital, platforms, financing-offers, dynamic-offers, static-offers]
---

## Overview

Adyen assesses each user's risk based on processed payment volume before offering Capital. Platforms can choose how to obtain and present personalized offers. Dynamic offers let users select an amount within a range for a chosen term. Static offers limit users to predefined amount-term combinations (2026-12-27, lines 19–24 and 31–34).

## Key takeaways

Business loans have listed terms of 90, 180 and 360 days. Merchant cash advances list only 90 and 180 days, called estimated fulfillment periods (lines 23–26).

Depending on processing history, a user can receive up to three dynamic offers, one per available term, or up to nine static offers, three per available term. The overall maxima do not apply to a merchant cash advance with only two listed periods. Sliders, dropdowns and buttons are optional presentation examples (lines 23–24).

The example assumes a user qualifies for up to EUR 25,000 across two terms. The dynamic maximum varies by term, while the six static choices exclude intermediate amounts. These figures illustrate one user’s options (lines 28–34). Separate implementation guides cover each offer type (lines 36–44).

> [!info] Documentation changes
> The 2026-09-15 guide called these financing offers, marked variable 90-, 180- and 360-day repayment terms as a pilot and directed platforms to their Adyen contact for access. It listed the terms without distinguishing products (lines 15–20 and 28–29). The 2026-12-27 guide calls them capital offers and omits the pilot notice and access instruction. It lists all three terms for business loans but only 90- and 180-day estimated fulfillment periods for merchant cash advances (lines 15–26). The omission does not establish that the pilot ended or access became unrestricted. The volume-based assessment, conditional offer counts, selection rules and two-term example remain substantively unchanged (2026-09-15, lines 24–37 and 2026-12-27, lines 19–34).

## Related

- [[adyen]] · [[adyen-capital]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen Capital **offer-selection hub** compares dynamic ranges with static fixed amount-term choices for users whose processed payment volume informs Adyen's proactive risk assessment. It labels **variable 90-, 180- and 360-day repayment terms** as pilot availability. The page routes implementation to separate dynamic/static guides; it does not show a particular user's eligibility, a calculated or formal offer, offer validity, ToS acceptance, grant configuration or funding.

### Key takeaways · 2026-09-15

- **Dynamic offers** let a user choose an amount within a specified range for a repayment term. Based on processing history, a user **may** receive up to three dynamic offers, one per available 90-, 180- and 360-day term. The slider/dropdown/button ideas are presentation examples, not integration requirements or assurance that every term is offered.
- **Static offers** present fixed amounts. A user **may** receive up to nine, described as three per available 90-, 180- and 360-day term, and chooses an offered amount-term combination rather than an amount between choices. Neither maximum count nor illustrative amount is a universal grant limit.
- The example user qualifies for up to EUR 25,000 with **90- and 180-day** terms: dynamic ranges and six static amounts differ by term. This is an illustrative user, not evidence of a live offer to any account holder or 360-day availability. The pilot notice applies to variable repayment terms; this short hub does not declare all Capital offers to be pilot-only.
- The page supplies no API credential role, `getGrantOffers` capability rule, country list, dynamic calculation request, formal static-offer conversion, offer expiration, or funded-grant transition. Follow its dynamic/static child guides and separate Capital capability, ToS and grant-request sources for those facts. Displaying a choice here is not offer acceptance or disbursement proof.

### Detail locators · 2026-09-15

- Opening and pilot notice: personalized assessment and variable-term pilot scope.
- Dynamic/static comparison bullets: conditional counts, ranges versus fixed amounts, 90/180/360-day terms and illustrative UI controls.
- `*Example*`: term-dependent EUR ranges and fixed choices for one hypothetical user.
- `## Next steps`: dynamic and static implementation child routes.

### Related · 2026-09-15

- [[adyen-capital]] — main Capital concept.
- [[source-adyen-docs-capital-get-grant-offers-dynamic-offers]] — dynamic-offer implementation reference.
- [[source-adyen-docs-capital-get-grant-offers-static-offers]] — static-offer implementation reference.
- [[adyen]] — provider profile.

## Raw Sources

- [[raw/adyen/docs/capital/get-grant-offers/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/capital/get-grant-offers/2026-09-15|Adyen Capital get-financing-offers hub (fetched 2026-09-15)]]
