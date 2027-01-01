---
title: "Adyen credit card installments"
type: source
date_ingested: 2026-10-24
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/cards/credit-card-installments"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/cards/credit-card-installments/2026-12-27.md"
  - "adyen/docs/payment-methods/cards/credit-card-installments/2026-09-15.md"
tags: [adyen, cards, installments, online-payments]
---

## Overview

Adyen’s December 27, 2026 guide covers online credit card installments in Brazil (BRL), Mexico (MXN) and Japan (JPY). Cards supporting 3D Secure can use it for installment authentication (lines 21–33).

## Key takeaways

Brazil allows 1–99 installments, Mexico 3, 6, 9, 12 or 18 monthly installments and Japan 2–99 for regular plans. Japanese revolving plans require prior issuer approval. Diners excludes regular plans (lines 35–59).

Web merchants configure installmentOptions in /sessions from Web v5.21.0 or in Drop-in or Card Component configuration for /payments from Web v3.15.0. Numeric values are optional when plans is supplied. Mobile alternatives include React Native v2.11.0+, Flutter v1.9.0+, iOS and Android (lines 61–98, 1717–1773).

Custom card forms send installment details in the first /payments request. Japan’s Checkout API v64+ instructions conflict over omitting installments.value (lines 1775–1785, 2572–2585).

A successful first payment charges the shopper immediately. Later charges are automatic without installment webhooks. Check the Settlement details report for success (lines 2568–2570, 3386–3388).

Settlement timing varies by country and plan. In Mexico, merchants need a legal agreement directly with any issuing bank outside Adyen’s list. Card schemes charge merchants an additional installment fee (lines 3390–3413). Test with test card numbers before live use (lines 3415–3419).

> [!warning] Contradiction
> Conflict between the 2026-09-15 Sessions table, which marked values required (lines 75–83), and the 2026-12-27 table, which permits omission when plans is supplied (lines 85–93). December’s Web configuration examples add the same qualification (September lines 879–928, December lines 1724–1773). September’s Japan /payments instructions specified installments.plan and installments.value, with numeric counts of 2–99 for regular and 1 for revolving or bonus (lines 1316–1328). December retains those counts but says installments.value is unnecessary when plural plans is provided, although the field it identifies is singular installments.plan. Both December example groups send plan and value (lines 2572–2585, 2609–2612, 3027–3030). The guide leaves omission based on installments.plan alone unresolved. December adds mobile integration routes alongside the existing Web and custom card form options (September lines 59–73, December lines 61–83). It separates newer and earlier library examples without changing Japan’s documented Checkout API v64 minimum (September lines 99–131, 1316–1337, December lines 109–143, 504–538, 2572–2596, 3009–3014). Country limits, subsequent-charge reconciliation, Mexican issuer agreements and scheme fees, and settlement exceptions remain unchanged (September lines 33–57, 1312–1314, 1709–1736, December lines 35–59, 2568–2570, 3386–3413).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen online credit-card installment guide for Brazil/BRL, Mexico/MXN and Japan/JPY, covering country and network plan options, Web checkout or custom-card setup, payment requests, and later reconciliation and funds timing. The page metadata says last modified 2022-12-21 and this copy was captured 2026-09-15. Its support tables and examples do not prove present merchant, bank, card, or regional eligibility.

### Key takeaways · 2026-09-15

- A successful installment purchase charges the first installment immediately and schedules following installments automatically; cards that support 3D Secure can also use it for authentication. The page lists refunds, partial refunds, separate/partial captures and chargebacks for its three country/currency rows, but those feature marks do not establish a particular transaction outcome (raw lines 19–31).
- Country counts differ: Brazil allows 1–99, Mexico names 3/6/9/12/18 monthly installments, and Japan regular plans allow 2–99. Japan additionally describes regular, revolving and bonus plans; revolving requires prior issuer approval and the network matrix differs by plan (raw lines 33–57).
- Prerequisite routes are Web Drop-in/Components v3.15.0+ or a custom card UI. For Web, `/sessions` installment options are documented from v5.21.0+, while the `/payments` path sets options in the Drop-in or Card Component configuration from v3.15.0+. Sessions offers all-card or brand-specific options with `values`, optional `preselectedValue` and `plans` listed as regular/revolving; the guide’s older table marks `values` required (raw lines 59–90, 458–929). The existing [[adyen-online-payments]] concept records newer exact Web SDK 6.47.0 code accepting plan-only configuration; retain the version difference rather than applying this older table universally.
- With a custom card UI, Brazil/Mexico send valid `installments.value` on the first `/payments` request; the guide says Brazilian merchant-charged installment interest is added to `amount.value`. Japan requires Checkout API v64+ and adds `installments.plan`: regular uses value 2–99, revolving/bonus value 1. The `/sessions` `plans` table lists only regular/revolving while the Japan `/payments` path also documents bonus; these are distinct surfaces, not an all-flow plan list (raw lines 930–945, 1316–1332). Encrypted-card payloads, test endpoints, library-version snippets and idempotency keys are illustrations, not proof of a safe or successful implementation.
- On a successful first payment the guide describes a `/payments` response and AUTHORISATION webhook; it says no webhook arrives for later installment charges, whose success is checked in Settlement details reporting. This does not equate the first authorization with later settlement or bank receipt (raw lines 1312–1314, 1709–1711).
- Payout timing depends on country: Brazil says each settled installment has a 30-day settlement delay, with fee-bearing advances offered; Mexico and Japan say funds are received in full on first-installment settlement, with stated Japan Visa/Mastercard exceptions. Mexico additionally gives a then-supported issuer-bank list and requires a direct legal agreement with other issuing banks, plus an additional scheme fee. These are historical provider statements, not current support or a guarantee of receipt (raw lines 1713–1736). Test with test card numbers before live installments (raw lines 1738–1742).

### Detail locators · 2026-09-15

- Country/currency feature matrix and plan/network choices: raw lines 19–57.
- Web prerequisites, Sessions options and all-card/brand-specific examples: raw lines 59–871.
- Web client configuration examples: raw lines 872–929.
- Brazil/Mexico and Japan custom-UI `/payments` examples and versioned library samples: raw lines 930–1711.
- Country settlement, issuer-bank and test notes: raw lines 1713–1742.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]
- [[adyen-3d-secure]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/cards/credit-card-installments/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/cards/credit-card-installments/2026-09-15|Adyen credit card installments snapshot]]
