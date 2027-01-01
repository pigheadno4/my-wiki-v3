---
title: "Adyen cards integration overview"
type: source
date_ingested: 2026-10-24
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/cards"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/cards/2026-12-27.md"
  - "adyen/docs/payment-methods/cards/2026-09-15.md"
tags: [adyen, cards, payment-methods, online-payments, pci, historical]
---

## Overview

Adyen’s Cards guide covers credit and debit card acceptance. A single technical integration supports most global and local card payment methods. The guide directs merchants to separate country, region and pricing information (2026-12-27, lines 17–23).

## Key takeaways

Merchants can use Adyen’s PCI-compliant client-side solutions to collect and encrypt sensitive card information. Submitting raw card data requires full PCI compliance. Depending on the integration, Adyen may require PCI DSS documents before live card acceptance (2026-12-27, lines 25–27).

Capture defaults to immediately after authorization. Merchants can configure delayed capture or use manual capture only for schemes that support separate capture (line 29).

The guide directs merchants using 3D Secure to separate authentication instructions and requires compliance with co-badged card regulations in the EEA and Australia (lines 31–36).

JCB uses the standard card integration. Merchants add JCB to their merchant account through the payment method setup process. Merchants operating in the United States must also add American Express to accept JCB (lines 38–42).

Integration choices include prebuilt Web and mobile interfaces, API-only custom interfaces for websites and iOS or Android apps, Pay by Link and in-person payments (lines 44–92).

> [!info] Documentation changes
> On 2026-09-15, line 29 presented delayed and manual capture without qualifying scheme support. On 2026-12-27, line 29 expressly limits both options to card schemes that support separate capture. Immediate capture after authorization remains the default. The earlier wording cannot establish that every scheme supports either alternative. The 2026-09-15 guide went directly from regional compliance to integration choices (lines 33–38). The 2026-12-27 guide adds JCB merchant account setup using the standard card integration and requires merchants operating in the United States to add American Express as well to accept JCB (lines 38–42). The wording about support for most card methods through one integration is unchanged (line 23 in both captures), as are the PCI, 3D Secure and regional co-badging instructions (lines 25–27 and 31–36 in both). Neither capture establishes when the JCB or capture conditions took effect.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] Cards overview, last modified **2023-02-10** and captured 2026-09-15, introduces credit/debit card acceptance and routes readers to channel-specific integration guides. It says Adyen supports **most**, not all, global and local card methods through one technical integration (raw lines 17–23). The primary Web/mobile collection and payment path belongs to [[adyen-online-payments]]; Pay by Link and in-person links are additional navigation. This page does not establish current merchant, card-brand, region, pricing, account or channel eligibility, or show an actual payment.

### Key takeaways · 2026-09-15

- For sensitive card data, the page offers Adyen PCI-compliant **client-side solutions** to collect and encrypt it, or submission of **raw card data if the merchant is fully PCI compliant** (raw line 25). This is a conditional choice, not proof that a custom integration meets PCI requirements or that card data was handled safely.
- **Depending on the integration**, Adyen **may require PCI DSS documents** before card payments can be accepted in **LIVE** (raw line 27). The page does not specify which configuration triggers that requirement or confirm that any merchant passed review.
- The page states that card payments are **captured immediately after authorisation by default**, with configurable capture delay or manual capture alternatives (raw line 29). Authorization and capture remain distinct events; this overview has no payment, capture, settlement or bank-receipt outcome.
- For 3D Secure card authentication, it links to separate integration guides (raw line 31). It says EEA and Australia integrations must comply with co-badged card regulations (raw lines 33–36); that is a dated provider statement, not a current legal determination or implementation proof.
- The navigation lists **Web, iOS, Android, React Native, Flutter and API only**, plus **Pay by Link and in-person** routes (raw lines 38–86). API only is described as building one's own UI for a website or iOS/Android app (raw lines 70–74). Those child pages own their actual prerequisites, versions and behavior; their link labels alone do not establish support or successful execution.

### Detail locators · 2026-09-15

- Purpose, geographic/pricing link and “most” card-method statement: raw lines 15–23.
- Card-data collection, PCI document gate, capture and 3DS/co-badged routes: raw lines 25–36.
- Channel-specific online, link and in-person navigation: raw lines 38–86.
- Other online-payment, authentication, capture and method references: raw lines 90–95.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]
- [[adyen-card-encryption]]
- [[co-badged-cards]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/cards/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/cards/2026-09-15|Full pinned Adyen Cards overview]]
