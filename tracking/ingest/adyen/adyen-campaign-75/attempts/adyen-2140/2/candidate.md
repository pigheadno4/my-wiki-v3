---
title: "Adyen Docs: QR code wallet payments at point of sale"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/alternative-payment-methods/qr-code-wallets"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/alternative-payment-methods/qr-code-wallets/2026-12-27.md"
  - "adyen/docs/point-of-sale/alternative-payment-methods/qr-code-wallets/2026-09-15.md"
tags: [adyen, point-of-sale, qr-code-wallets, terminal-api, referenced-refunds]
---

## Overview

Adyen describes three in-person QR wallet flows. Merchants need a Terminal API integration with payment terminals or a standalone solution and must add the QR method to their Adyen account. IRIS also requires Greek-bank onboarding. The guide directs readers elsewhere for wallet availability (2026-12-27, lines 21–35, 37–63).

## Key takeaways

With a card-capable integration, send a standard payment request and let staff or the shopper select the wallet on the terminal. This flow needs no extra integration work and also serves standalone terminals. For direct launch, the POS app must supply the wallet’s listed PaymentRequest.PaymentTransaction.TransactionConditions.AllowedPaymentBrand value. In both flows, the shopper scans the terminal’s QR code with the wallet app and verifies the payment. The terminal sends the payment to Adyen for processing. The merchant receives the result (lines 41–53, 65–85, 89–121, 164–170).

For shopper-presented codes, the POS needs a QR-capable scanner or camera and converts the code to a numeric StoredValueID. AlipayHK also requires alipay_hk in AllowedPaymentBrand. Line 59 lists scanner exclusions. Only the shopper can dispense with active internet under this guidance (lines 55–61, 174–204).

Terminal-displayed test outcomes depend on the method and acquirer. The described scanner test gives immediate approval (lines 81, 166, 307–309, 319–345). Full and partial refunds require a referenced ReversalRequest (lines 313–317).

> [!warning] Contradiction
> Conflict between the captures concerns default test approval for terminal-displayed QR codes. On 2026-09-15, lines 79 and 164 described automatic approval after 15 seconds. On 2026-12-27, lines 81 and 166 defer to the acquirer. Lines 321–345 specify default outcome selection for atome_pos, duitnow_pos, grabpay_pos and paynow_pos. The other default remains automatic approval after 15 seconds. The 2026-10-14 wiki at line 22 overextended the IRIS test-amount qualification across both routes. Only the terminal-menu instructions explicitly give that qualification in either capture (2026-09-15, lines 79 and 164, 2026-12-27, lines 81 and 166).
>
> The 2026-10-14 wiki at line 19 incorrectly said the shopper verifies the terminal’s QR code. In both merchant-initiated flows, the shopper scans the code and verifies the payment. The terminal then submits the payment to Adyen for processing and the merchant receives the result (2026-09-15, lines 65, 77–83, 89, 162–168, 2026-12-27, lines 67, 79–85, 91, 164–170). The wiki at line 20 also understated the POS preselection requirement by calling the brand strings examples. Both guides require a listed value, including grabpay_pos for GrabPay. The Alipay request is illustrative (2026-09-15, lines 99–123, 2026-12-27, lines 101–125).
>
> PayMe appeared among scanner exclusions on 2026-09-15 at line 57. Its omission on 2026-12-27 at line 59 does not establish scanner support. Both captures retain payme_pos for POS preselection (lines 111 and 113 respectively), immediate approval for the described scanner test and referenced-only full or partial refunds (2026-09-15, lines 305–315, 2026-12-27, lines 307–317).

## Related

