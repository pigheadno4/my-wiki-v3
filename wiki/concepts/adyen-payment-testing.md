---
title: "Adyen Payment Testing"
type: concept
category: technology
tags: [adyen, testing, online-payments, payment-modifications, webhooks]
---

## Overview

Adyen's payment-testing guide provides test credentials, values, and scenario-specific triggers for checking whether an integration handles ordinary payments and payment modifications before going live. Its coverage spans redirect return and authorization status, capture and cancellation, refunds and reversals, authorization adjustments, encrypted card details, third-party authentication data, and Level 2/3 data.

## Simulation and outcome boundary

These fixtures exercise test integration behavior; they do not prove production availability, merchant or payment-method eligibility, or a live authorization, capture, refund, settlement, or funding outcome. In particular, the guide demonstrates later `CAPTURE_FAILED` and `REFUND_FAILED` events after successful modification webhooks and says either failed-modification simulation can take up to 24 hours. A single partial manual capture cancels the remaining amount, while multiple partial manual captures require Adyen Support enablement.



## White POS test card v1 boundary

Adyen's white physical POS test card v1 has currency-selected Mastercard/Maestro applications and amount/currency-selected CVM or decline simulations. It cannot test contactless payments or mobile Tap to Pay; the guide points to green-blue v2.4+ for those. Repeated incorrect PIN attempts can make the test card unusable. Simulation tables and raw refusal details are test fixtures, not live issuer or card-network behavior. The pinned v1 page does not state that the card is retired. [[source-adyen-docs-point-of-sale-testing-pos-payments-test-card-v1]]
## December 27, 2026 guide revisions

For card payout tests the December guide identifies eligible Visa test cards and describes a `Y` result in `payoutEligible`. The September table lacked those labels. This is test evidence only. [[source-adyen-docs-development-resources-test-cards-and-credentials-test-card-numbers]]

For Trustly, December directs testers to invent a login ID in the format requested by the bank. September directed them to Trustly-provided credentials. Use the displayed passcode when prompted in the test environment. [[source-adyen-docs-development-resources-test-cards-and-credentials-alternative-payment-method-credentials]]

**In-person payment testing.** The October 13 summary overstated the September guide. Both captures call for checking transaction status during timeout and connection tests without prescribing recovery. They distinguish physical test card payments, gift-card simulations with Terminal API response fields and QR wallet test results. Cards from providers other than Adyen or B2 may be incompatible with Adyen test terminals.

December clarifies that some QR methods in the Adyen Payment Simulator let testers select an outcome. The documented default timing applies to methods that automatically approve. Check the amount scenarios and the PIX and IRIS exceptions before interpreting a result. NFC wallet testing requires live testing. See [[source-adyen-docs-point-of-sale-testing-pos-payments]].

## Sources

- [[source-adyen-docs-development-resources-test-cards-and-credentials]] — 2023-modified test-credentials landing page routing to card numbers, alternative-method credentials, and custom test-card creation (2026-09-15 snapshot; navigation only).


- [[source-adyen-docs-development-resources-testing-result-codes-cvc-cvv-cid-result-codes]] — 2026-12-27 · Adyen Checkout guide to testing card CVC/CVV/CID results in the server-side Sessions and Advanced flows.


- [[source-adyen-docs-development-resources-testing-risk-features]] — 2026-09-15 test-only routes for simulated chargebacks, configured RevenueProtect rules, AVS fixtures and Auto Rescue retry/link triggers; no live risk or payment outcome inference.


- [[source-adyen-docs-development-resources-test-cards-and-credentials-create-test-cards-test-cards-api]] — 2026-09-15 test-platform TestCard API reference for custom ranges, required credentials, per-range creation result codes, and parent-guide role/example qualifications.


- [[source-adyen-docs-development-resources-test-cards-and-credentials-create-test-cards]] — 2026-09-15 Adyen guide to Customer Area or API creation of custom test card ranges, role and range checks, and test-only funding boundary.


- [[source-adyen-docs-development-resources-testing-result-codes]] — 2026-09-15 Checkout test guide for `/payments` result/refusal triggers through holder name or requested test acquirer code, including method-specific simulator and response distinctions.


- [[source-adyen-docs-point-of-sale-testing-pos-payments-b2-test-cards]] — Adyen Docs 2026-09-15 guide to B2 physical Europe/North America POS test-card sets, card-edition caveat, offline/CVM limits, and MKE expiration rule.


- [[source-adyen-docs-point-of-sale-testing-pos-payments-test-card-v1]] — 2026-09-15 Adyen white POS test-card v1 guide for applications, CVM/decline simulations, contactless exclusion, card-blocking, and refusal-field warnings.


- [[source-adyen-docs-point-of-sale-testing-pos-payments-test-card-v3]] — Adyen Docs 2026-09-15 guide to physical white-green v3 POS test-card applications, CVM and decline simulations, and its offline-test limit.


- [[source-adyen-docs-point-of-sale-testing-pos-payments-test-card-v2]] — 2026-09-15 Adyen webpage guide to the physical blue-green POS test card v2, application/currency and CVM triggers, offline counters, and simulated decline conditions; version 2.4+ for contactless/Tap to Pay.


- [[source-adyen-docs-point-of-sale-testing-pos-payments]] — 2026-12-27 · Adyen’s 2026-12-27 POS integration testing guide covers dummy card payments, gift-card simulation and payment-method-specific QR wallet tests.


- [[source-adyen-docs-online-payments-donations-testing]] — Giving-specific test-card and environment verification guide (webpage snapshot, 2026-09-15), with separate live campaign and donation checks.


- [[source-adyen-docs-development-resources-testing-3d-secure-2-authentication]] — Adyen 3DS2 test-scenario and card fixture guide (webpage snapshot, 2026-09-15) for browser/native challenges, Advanced-flow actions, standalone-authentication webhooks, and no-liability-shift simulation.


- [[source-adyen-docs-risk-management-disputes-api-test-applicable-dispute-reasons]] — test-environment chargeback simulation through `holderName`, capture, dispute webhooks, and test accept/defend actions, with scenario and timing limits (webpage snapshot, 2026-09-15)


- [[source-adyen-docs-development-resources-test-cards-and-credentials-test-card-numbers]] — 2026-12-27 · Adyen’s online test card catalog identifies Visa cards for successful card payout testing on the Adyen test platform.


- [[source-adyen-docs-development-resources-test-cards-and-credentials-alternative-payment-method-credentials]] — 2026-12-27 · Adyen’s December 27, 2026 alternative payment methods test credentials guide covers method-specific simulations and live payment checks for existing online payments integrations.


- [[source-adyen-docs-development-resources-testing]] — webpage snapshot (2026-09-15) routing prerequisites and client/server/webhook coverage for full online-payments integration testing before live acceptance

- [[source-adyen-docs-development-resources-testing-payments-and-modifications]] — webpage snapshot (2026-09-15) routing test payment and modification scenarios, prerequisites, expected webhooks, and simulation warnings
