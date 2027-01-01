---
title: "Stripe — Orchestration: Cross-Processor Retries"
type: source
date_ingested: 2026-05-11
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/orchestration/retries"
raw_files:
  - "stripe-payments-orchestration-retries-2026-12-29.md"
  - "stripe-payments-orchestration-retries-2026-11-07.md"
  - "stripe-orchestration-retries-2026.md"
tags: [stripe, orchestration, retries, multi-processor, 3d-secure, adaptive-acceptance, radar, private-preview]
---

## December 29, 2026 · Cross-processor retries with Orchestration

Stripe Orchestration can automatically retry an eligible failed payment on a different processor. The December 29, 2026 private-preview guide changes the example of an unsupported feature while retaining the same retry eligibility rule.

- In the Dashboard under Payments → Orchestration → Rules, configure an `Action` with a main processor and a retry processor. Duplicate existing rules before editing the draft.
- If the first main-processor attempt involves 3DS and authentication fails or the payment still fails after successful authentication, Orchestration skips the cross-processor retry and sends `payment_intent.payment_failed`. It also skips a retry processor that lacks a feature the payment uses.
- When Stripe is the main processor, a Stripe block counts as a decline for retry purposes. With Adaptive Acceptance enabled and Stripe as the main processor, Stripe may make an additional attempt on a declined transaction before triggering a cross-processor retry. When Stripe is the retry processor, it may make both a cross-processor retry and an Adaptive Acceptance retry.

On November 7, 2026, line 32 used Stripe Connect `on_behalf_of` as the unsupported-feature example. On December 29, 2026, line 32 uses `statement_descriptor_suffix_kanji`. Both captures say to skip an incompatible retry processor. The example substitution establishes no change in support for either parameter. Dashboard wording changed at lines 15–17 in both captures without changing the setup steps.

Evidence — [[raw/stripe-payments-orchestration-retries-2026-12-29|Cross-processor retries with Orchestration, December 29]] · December 29, 2026, Set up payment retries in the Dashboard, lines 15–22, Cross-processor retry behavior, lines 30–36, and Join the private preview, lines 38–54.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The May 11 and November 7, 2026 guides describe private-preview rules that can retry eligible failed payments on a processor different from the one that made the original attempt. November adds an email request path and a registration example for `orchestration_preview` in lines 38–54 of the November capture. Submitting the form does not grant access. Rule activation is a separate step. [November preview request form](https://docs.stripe.com/payments/orchestration/retries.md#orchestration_preview)

## Set up the retry rule

Open **Payments → Orchestration → Rules** in the Dashboard. In the rule builder add an **Action** with **Main processor** for the original attempt and **Retry processor** for the cross-processor attempt after an eligible failure. Duplicate an existing rule and edit the resulting draft. The Rules guide specifies that drafts only affect payments after activation, sandbox rules do not affect live payments, and each environment can have one active set. [[source-stripe-orchestration-rules]]

## Cross-processor retry behavior

These cases are described in both captures.

| Scenario | Documented behavior |
| --- | --- |
| 3DS was attempted on the first attempt on the main processor | If authentication fails, or succeeds but that payment attempt still fails, Orchestration skips cross-processor retry and sends `payment_intent.payment_failed`. |
| The configured retry processor lacks a required payment feature, such as Connect `on_behalf_of` | Orchestration skips that incompatible retry processor after the original attempt fails. |
| Stripe is the main processor and blocks the payment, for example through Radar | Orchestration treats the block as a decline and retries on the configured alternate, subject to retry eligibility. |
| Adaptive Acceptance enabled with Stripe as main processor | Stripe may make an additional Stripe-side attempt before the cross-processor retry. |
| Adaptive Acceptance enabled with Stripe as retry processor | Stripe may make a cross-processor retry followed by a separate Adaptive Acceptance attempt on Stripe. |

Adaptive Acceptance attempts are conditional. These branches describe retry decisions, separate from the final payment and settlement outcomes.

## Unsupported-feature validation and error protection

The feature-support guides document HTTP 400 with code `orchestration_unsupported` when the request uses an unsupported feature. The message identifies the first unsupported feature. This request validation is distinct from the `payment_intent.payment_failed` webhook in the first-attempt 3DS branch.

With opt-in error protection, Stripe can route a payment requiring an unsupported feature to Stripe instead of the otherwise selected processor. When the original processor was Stripe and the payment enters cross-processor failover, the guides say Stripe ignores error protection to avoid a duplicate Stripe attempt. The November routing guide separately checks the configured alternate for compatibility. An otherwise eligible retry can use a compatible alternate. An alternate that lacks a required feature is skipped. [[source-stripe-orchestration-feature-support]] · [[source-stripe-orchestration-route-payments]]

## Related Pages

- [[stripe-orchestration]] — Orchestration and retry decision scope
- [[source-stripe-orchestration-rules]] — Rule actions, draft and activation workflow
- [[source-stripe-orchestration-feature-support]] — Compatibility, validation errors and optional error protection
- [[source-stripe-orchestration-route-payments]] — Routing and fallback guide
- [[stripe]] — Stripe company page

## Raw Sources

- [[raw/stripe-payments-orchestration-retries-2026-12-29|December 29, 2026 · Cross-processor retries with Orchestration]]

- [[raw/stripe-payments-orchestration-retries-2026-11-07]] — 2026-11-07 full webpage capture (54 lines)
- [[raw/stripe-orchestration-retries-2026]] — 2026-05-11 full webpage capture (40 lines)
