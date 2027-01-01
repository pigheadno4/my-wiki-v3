---
title: "Crypto Onramp Embedded Components REST Errors"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/crypto/onramp/embedded-components-error-codes"
raw_files:
  - "stripe-crypto-onramp-embedded-components-error-codes-2026-12-29.md"
  - "stripe-crypto-onramp-embedded-components-error-codes-2026-11-07.md"
tags: [stripe, crypto, onramp, api-errors]
---

## December 29, 2026 · Crypto onramp error codes

Use the Stripe crypto onramp API error code and returned message to decide whether to correct a request, restart checkout or stop. For `crypto_onramp_ledger_live_sdk_disabled`, remove `enable_ledger_live_sdk` from the session creation request.

- For `crypto_onramp_invalid_parameter`, check whether the named parameter requires `ui_mode=hosted` or a valid IPv4 or IPv6 CIDR subnet. Omit the electronic commerce indicator (ECI) for Mastercard network tokens and include it for Visa network tokens. Don’t retry an unchanged request.
- For `crypto_onramp_unsupported`, if the message says the `PaymentMethod` can no longer be used for this purchase, create a new `PaymentMethod` and a new onramp session, then retry checkout with a fresh cryptogram. Don’t retry if Stripe doesn’t support the customer’s country or region.

The November 7, 2026 catalog lacked the hosted-mode, CIDR and network-token ECI messages, the Ledger Live SDK error and the fresh-cryptogram checkout instructions (lines 40–54, 68–70, 100–108). The December 29, 2026 catalog adds them while retaining the instructions to avoid unchanged invalid requests and stop for unsupported customer countries or regions (lines 35, 42–43, 61).

Evidence — [[raw/stripe-crypto-onramp-embedded-components-error-codes-2026-12-29|Crypto onramp error codes, December 29]] · Crypto onramp error codes, lines 9, 35, 42 and 61–63

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Embedded Components onramp REST errors

The November 7 [[stripe|Stripe]] catalog documents optional `code` values on crypto onramp API errors. Its actionability column asks whether the integration or customer can correct the underlying issue. Use the returned message where the catalog gives several causes for one code. The catalog's code-based corrections are distinct from platform SDK callbacks and checkout session state. [Capture, lines 9–14, 40–54](../../raw/stripe-crypto-onramp-embedded-components-error-codes-2026-11-07.md#L9-L54)

### Request correction and Quotes routes

| Error area | Correction the catalog documents |
| --- | --- |
| Quotes path | The `crypto_onramp_invalid_parameter` message directs integrations with no beta header or with beta v1 to `/v1/crypto/onramp/quotes`. Use `/v1/crypto/onramp_quotes` with beta v2. |
| Session amounts | Set only one of `source_total_amount`, `source_amount`, or `destination_amount`. With `source_total_amount`, also provide `source_currency`, `destination_currency`, `destination_network`, and `preferred_payment_method`. The separate `source_exchange_amount` and `destination_exchange_amount` fields are mutually exclusive. Headless amount errors specify a positive amount with up to two decimal places. |
| Destination selection | Set both `transaction_details.destination_currency` and `transaction_details.destination_network` or omit both. Use a supported pair. A quote with `destination_exchange_amount` requires exactly one `destination_currencies` entry and one `destination_networks` entry. |
| Wallet constraints | `wallet_address` and `wallet_addresses` are mutually exclusive. The request needs a wallet address to lock it, and the invalid-parameter messages cover incompatible networks and attempts to change a locked wallet. For `wallet_addresses`, the addressed networks must appear in `supported_destination_networks`. |
| Skip quote screen | To set `skip_quote_screen=true`, supply `source_currency`, `destination_currency`, `destination_network`, and either `source_amount` or `destination_amount`. |

[Capture, lines 18–34, 40–54, 64–83, 94, 122–123](../../raw/stripe-crypto-onramp-embedded-components-error-codes-2026-11-07.md#L18-L123)

### Retry, pause, or route to support

- **Refresh or correct first.** For `crypto_onramp_quote_expired`, get a fresh quote and retry the operation. For `crypto_onramp_session_error`, follow the message to create a new session, refresh the quote, or ask the customer to verify wallet ownership. For `crypto_onramp_invalid_parameter`, correct the request where possible before retrying.
- **Back off or pause.** The service error and `zerohash_api_error` are marked non-actionable while recommending exponential backoff. If the service error persists, the row suggests a new session or Stripe support. The ZeroHash row directs persistent errors to support. For `crypto_onramp_disabled`, pause requests until Stripe confirms availability.
- **Stop for the named errors.** The catalog says to avoid retrying blocked transactions, unsupportable customers, and unsupported-country transactions. For the broader `crypto_onramp_unsupported` code, handling depends on the message, including whether the customer can select a supported payment method, identity document, or currency.
- **Follow the verification message.** `crypto_onramp_verification_error` can call for completing a step, waiting while verification processes, or contacting support. `crypto_onramp_identity_verification_failed` directs the customer to support without retrying identity verification. The minimum-identity row calls for completing the minimum verification before retrying, using the catalog's own wording. It gives no separate submission-versus-verified status rule for that row. See the dated KYC guide for its own payment-token and session scope.

[Capture, lines 26–29, 73–75, 80–93, 95–121, 124](../../raw/stripe-crypto-onramp-embedded-components-error-codes-2026-11-07.md#L26-L124)

## Related Pages

- [[stripe-crypto-onramp#Quotes API]]
- [[stripe-crypto-onramp#Embedded Components (Headless) Mode]]
- [[source-stripe-crypto-onramp-kyc-integration#Payment-token and session errors]]

## Raw Sources

- [[raw/stripe-crypto-onramp-embedded-components-error-codes-2026-12-29|December 29, 2026 · Crypto onramp error codes]]

- [[raw/stripe-crypto-onramp-embedded-components-error-codes-2026-11-07|Crypto onramp API error codes]]