- [[adyen]] · [[adyen-pos-alternative-payment-methods]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen POS guide describes QR code wallet payments through a payment terminal or standalone solution. A merchant-presented QR code can be selected on the terminal or launched by the POS app; alternatively, the POS can scan a code shown in the shopper's wallet app. These routes differ in request data, hardware, supported wallets, and shopper experience. The page was last modified in 2021 and captured on 2026-09-15; its wallet list and examples do not establish current wallet, region, merchant-account, or device availability or a successful live payment. [[adyen]] [[adyen-pos-alternative-payment-methods]] [[adyen-terminal-api]]

### Key takeaways · 2026-09-15

- The guide lists a Terminal API integration with payment terminals or a standalone solution, requires adding the QR method to the Adyen account, and calls for Greek-bank onboarding for IRIS. The supported-wallet listing is a separate linked overview, so this page's `AllowedPaymentBrand` values should be treated as a dated request reference, not a live eligibility matrix. See **Supported wallets** and **Requirements**, pinned raw lines 19–33.
- **Initiate from terminal:** send a standard payment request; staff or shopper selects the terminal's QR icon and a wallet from the displayed menu, then the shopper scans and verifies the terminal's QR code. The page says this flow requires no extra integration work beyond a card-payment-capable integration and is also used for standalone terminals. That statement is specific to this path, not all QR wallets or account setup. See **QR code payment flows** and **Initiate from terminal**, pinned raw lines 39–47 and 63–85.
- **Initiate from POS app:** the POS specifies the shopper's wallet in `PaymentRequest.PaymentTransaction.TransactionConditions.AllowedPaymentBrand` to launch that wallet's QR code directly on the terminal. The shopper scans and verifies; the payment then goes to Adyen for processing and the POS receives a payment result. The listed brand strings and EUR Alipay request are examples from this dated page. See **Initiate from POS app**, pinned raw lines 87–170.
- **Initiate from barcode scanner:** the shopper presents a code from the wallet app; the POS must have a QR-capable scanner/camera, translate the code to a numeric value, and send it as `StoredValueID` with `StoredValue`, `Other`, `Scanned`, and `BarCode` instrument fields. AlipayHK additionally uses `AllowedPaymentBrand: alipay_hk`. The page excludes Affirm, Atome, IRIS, PayMe, PayNow, PayPay, PIX, Rakuten Pay, TWINT, and Zip from this path. The guide says the shopper need not have active internet for this scanner path; it does not claim the POS or terminal can process offline. See **QR code payment flows** and **Initiate from barcode scanner**, pinned raw lines 53–59 and 172–305.
- The terminal- and POS-generated QR test flow is automatically `Approved` after 15 seconds in the described test integration, with IRIS test result depending on amount; the scanned-code test flow is described as immediately `Approved`. These are test fixtures, while the live flow requires reading the returned payment result. This page does not specify QR expiry, cancellation, asynchronous notification, or a universal final-status timer. See pinned raw lines 77–83, 162–168 and 305–319.
- QR code wallets in this guide support only referenced refunds: send a `ReversalRequest` against the original payment. Full and partial referenced refunds are allowed. The page does not describe an unreferenced refund path. See **Refunds**, pinned raw lines 311–315.

### Detail locators · 2026-09-15

- **Supported wallets** (pinned raw lines 19–23) — route to a separate payment-method overview.
- **Requirements** (pinned raw lines 25–33) — Terminal API or standalone, account setup, IRIS onboarding.
- **QR code payment flows** (pinned raw lines 35–61) — terminal menu, POS app direct launch, shopper-code scanner, excluded scanner wallets, and shopper connection qualification.
- **Initiate from terminal** (pinned raw lines 63–85) — terminal selection, shopper verification, test-only result, and normal response route.
- **Initiate from POS app** (pinned raw lines 87–170) — `AllowedPaymentBrand` values, illustrative request and test-only result.
- **Initiate from barcode scanner** (pinned raw lines 172–309) — scanner/numeric-code prerequisite, `PaymentInstrumentData`, AlipayHK exception, example payloads, and result.
- **Refunds / Testing** (pinned raw lines 311–319) — referenced full/partial `ReversalRequest` and simulator route.

### Related · 2026-09-15

- [[adyen-pos-alternative-payment-methods]] — POS alternative-method families.
- [[adyen-terminal-api]] — message structure and terminal result handling.

### Related raw API references · 2026-09-15

These links are navigation in the pinned guide, not independently reviewed evidence for this entry:

- Supported QR code wallets — https://docs.adyen.com/point-of-sale/what-we-support/payment-methods#qr-code-wallets
- Standard Terminal API payment/result — https://docs.adyen.com/point-of-sale/basic-tapi-integration/make-a-payment
- Referenced refunds — https://docs.adyen.com/point-of-sale/basic-tapi-integration/refund-payment/referenced
- Testing QR code wallets — https://docs.adyen.com/point-of-sale/testing-pos-payments#testing-qr-code-wallets

## Raw Sources

- [[raw/adyen/docs/point-of-sale/alternative-payment-methods/qr-code-wallets/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/alternative-payment-methods/qr-code-wallets/2026-09-15|Adyen POS QR code wallet guide, fetched 2026-09-15]]
