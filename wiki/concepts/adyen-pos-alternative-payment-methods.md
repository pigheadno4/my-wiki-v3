---
title: "Adyen POS alternative payment methods"
type: concept
category: technology
tags: [adyen, point-of-sale, alternative-payment-methods, in-person-payments]
---

## Definition

Adyen's 2026-09-15 point-of-sale alternative-payment-methods overview groups three in-person terminal routes: stored-value gift cards, one-time numeric codes generated through a bank or payment app and entered on a terminal, and QR code wallet payments using a phone app and terminal QR communication. It separately links to Brazil meal or food vouchers. These routes concern in-person payments; online checkout actions and payment messaging have separate integration contexts.

## Evidence boundary

The overview names routes and gives short descriptions. It does not establish current method, scheme, wallet, or provider availability; account or shopper eligibility; integration requirements; or payment success. Gift-card loading, cash-out, and disabling depend on provider. Follow method-specific guides for implementation details and current account checks.

## December 27, 2026 guide revisions

**Digit-based payments.** September described a one-time code. December also describes entering a phone number on the terminal. The earlier wiki summary overstated the September merchant flow by equating receipt of a confirmation request with shopper confirmation. December explicitly describes confirmation in both flows. Check the payment result separately. [[source-adyen-docs-point-of-sale-alternative-payment-methods]] [[source-adyen-docs-point-of-sale-alternative-payment-methods-otc-digit-based-payments]]

**Testing.** For BLIK on a test terminal, December specifies `777123` with amount-dependent outcomes, where September specified `999000`. This revision does not prove the earlier test code stopped working. [[source-adyen-docs-point-of-sale-alternative-payment-methods-otc-digit-based-payments]]

For tests with terminal-displayed QR codes, September described automatic approval after 15 seconds. In both captures the terminal-menu route ties IRIS test results to the amount. The POS-preselected instructions omit that qualification. The October 14 wiki summary applied it to both routes without support. December’s flow instructions defer to the acquirer. Its testing section specifies outcome selection by default for `atome_pos`, `duitnow_pos`, `grabpay_pos` and `paynow_pos`. The other test path defaults to automatic approval after 15 seconds, with amount-dependent outcomes possible. [[source-adyen-docs-point-of-sale-alternative-payment-methods-qr-code-wallets]]

## Sources

- [[source-adyen-docs-point-of-sale-alternative-payment-methods-otc-digit-based-payments]] — 2026-12-27 · Adyen’s 2026-12-27 Digit-based payments guide covers in-person BLIK code payments in Poland and MB WAY phone-number payments in Portugal, with shopper-only initiation on standalone terminals.


- [[source-adyen-docs-point-of-sale-alternative-payment-methods-qr-code-wallets]] — 2026-12-27 · Adyen’s 2026-12-27 POS QR code wallet guide covers terminal-displayed and shopper-presented codes, including method-specific payment testing.


- [[source-adyen-docs-point-of-sale-alternative-payment-methods-brazil-vouchers]] — 2026-09-15 Adyen Docs guide to Brazilian PAT meal/food voucher payment flows, Terminal API field, software/activation gates, testing limit, and merchant eligibility.


- [[source-adyen-docs-point-of-sale-alternative-payment-methods-gift-cards-terminal-api-payment]] — 2026-09-15 captured Terminal API POS gift-card payment guide for balance-first versus partial-authorization flows; detailed lifecycle belongs to [[adyen-pos-gift-cards]].


- [[source-adyen-docs-point-of-sale-alternative-payment-methods]] — 2026-12-27 · Adyen’s 2026-12-27 point-of-sale overview introduces in-person alternative payment methods and routes readers to implementation guides.
