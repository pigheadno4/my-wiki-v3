---
title: "Stripe Surcharge"
type: concept
category: technology
tags: [stripe, surcharge, compliance, payment-intent, multicapture, preview, us, canada, australia, new-zealand]
---

## Overview

> [!warning] Contradiction
> The public-preview table, manual amount and version guidance below concern PaymentIntents. The separate US Checkout Sessions guide describes provider-calculated automatic surcharges for the web Payment Element in private preview. See [[source-stripe-payments-advanced-surcharge]].


Stripe PaymentIntent surcharging (public preview) lets merchants offset card processing costs. The November 7, 2026 table lists US/Canada/New Zealand; the May 11, 2026 table also listed Australia. The omission does not establish current Australian permission or prohibition. Merchant is **fully responsible** for compliance with laws, regulations, and card network rules.

## Availability

| Country | Payment methods | Max surcharge |
| --- | --- | --- |
| US | Credit cards only | 3% |
| CA | Credit cards only | 2.4% |
| AU (May 11, 2026 table only; omitted November 7) | All cards | 4% |
| NZ | All cards | 4% |

Requires API version `2026-03-25.preview`.

## Critical Rule

**Stripe does NOT auto-increment `amount`** — you must set `amount` inclusive of surcharge, then track it in `amount_details[surcharge][amount]`.

## `enforce_validation`

| Value | Effect |
| --- | --- |
| `enabled` | Technical max enforced; `maximum_amount` returned |
| `disabled` | No Stripe technical maximum validation or `maximum_amount`; card-funding, regional, legal, and card-network restrictions still apply |
| `automatic` | Default (same as enabled) |

Cannot change after setting.

## Compliance Obligations

- Depending on the rules that apply, disclose the surcharge and total before purchase. Stripe’s prebuilt receipts show the surcharge automatically. On a custom receipt, show the surcharge as a separate amount.
- Notify the acquirer or card network of intent to surcharge if required by the jurisdiction or card network; the page frames its listed duties as obligations that might apply.
- Applicable rules may require consistent surcharging across card networks or card products.
- The customer may need the option to cancel or choose another payment method after disclosure.
- Merchant bears full responsibility for fines/penalties

## Refund Rules

- **Full refund**: implement return of the entire surcharge where required by card-network rules or applicable law.
- **Partial refund**: implement a prorated surcharge return where required (refunded order share × surcharge).

## Feature Compatibility

- ✓ Payment Line Items. The [[source-stripe-payment-line-items-flexible|flexible payment scenarios guide]] covers surcharge and line-item tax field placement.
- ✓ Multicapture (per-capture surcharge; sum ≤ confirmed surcharge)
- ✓ Incremental authorization. You may reduce the surcharge at capture if you capture less than the authorized amount. You cannot increase it, even if the authorization increases.
- ✗ Autocapture with partial authorizations. The [[source-stripe-surcharge#December 29, 2026 · Collect surcharges|December 29 guide]] also excludes invoices, including subscription invoices and payments on the hosted invoice page.

## Terminal iOS 6.2.0 preview

This reader flow is separate from the web examples above. Use `consent`, `setConsent:` and `setSurcharge:` instead of the deprecated names. Omit the configuration for no surcharge: building one with a missing or zero amount now fails. The collection `surchargeNotice` limit is **94 characters**; the consent builder's `notice` limit is **220**. Exceeding either returns `SCPErrorInvalidRequiredParameter`.

Enable `updatePaymentIntent` at collection for a collection notice or a confirmation surcharge. With a positive amount and consent enabled, simulated readers can accept, decline or time out. This tests the response, not account or reader eligibility. See [[source-github-stripe-terminal-ios]].

## Terminal Android 6.2.0 consent

`SurchargeConfiguration.Builder(amount)` requires a positive amount. With `SurchargeConsentCollection.ENABLED`, a supported simulated reader that does not display consent reads `SimulatorConfiguration.simulatedSurchargeConsentResult` **at confirmation**. Exercise acceptance, decline and timeout with simulated S700, WisePOS E and WisePad 3 readers.

Simulated Tap to Pay on Android ignores this preset. It shows `surchargeNotice` during collection and the consent screen at confirmation. Canceling confirmation now closes the screen. On smart readers, handle `CARD_READ_TIMED_OUT` separately from `CANCELED` and preserve reader errors such as `CARD_REMOVED`. The iOS notice limits above are not established for Android by these files. See [[source-github-stripe-terminal-android#Surcharge consent on readers and Tap to Pay]].

## Sources

- [[source-stripe-payments-checkout-surcharge-automatic-surcharge]] — November 7, 2026 US private-preview Checkout guide to enabling provider-calculated surcharges when creating a Session and checking the calculation afterward.

- [[source-stripe-payments-advanced-surcharge]] — November 7, 2026 private-preview guide to provider-calculated automatic surcharges for US Checkout Sessions using the web Payment Element, distinct from the public-preview PaymentIntent integration.


- [[source-stripe-surcharge]] — availability table, enforce_validation, API examples, refund rules, compatibility, migration from private preview

- [[source-stripe-api-checkout-sessions-create#April 2026 preview Checkout automatic surcharge|April 2026 preview Checkout automatic surcharge]] — The April 22, 2026 preview documents Checkout Session Create automatic surcharge calculation and the corresponding Session readback fields.

- [[raw/stripe-changelog-dahlia-2026-03-25-card-not-present-payments-surcharge-configuration-options-2026-11-07]] — 2026-03-25.preview reference. Dated preview card-not-present surcharge configuration.

## December 2026 documentation

- [[source-stripe-surcharge#December 29, 2026 · Collect surcharges|Collect surcharges]] — December 29, 2026 Stripe PaymentIntent surcharge guide for `2026-03-25.preview` covering card limits, capture rules and invoice exclusions
