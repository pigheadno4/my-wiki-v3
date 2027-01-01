---
title: "Adyen BLIK payment-method overview"
type: source
date_ingested: 2026-10-27
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/blik"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/blik/2026-12-27.md"
  - "adyen/docs/payment-methods/blik/2026-09-15.md"
tags: [adyen, blik, poland, online-banking, oneclick]
---

## Overview

Adyen’s December 27, 2026 BLIK overview covers mobile banking payments in Poland, including website checkout with a six-digit code and BLIK OneClick. Merchants implementing OneClick should contact BLIK at products@blik.com for certification and enablement (lines 17–23 and 50).

## Key takeaways

After the shopper selects BLIK on the website, BLIK sends a code to their banking app. It expires after 120 seconds. The shopper enters it in the payment form and selects Pay. BLIK sends a push notification, and the shopper must authorize the payment in the app within 45 seconds (lines 27–36).

The introduction describes code-free OneClick after the shopper saves the merchant as a trusted shop in the issuer app. The OneClick steps nevertheless repeat code entry and offer optional saving after a successful payment is displayed. Some banks offer saving on the confirmation screen. The guide leaves the code-free sequence unresolved (lines 23 and 38–48).

The PL/PLN table lists online banking with an additional action. It marks full, partial and multiple partial refunds supported and recurring payments, separate captures, partial captures, multiple partial captures and chargebacks unsupported (lines 52–54). Lines 56–92 list integration routes.

> [!warning] Contradiction
> Conflict within both captures remains unresolved. On 2026-09-15 and 2026-12-27, line 23 describes code-free OneClick after the shopper saves the merchant as trusted, while lines 38–48 repeat code entry and offer saving after a successful payment is displayed. On 2026-09-15 the capability table followed those steps directly (lines 48–52). On 2026-12-27 line 50 adds an instruction for merchants implementing OneClick to contact BLIK at products@blik.com for certification and enablement. The addition establishes neither when that process began nor that a merchant is enabled. Code timing remains unchanged (lines 27–36 in both captures), as do the capability marks (2026-09-15 lines 50–52 and 2026-12-27 lines 52–54) and integration choices (2026-09-15 lines 54–90 and 2026-12-27 lines 56–92).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen BLIK overview was captured on 2026-09-15 and carries 2025-02-04 last-modified metadata. It describes a Poland mobile-banking payment method with a six-digit-code and banking-app authorization path, plus BLIK OneClick for a shopper who has saved the merchant as a trusted shop in the issuer app. It gives PL/PLN capability marks and routes to platform-specific integration guides. This dated overview does not prove current merchant eligibility, a configured integration or a completed payment. See [[adyen]] and [[adyen-online-payments]].

### Key takeaways · 2026-09-15

- In the code flow, the shopper uses a six-digit BLIK code in the merchant payment form; the page says the code expires after 120 seconds. BLIK then sends a banking-app push notification, and the shopper must authorize there within 45 seconds. This is shopper confirmation timing, not a guarantee of subsequent authorization, capture or settlement.
- The introduction says OneClick lets a shopper pay without the six-digit code after first saving the merchant as a trusted shop in the issuer app. The section labeled "BLIK OneClick" nevertheless repeats all code-entry steps, then says the shopper can choose to save the shop after a successful payment. Treat that section as conflicting with the introductory no-code/prior-trust description; it does not establish a coherent no-code OneClick payment or enrollment sequence. Saving a trusted shop is not evidence of Adyen recurring/tokenization support.
- The capability table classifies BLIK as Online Banking with an additional-action flow in Poland and PLN. It marks recurring, separate/partial/multiple partial captures and chargebacks unsupported, while refunds, partial refunds and multiple partial refunds are marked supported. These are historical overview marks, not a present merchant-account enablement or refund-success guarantee; follow the linked operational guides for conditions.
- The page routes to Web, API-only, iOS and Android integrations. Its API-only tile says a merchant can build a UI for website, iOS or Android. Pay by Link and in-person payment tiles are also navigation. This overview does not give channel-specific API/SDK versions, request fields, OneClick registration API, callback handling or outcome sequence.

### Detail locators · 2026-09-15

- BLIK identity, bank-app six-digit code and OneClick prior-trust claim: pinned raw lines 15–23.
- Code flow and expiry/authorization timing: pinned raw lines 25–36.
- OneClick-labeled repeated code flow and post-payment trusted-shop option: pinned raw lines 38–48.
- PL/PLN additional-action and capability marks: pinned raw lines 50–52.
- Web, API-only, iOS, Android, Pay by Link and in-person navigation: pinned raw lines 54–90.

### Related · 2026-09-15

- [[adyen-online-payments]] — main provider online-payment concept

## Raw Sources

- [[raw/adyen/docs/payment-methods/blik/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/blik/2026-09-15|BLIK overview, 2026-09-15]]
