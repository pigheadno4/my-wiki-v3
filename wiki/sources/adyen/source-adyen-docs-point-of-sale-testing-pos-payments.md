---
title: "Adyen Docs: Test a point-of-sale integration"
type: source
date_ingested: 2026-10-13
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/testing-pos-payments"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/testing-pos-payments/2026-12-27.md"
  - "adyen/docs/point-of-sale/testing-pos-payments/2026-09-15.md"
tags: [adyen, point-of-sale, payment-testing, terminal-api, test-cards]
---

## Overview

Adyen’s 2026-12-27 POS guide directs testers to exercise successful payments, verify transaction status during time-outs and connection problems, simulate acquirer declines and test different cardholder verification methods. Adyen strongly recommends separate live integration testing (lines 17–28).

## Key takeaways

Dummy card tests on a test terminal or in a Mobile solution require a test card and leave live bank accounts unaffected. Results appear in the test Customer Area. B2 sets primarily test brand support. Cards from providers other than Adyen or B2 may be incompatible with Adyen test terminals (2026-12-27, lines 32–65).

For gift-card simulation, use the provider-specific number and vary the last three digits of RequestedAmount to select a Terminal API response. Test the balance check with an amount above EUR 50 (lines 69–113).

NFC wallet testing is live-only. QR wallet testers can run live penny tests in a card-configured wallet app or use the Adyen Payment Simulator. Some methods allow outcome selection. For automatically approving methods, terminal or POS app initiation normally gives approval after 15 seconds and shopper-initiated barcode scanning normally gives immediate approval. Merchant-initiated PIX tests above 10 BRL show no QR code. IRIS results depend on the amount. Specific amount endings can change timing or simulate abandonment or refusal (lines 115–161).

> [!info] Documentation changes
> On 2026-09-15, lines 129–142 described QR simulator flows without distinguishing methods by default behavior. On 2026-12-27, lines 129–142 name the Adyen Payment Simulator, identify selectable outcomes for some methods and limit the section’s instructions to automatically approving methods. The flow defaults, PIX display exception, IRIS amount dependency, barcode guidance and scenario rows remain unchanged (2026-09-15 and 2026-12-27, lines 133–161). The captures establish no rollout date for outcome selection.
>
> The 2026-10-13 wiki overview, line 14, went beyond the September evidence by describing connection recovery and grouping physical-card and QR-wallet examples with simulated Terminal API outcomes. Both captures direct testers to verify transaction status during failure tests without prescribing recovery (2026-09-15 and 2026-12-27, line 24). Both describe dummy physical-card payments and test Customer Area results at lines 32–49, identify Terminal API response fields for gift-card simulations at lines 97–113 and describe QR transaction results at lines 149–161. Neither establishes the wiki’s Terminal API characterization for physical-card or QR examples. The 2026-10-13 wiki detail locator, line 25, also overstated third-party card incompatibility. Both captures say cards from providers other than Adyen or B2 may be incompatible with Adyen test terminals (2026-09-15 and 2026-12-27, line 65). Neither identifies specific incompatible cards.

## Related

- [[adyen]] · [[adyen-payment-testing]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen Docs webpage describes **test integration** coverage for point-of-sale payments before live operation. It routes happy flow, timeout and connection recovery with transaction-status checks, simulated declines, and cardholder verification methods (CVM). Its physical card, gift-card, and QR-wallet examples are test fixtures and simulated Terminal API outcomes; they do not establish a live payment, merchant eligibility, or full production acceptance. The page separately recommends testing the live integration. See [[adyen-payment-testing]], [[adyen-terminal-api]], and [[adyen]].

### Key takeaways · 2026-09-15

- **Physical card tests:** a test terminal or Mobile solution uses a test card for dummy payments with no credits or debits to a live bank account. Adyen's multi-application card can vary brand, language, country/region, currency, and CVM and exercise declines; B2 sets are mainly for brand-support testing in Adyen's test environment. Other providers' test cards may be incompatible with Adyen test terminals. Test payment details appear in test Customer Area. [Raw: Testing credit and debit cards]
- **Gift-card simulation:** the page supplies provider-specific dummy numbers and uses the last three digits of `RequestedAmount` to select simulated Terminal API `Result`, `ErrorCondition`, and refusal/message values. The provider's own test environment and physical test cards may require separate credentials and availability; the page also mentions small-amount live tests for other scenarios. [Raw: Testing gift cards; Gift card numbers; Test scenarios]
- **Wallet limits:** NFC wallets such as Apple Pay are described as live-only for testing. QR wallets can use Adyen's simulator or live in-app penny tests. Merchant-initiated and shopper-initiated QR flows have different simulator behavior; amount endings choose additional simulated approved, abandoned/error, or refused outcomes. The page gives a PIX >10 BRL display exception and routes IRIS amount behavior to separate documentation. [Raw: Testing NFC wallets; Testing QR code wallets; Adyen simulator; Test scenarios]
- **Operational scope:** the checklist includes non-happy flows such as timeout and connection problems with transaction-status verification. Simulated success or failure in this POS page is evidence about a test setup and the named fixture, not proof of Checkout API behavior, live authorization, settlement, or method availability. [Raw: introduction and scenario tables]

### Detail locators · 2026-09-15

- Raw `Testing credit and debit cards` distinguishes Adyen and B2 physical cards, test Customer Area results, and incompatible third-party cards.
- Raw `Testing gift cards` has dummy numbers and a `RequestedAmount` suffix-to-Terminal-API-response table. These numbers are test fixtures.
- Raw `Testing QR code wallets` has distinct merchant- and shopper-initiated simulator flows and a second amount-suffix table. Follow its flow-specific conditions before interpreting an outcome.
- Raw `Testing NFC wallets` states the live-only testing limit. The linked live-integration and individual card guides are navigation targets, not evidence read for this entry.

### Related · 2026-09-15

- [[adyen-payment-testing]] — provider testing hub
- [[adyen-terminal-api]] — in-person message and response context
- [[adyen]] — company and knowledge-status page

## Raw Sources

- [[raw/adyen/docs/point-of-sale/testing-pos-payments/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/testing-pos-payments/2026-09-15|POS testing — Adyen Docs snapshot, 2026-09-15]]
