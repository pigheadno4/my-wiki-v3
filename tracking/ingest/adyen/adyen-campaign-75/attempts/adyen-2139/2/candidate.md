---
title: "One-time numeric code payments | Adyen Docs"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/alternative-payment-methods/otc-digit-based-payments"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/alternative-payment-methods/otc-digit-based-payments/2026-12-27.md"
  - "adyen/docs/point-of-sale/alternative-payment-methods/otc-digit-based-payments/2026-09-15.md"
tags: [adyen, point-of-sale, alternative-payment-methods, blik, poland, numeric-codes]
---

## Overview

Digit-based payments is Adyen’s 2026-12-27 guide to in-person BLIK in Poland and MB WAY in Portugal. Merchants must add BLIK or MB WAY POS to their Adyen account. Online MB WAY acceptance does not satisfy POS setup. Terminal API supports staff or shopper initiation. Standalone terminals support only shopper initiation (lines 17–40, 44–49).

## Key takeaways

BLIK requires PLN and has a PLN 10,000 shopper limit. MB WAY requires EUR and has a EUR 10,000 shopper limit. Both exclude e280 and e285. BLIK requires v1.120.3 or later on Engage and Android. MB WAY requires at least v1.120.11 on Engage or v1.128 on Android (lines 34–38).

Staff initiation requires an integration update specifying blik_pos or mbway_pos in AllowedPaymentBrand. Integrated shopper initiation needs no integration change after setup. The shopper selects Other, then BLIK Code or MB WAY (lines 46–49, 81–89, 191–194).

The shopper enters a six-digit BLIK code or registered MB WAY phone number on the terminal and confirms in the app. BLIK codes expire after two minutes. MB WAY allows four minutes for confirmation. Staff must neither request nor enter the number (lines 130–145, 196–211).

If payment fails and the shopper may already have approved it, the merchant must know the final result before taking another payment. Only full or partial referenced refunds via ReversalRequest are supported. Test-terminal simulations depend on method and amount (lines 215–244).

> [!warning] Contradiction
> Conflict in BLIK test instructions. The 2026-09-15 guide specifies 999000 (lines 172–176). The 2026-12-27 guide specifies 777123 on a test terminal and gives amount-dependent outcomes (lines 228–237). The captures do not establish when the instructions changed or whether 999000 stopped working.
>
> The 2026-10-14 wiki overstated the September merchant flow by saying the shopper confirms the prompt (wiki line 19). The 2026-09-15 guide says the shopper receives a banking-app confirmation request and the merchant separately receives the payment result in both flows (lines 113–118, 160–164). The 2026-12-27 guide explicitly describes shopper confirmation in both flows and covers refusal, expiry and uncertain outcomes (lines 135–147, 201–221). Receiving a prompt does not establish approval.
>
> The 2026-09-15 guide, One-time numeric code payments, covered BLIK in Poland, required adding BLIK and showed PLN in examples (lines 6–7, 15–37, 95–104, 147–150). The 2026-12-27 guide, Digit-based payments, adds MB WAY phone-number payments in Portugal with separate POS setup. It specifies currencies, shopper limits, hardware exclusions and software minimums (lines 6–7, 17–40, 130–133). September’s silence on those restrictions does not establish earlier eligibility.
>
> The wiki identified an inconsistency between September’s paymentBrand row, its amount description and the BLIK example (2026-10-14 wiki line 28, 2026-09-15 lines 63–72, 95–104). The December table and example agree on AllowedPaymentBrand (2026-12-27 lines 81–89, 114–123). The English menu instruction changes from Scan to Other, retaining Polish Inne. Both captures retain two integrated initiation paths, shopper-only standalone use, BLIK’s receipt reference and full or partial referenced refunds via ReversalRequest. December explicitly limits refunds to referenced ones and says MB WAY receipts lack a payment reference (2026-09-15 lines 27–37, 118, 158–170 and 2026-12-27 lines 44–49, 142–145, 191–211, 223–226).
>
> December adds specific failure and abort handling. If payment fails and the shopper may already have approved it in the app, the merchant must establish the final result before taking another payment (2026-12-27 lines 215–221).

