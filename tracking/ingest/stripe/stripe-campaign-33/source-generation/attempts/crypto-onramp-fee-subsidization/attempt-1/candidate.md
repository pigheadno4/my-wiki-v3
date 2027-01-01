---
title: "Crypto Onramp Fee Subsidization"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/crypto/onramp/fee-subsidization"
raw_files:
  - "stripe-crypto-onramp-fee-subsidization-2026-11-07.md"
tags: [stripe, crypto, onramp, fees]
---

## November 2026 onramp fee subsidization

The November 7 [[stripe|Stripe]] guide documents a full merchant subsidy for network and transaction fees on selected headless sessions. The user pays only the source amount and Stripe bills the merchant. The default `consumer` setting leaves fees with the user. The feature is US-only for users, requires account access, and is exclusive with revenue share. The guide specifies rejection if the merchant has an active revenue share agreement with a nonzero partner fee, until the fee is removed or zeroed. The app can decide which sessions qualify, and each qualifying session gets the full subsidy. [Eligibility and fee owner](../../raw/stripe-crypto-onramp-fee-subsidization-2026-11-07.md#L9-L25) · [Default and conditional selection](../../raw/stripe-crypto-onramp-fee-subsidization-2026-11-07.md#L52-L70)

On both session Create and Quotes, set `fee_responsibility=merchant` and explicitly pass `ui_mode=headless`. Omitting headless returns HTTP 400 with `crypto_onramp_fee_subsidy_unavailable`, including if the session itself uses Embedded Components. Use `error.message` for the specific cause. This parameter is preview-only. Use a private-preview SDK or a preview API version when calling directly. The curl examples use `2026-10-28.preview;crypto_onramp_beta=v2` and the underscore Quotes route. Sandbox checks compare `source_total_amount` to the pre-fee source amount and check for `fees.subsidy`. [Request and sandbox checks](../../raw/stripe-crypto-onramp-fee-subsidization-2026-11-07.md#L23-L64)

### Billing and reconciliation

Stripe aggregates subsidized fees and charges the Stripe balance after transactions complete. If Stripe later refunds the subsidized session, it reverses the corresponding billed fee. The session retains the original subsidy values, while the fee and reversal appear in the reports. [Billing and refunds](../../raw/stripe-crypto-onramp-fee-subsidization-2026-11-07.md#L72-L76)

- Look for `fees.subsidy` inside each network quote and `transaction_details.fees.subsidy` in session data. The object appears for merchant-paid fees once quote fees are available, and can be absent before a quote with fees is selected. Other fee owners omit the object.
- `original_fee` is the combined network and transaction fee before subsidy. The user's fee is `total_fee_after_subsidization`, documented as zero for this feature at capture. Subtract it from `original_fee` to calculate the subsidy. Use completed-session `original_fee` for billed-fee reconciliation, since the per-network quote value is an estimate.
- **Transactions** displays aggregated Stripe Fee entries typically within 36 hours of the transaction when they are applied to the balance. **Balance summary** shows standalone fees under Additional Stripe fees and completes data for the balance-impact day by noon the following day in the report's time zone. **All Fees** itemizes the sessions in an aggregated fee entry, with data available within 96 hours of balance impact.

[Fee fields and estimate scope](../../raw/stripe-crypto-onramp-fee-subsidization-2026-11-07.md#L78-L123) · [Reports and list-based reconciliation](../../raw/stripe-crypto-onramp-fee-subsidization-2026-11-07.md#L125-L153)

## Related Pages

- [[stripe-crypto-onramp#Embedded Components (Headless) Mode]]
- [[stripe-crypto-onramp#Quotes API]]
- [[source-stripe-crypto-onramp-embedded-components-integration#Headless session Checkout API]]

## Raw Sources

- [[raw/stripe-crypto-onramp-fee-subsidization-2026-11-07|Crypto onramp fee subsidization guide]]
