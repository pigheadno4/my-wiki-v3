---
title: "November 2026 Connect FX Quotes"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/currencies/fx-quotes-api"
raw_files:
  - "stripe-connect-currencies-fx-quotes-api-2026-11-07.md"
tags: [stripe, connect, fx-quotes, currencies, transfers]
---

## November 2026 Connect FX Quotes

The November 7, 2026 [[stripe|Stripe]] guide shows which conversion leg an FX quote can cover when creating a Connect PaymentIntent or Transfer. It uses default settlement currencies in the examples. If the connected account has enabled the presentment currency through multi-currency settlement, the guide substitutes that currency for the described default. The linked API reference uses `2025-07-30.preview`. The quote-creation examples send `2025-03-31.preview` (raw lines 9–37 and 127–176).

### Quote scope by charge type

| Charge type | Quoted conversion | Platform earnings |
| --- | --- | --- |
| Direct | Presentment to connected settlement, using the PaymentIntent. | The payment quote leaves application-fee FX separate. See the bank availability qualification below. |
| Destination without `on_behalf_of` | Presentment to platform settlement, using the PaymentIntent. The platform-to-connected transfer and application-fee conversions are outside the quote. | `application_fee_amount` credits connected settlement currency. Amount retained through `transfer_data[amount]` stays in platform settlement currency. |
| Destination with `on_behalf_of` | Presentment to connected settlement, using the PaymentIntent. | Both `application_fee_amount` and the retained amount through `transfer_data[amount]` credit connected settlement currency. |
| Separate charges and transfers without `on_behalf_of` | Quote the PaymentIntent into platform currency and the standalone Transfer into connected currency separately. | The platform chooses how much to send at the time of transfer. |
| Separate charges and transfers with `on_behalf_of` | Quote the charge into connected settlement currency. The illustrated transfer stays in that currency. | The platform chooses how much to send at the time of transfer. |

The direct-charge prose says application fees reach the platform in its default currency. The adjacent table says conversion is unnecessary if a bank account or debit card is available for the settlement currency and otherwise uses the platform default. Preserve that bank availability qualification when planning fees. The guide separately flags regional and cross-border policy constraints for several flows (raw lines 19–62, 77–101 and 119–179).

### Refund and payout conversion

Converted refunds use the live refund-time rate regardless of an original FX quote. Stripe charges no new refund conversion fee and retains the original conversion fee. Payouts cannot use an FX quote. The guide describes manual payout from a sufficient non-default balance to the default bank account when there is no account for the source currency. Its payout table says an available bank account or debit card in the balance currency avoids conversion, using the default for that currency if there are multiple. These descriptions and fixtures give no operational result or account-specific availability (raw lines 104–117 and 181–195).

## Related Pages

- [[stripe-fx-quotes-api#Integration Pattern]] — General quote lifecycle and integration.
- [[stripe-connect-transfers#Related routes]] — Separate charge and Transfer routes.
- [[source-stripe-connect-charges#Direct and indirect charges]] — Charge types and settlement context.

## Raw Sources

- [[raw/stripe-connect-currencies-fx-quotes-api-2026-11-07|Connect FX Quotes API guide, captured 2026-11-07]]