## Related

- [[adyen]] · [[adyen-pos-alternative-payment-methods]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen Docs guide describes in-person BLIK payments with a one-time six-digit numeric code generated in a shopper's BLIK banking app and entered on a payment terminal in Poland. A POS-integrated merchant can start a brand-specific flow or let the shopper choose BLIK on the terminal; a standalone terminal supports only the shopper-initiated flow. The banking app asks the shopper to confirm after code entry. This is a BLIK code and app-confirmation flow, not card tap/insert/swipe or a card PIN flow. See [[adyen]], [[adyen-pos-alternative-payment-methods]], and [[adyen-terminal-api]].

### Key takeaways · 2026-09-15

- The guide limits BLIK one-time numeric code payments to Poland and requires adding BLIK to the Adyen account before use. Terminal API with payment terminals or a standalone solution is in scope; standalone supports only shopper initiation. These documentation conditions do not prove current regional availability, merchant enablement or a completed payment.
- For merchant initiation, store staff choose BLIK in their POS app. The Terminal API `PaymentRequest` sets `PaymentTransaction.TransactionConditions.AllowedPaymentBrand` to an array containing `blik_pos`, alongside a standard payment message header, merchant sale-transaction reference, `AmountsReq.Currency` and final `RequestedAmount`. The sample uses PLN 10.99 and example IDs; those are sample values, not a universal amount or currency rule. The shopper then enters the six-digit code on the terminal and confirms the prompt in their BLIK banking app.
- For shopper initiation, the POS sends a normal payment request without the brand-specific field; the shopper chooses **Scan** then BLIK on the terminal and enters the code. The overview names the terminal option **BLIK** and notes **Inne** as Polish for Scan, while the detailed steps say **BLIK Code**. Treat those labels as page-specific UI wording, not a guaranteed terminal menu across versions. This path needs BLIK added in Customer Area, but the guide says no POS integration change.
- Both paths say the payment result is received as for a card payment and the shopper receipt includes BLIK's payment reference in `Transaction ref`. That comparison concerns result delivery; it does not make the transaction a card-present card payment or prove success. The shopper's separate banking-app confirmation remains part of the documented flow.
- One-time numeric code payments support full and partial **referenced** refunds through a Terminal API `ReversalRequest`. The page does not establish an unreferenced refund or generic void path. Its test section gives `999000` as a BLIK test code; test data does not demonstrate live acceptance.

### Detail locators · 2026-09-15

- `One-time numeric code payments` / `Requirements`, pinned raw lines 15–29: BLIK app-code identity, Poland-only and account activation conditions, integrated/standalone scope.
- `One-time numeric code payment flows`, lines 31–37: merchant versus shopper initiation, brand field, UI choices and standalone limitation.
- `Merchant-initiated flow`, lines 39–120: Terminal API request fields and `AllowedPaymentBrand` example, code/app-confirmation steps, result and receipt reference. The table's `paymentBrand` row at lines 66–72 has an incongruent amount/currency description; use the explicit `AllowedPaymentBrand` row and JSON example at lines 100–104 for the brand field.
- `Shopper-initiated flow`, lines 122–164: ordinary request example, terminal menu/code entry, app confirmation and result.
- `Refunds` and `Test`, lines 166–176: referenced `ReversalRequest`, full/partial support, and test code.

### Related · 2026-09-15

- [[adyen-pos-alternative-payment-methods]] — main in-person alternative-method route.
- [[adyen-terminal-api]] — payment and reversal message context.
- [[adyen-payment-testing]] — testing evidence is distinct from live processing.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/alternative-payment-methods/otc-digit-based-payments/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/alternative-payment-methods/otc-digit-based-payments/2026-09-15|Adyen BLIK one-time-code guide, fetched 2026-09-15]]
