---
title: "Stripe Docs — Payments optimization"
type: source
date_ingested: 2026-05-08
date_updated: 2026-12-29
canonical_url: "https://docs.stripe.com/payments/analytics/optimization"
original_format: webpage
raw_files:
  - "stripe-payments-analytics-optimization-2026-12-29.md"
  - "stripe-payments-analytics-optimization-2026-11-07.md"
  - "stripe-payments-optimization-2025.md"
tags: [stripe, authorization-boost, adaptive-acceptance, card-account-updater, network-tokens, ic-plus, payment-optimization, cnp]
---

## December 29, 2026 · Payments optimization

Stripe’s Optimization Dashboard estimates how Authorization Boost affects recovered payment volume, payment counts and success rates for card-not-present payments. IC+ businesses can also assess potential network cost savings from Adaptive Acceptance and network tokens.

- Stripe attributes recovery to the feature most likely responsible for approval. The success-rate chart counts every attempt, including retries, and estimates the rate without optimizations.
- For eligible payments, Adaptive Acceptance can optimize payment data, block likely failures or prevent network penalties. Examples include excessive retry prevention, decline prevention and Data Only 3DS.
- The Dashboard shows savings estimates only for domestic US and Canadian payments, with a display threshold of at least 100 USD equivalent across Adaptive Acceptance and network tokens over the last 12 months. Stripe does not reconcile estimates directly with account fees and excludes potential network token fees that can reduce net savings.

On November 7, 2026, Stripe listed three Adaptive Acceptance cost-saving mechanisms and described their conditions (lines 31–35 and 75–81). On December 29, 2026, Stripe explicitly limited the overview to eligible payments and presented those mechanisms as examples of payment data optimization and attempt prevention (lines 27 and 67–75). The clarification supports treating savings as conditional. The guide documents no new integration step or change to the retry criteria.

Evidence — [[raw/stripe-payments-analytics-optimization-2026-12-29|Payments optimization, December 29]] · December 29, 2026, Adaptive Acceptance lines 20–27, How Adaptive Acceptance can lower costs lines 67–75, cost estimate limits lines 63–65 and 83–85, Authorization Boost impact lines 99–119 and Payment success rate lines 121–126.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The Optimization Dashboard reports **estimated** effects of Authorization Boost features on card-not-present (CNP) payment attempts: recovered payment volume and count, success-rate increase, and network cost savings. The May 8 and November 7, 2026 captures describe the same behavior. Stripe says these estimates do not guarantee outcomes. This page does not establish that a feature is enabled for a particular merchant, that any individual payment would otherwise have failed, or that displayed savings were realized in the account's fees.

## Three Authorization Boost features

| Feature | Documented recovery mechanism | Conditional network cost mechanism |
| --- | --- | --- |
| Adaptive Acceptance | AI reformats requests before authorization or after decline and selectively reattempts; in the US an eligible debit transaction might be retried on a PINless network after a Visa/Mastercard decline. | For IC+ businesses, excessive-retry prevention, decline prevention, and Data Only 3DS may avoid network or scheme fees. |
| Card account updater | Major card-network updater services retrieve changed saved-card PAN or expiry; a later successful payment can use updated information. | None listed. |
| Network tokens | Network-issued credentials substitute for card numbers and can stay current after underlying card data changes. | For eligible interchange pricing and markets, tokens can qualify for lower interchange or avoid outdated-credential scheme penalties. |

The guide explicitly describes AI for Adaptive Acceptance. It describes separate network updater and token mechanisms for the other two; calling all three “AI-driven” overstates the evidence.

## Attribution and estimate boundaries

For each optimized payment, Stripe estimates the likelihood that the optimization caused an approval that otherwise would not have happened. If multiple features touch one payment, it attributes the benefit to the feature most likely responsible. The guide's example is 100 payments × 50 USD × 20% estimated causal likelihood = 1,000 USD estimated recovered volume; it is an illustration, not observed incremental revenue.

Cost savings for IC+ businesses are modeled from interchange and scheme-fee rules and counterfactual network costs. Stripe explicitly says it does **not** reconcile those estimates directly with the fees applied to the account. The Dashboard shows cost-saving estimates only for domestic payments in the US and Canada, though savings may occur elsewhere. It omits possible network-token-use fees such as Visa's VDCU fee, which can reduce net benefit. Adaptive Acceptance and network tokens are the named cost-savings drivers; card account updater has no cost-savings row.

## Dashboard report and chart

Date-range and weekly/monthly aggregation filters apply to charts, metrics, and tables. The per-feature report shows estimated recovered volume, recovered payments, success-rate increase, and cost savings; `Show summary` provides an aggregate view. The download lists payments where optimization features were applied for acceptance-rate benefits and Stripe's estimated contribution likelihood. Its presence is not proof of an actual counterfactual outcome.

The guide says cost savings appear in the Dashboard when the business has at least 100 USD equivalent in estimated savings across Adaptive Acceptance and network tokens over the last 12 months. This display threshold is distinct from the domestic US/Canada scope of cost-estimate display and from merchant eligibility.

The payment-success-rate chart is for **CNP payments only**. It shows the raw attempt rate, which counts repeat attempts for the same purchase, rather than the deduplicated rate based on final purchase outcomes. Its dotted blue line is an **estimated** rate without optimizations, not a measured control group.

## Capture and asset provenance

The two 136-line captures differ in local versus remote image references, italics, heading whitespace, and Markdown table layout. The May capture's downloaded assets, `raw/assets/stripe-authorization-boost.png` and `raw/assets/stripe-payment-success-rate.png`, are historical capture artifacts. The November capture references CDN image URLs; that presentation change supplies no evidence of a changed chart or feature rollout.

## Related

- Company: [[stripe]]
- Concept: [[stripe-authorization-boost]]
- Related source: [[source-stripe-authorization-boost-ab-test]], [[source-stripe-payments-recommendations]]

## Raw Sources

- [[raw/stripe-payments-analytics-optimization-2026-12-29|December 29, 2026 · Payments optimization]]

- [[raw/stripe-payments-analytics-optimization-2026-11-07|November 7, 2026 optimization guide]] — full page with CDN image references.
- [[raw/stripe-payments-optimization-2025|May 8, 2026 optimization guide]] — full page with downloaded local image references.
