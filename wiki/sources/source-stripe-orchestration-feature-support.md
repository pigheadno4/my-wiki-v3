---
title: "Stripe — Orchestration: Supported Features"
type: source
date_ingested: 2026-05-11
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/orchestration/feature-support"
raw_files:
  - "stripe-payments-orchestration-feature-support-2026-12-29.md"
  - "stripe-payments-orchestration-feature-support-2026-11-07.md"
  - "stripe-orchestration-feature-support-2026.md"
tags: [stripe, orchestration, multi-processor, adyen, braintree, worldpay, feature-support, private-preview]
---

## December 29, 2026 · Supported Orchestration features

Stripe’s December 29, 2026 private-preview matrix lists live payment routing, percentage-based routing and network tokens for all five processors. Only Adyen supports dispute notifications, and Braintree alone lacks processor account overrides.

- Unsupported features normally return HTTP 400 `orchestration_unsupported`, naming the first unsupported feature. A Stripe representative can enable error protection during onboarding so Stripe can route the payment to itself. This also applies to cross-processor retries unless failover began with Stripe, which avoids a duplicate Stripe attempt.
- Manual capture excludes multicapture. `statement_descriptor_suffix_kanji` is unsupported and `statement_descriptor_suffix_kana` is limited to Adyen. Apple Pay and Google Pay DPANs exclude 3DS, and Adyen excludes Google Pay FPANs.
- You can initiate a preemptive refund while a PaymentIntent is `processing`. Stripe submits the refund request to the corresponding processor after payment success and fails the request if the payment fails.

November 7, 2026 listed Adyen, Braintree and Worldpay WPG, marked Worldpay WPG network tokens unsupported and had no separate routing or dispute notification rows (lines 35–47). December 29, 2026 adds dLocal and PXP, marks network tokens and both routing options supported across all five, and lists dispute notifications only for Adyen. Both added processors support account overrides, while Braintree remains excluded (lines 33–50). The private-preview scope and error protection rules are unchanged (both captures, lines 9–29).

Evidence — [[raw/stripe-payments-orchestration-feature-support-2026-12-29|Supported Orchestration features, December 29]] · December 29, 2026, lines 9–25 for preview access and validation, Error protection line 29, Supported features lines 33–50 for the matrix and lines 52–58 for exceptions.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The May 11 and November 7, 2026 guides document Stripe Orchestration's private-preview feature support for three external processors: Adyen, Braintree and Worldpay WPG. November adds a processor account override row and an [email request for preview access](https://docs.stripe.com/payments/orchestration/feature-support.md#orchestration_preview). The documentation-site form requests access. Account approval and enablement are separate.

## Error Behavior and Optional Protection

By default, an unsupported requested feature produces HTTP 400 `orchestration_unsupported`, with the first unsupported feature identified in the error. A Stripe representative can enable error protection during onboarding. With that opt-in, Stripe can attempt to process a payment on Stripe when the selected main or retry processor lacks a required feature. The feature-support captures say Stripe considers error protection during cross-processor retries and ignores it if failover occurred and the original processor was Stripe, avoiding a duplicate Stripe attempt.

If Stripe was the main processor and its attempt fails, the separate May and November implementation guides say Stripe evaluates whether the configured retry processor can handle the payment. Feature incompatibility skips that processor. Independent restrictions still apply, including the separate 3DS conditions. These are distinct checks from suppressing a duplicate Stripe attempt. A fallback attempt, an eligible retry or routing configuration alone leaves the payment outcome open. See [[source-stripe-orchestration-route-payments]] and [[source-stripe-orchestration-retries]].

## Feature Support Matrix

| Feature | Adyen | Braintree | Worldpay WPG |
| --- | --- | --- | --- |
| Automatic confirmation | Yes | Yes | Yes |
| Automatic capture | Yes | Yes | Yes |
| Manual capture | Yes | Yes | Yes |
| Full refunds | Yes | Yes | Yes |
| Partial refunds | Yes | Yes | Yes |
| 3DS | Yes | Yes | Yes |
| Statement descriptors | Yes | Yes | Yes |
| Wallets (Apple Pay, Google Pay) | Yes | Yes | Yes |
| Network tokens | Yes | Yes | No |
| Recurring transactions | Yes | Yes | Yes |
| Processor account overrides (November 7, 2026 capture) | Yes | No | Yes |

The May 11 capture documents the shared rows through recurring transactions. The November capture adds processor account override support for Adyen and Worldpay WPG and lists Braintree as unsupported for this feature. Braintree remains a listed processor for its other supported features.

The November rules guide lets a merchant select an already configured account of a supported processor under a Dashboard rule action. Main and retry processor accounts can be selected independently. An unset choice uses the processor account logic established at onboarding. Account overrides apply within the selected processor. The dated documents give no PaymentIntent or SDK field for the override and establish no account-specific activation. See [[source-stripe-orchestration-rules#Override Processor Account Logic]].

## Feature-Specific Qualifications

- **Capture.** Both captures list manual capture with multicapture unsupported.
- **Statement descriptors.** Both captures mark `statement_descriptor_suffix_kanji` unsupported and list `statement_descriptor_suffix_kana` for Adyen only.
- **Wallets.** The Apple Pay and Google Pay support row is subject to both captures' restriction on 3DS with device primary account numbers (DPAN). Google Pay funding primary account numbers (FPAN) are unsupported on Adyen. The wallet guide separately covers saved-method confirmation with `off_session=true` and re-prompting a customer who is present. See [[source-stripe-orchestration-wallet-payments]].
- **Preemptive refunds.** Both captures describe initiating a refund while its PaymentIntent is `processing`. Stripe submits the request to the corresponding processor after the payment succeeds. If the payment fails, the refund request fails. Submission leaves the refund outcome to be established separately.

## Related Pages

- [[stripe-orchestration]] — product concept and routing boundaries
- [[source-stripe-orchestration-rules]] — Dashboard rules and override account selection
- [[source-stripe-orchestration-route-payments]] — payment routing and error prevention
- [[source-stripe-orchestration-retries]] — retry behavior
- [[source-stripe-orchestration-wallet-payments]] — eligible wallet routing and saved-method constraints
- [[stripe]] — company page

## Raw Sources

- [[raw/stripe-payments-orchestration-feature-support-2026-12-29|December 29, 2026 · Supported Orchestration features]]

- [[raw/stripe-payments-orchestration-feature-support-2026-11-07|November 7, 2026 feature support guide]] — full matrix and preview request
- [[raw/stripe-orchestration-feature-support-2026|May 11, 2026 feature support guide]] — verbatim feature support guide (43 lines)
