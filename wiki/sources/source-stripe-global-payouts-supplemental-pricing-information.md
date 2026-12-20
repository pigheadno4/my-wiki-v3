---
title: "November 2026 Global Payouts pricing mechanics"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/global-payouts/supplemental-pricing-information"
raw_files:
  - "stripe-global-payouts-supplemental-pricing-information-2026-11-07.md"
tags: [stripe, global-payouts, pricing, fx]
---

## November 2026 Global Payouts pricing mechanics

The November 7, 2026 supplemental guide describes a fixed fee for each payout, an FX fee for currency conversion, and a platform fee above a monthly volume threshold (raw lines 9–15 and 57–61).

- **Per-payout fee.** Stripe deducts the fixed fee from the balance funding the payout. If the fee is denominated in another currency, Stripe converts it into the funding currency at the mid-market rate before collection. The domestic allowance depends on the sender's country (raw lines 17–23).
- **Cross-border rail fees.** The dated table denominates fees for named local corridors in the destination currency, including US next-day ACH at USD 0.50, same-day ACH at USD 1.00, RTP at USD 2.50 and Fedwire at USD 25.00. Eurozone SEPA and SEPA Instant each list EUR 0.50, UK Faster Payments GBP 0.50, and Australia BECS AUD 0.50 and NPP AUD 2.50. The separate other-country rows for local rails and SWIFT vary by payer location (raw lines 25–46).
- **FX fee.** Stripe applies the higher of the two currencies' fee rates to the converted amount regardless of direction. The capture lists a named group at 0.50% and 135 other currencies at 1.00%. Its example applies the 1.00% BRL rate in both directions between USD and BRL (raw lines 48–55).
- **Platform fee.** The guide describes a flat platform fee on only the volume above USD 1 million per month. It refers readers to the [Global Payouts price list](https://stripe.com/pricing#global-payouts) for the amount and to their account executive for volume-based discounts (raw lines 57–61).
- **Negotiated pricing.** Separate local-rail country groups, SWIFT country groups and FX currency groups apply to custom agreements. Standard self-serve pricing follows its own published schedule (raw lines 63–94).

The guide records the dated fee mechanics and rates. Account-specific fees, allowance values, negotiated terms and the platform rate require their own pricing evidence (raw lines 15, 23 and 57–65).

## Related Pages

- [[stripe]] and [[stripe-index#Money Management Outbound Payments API (v2)|Money Management v2 Outbound Payments index]]
- [[source-stripe-api-changelog#September 2026 preview Global Payouts estimated network fee details|September 2026 preview Quote estimated network fee fields]]
- [[source-stripe-connect-cross-border-payouts-to-recipients-compare-global-payouts#November 2026 Connect cross-border and Global Payouts comparison|Global Payouts and Connect funds-flow comparison]]

## Raw Sources

- [[raw/stripe-global-payouts-supplemental-pricing-information-2026-11-07|November 2026 Global Payouts supplemental pricing guide]]
