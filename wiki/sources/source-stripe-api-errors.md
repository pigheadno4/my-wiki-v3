---
title: "Stripe — REST API Errors"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/errors"
raw_files:
  - "stripe-error-codes-2026-12-29.md"
  - "stripe-error-codes-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-08-26-adds-payment-method-error-codes-2026-11-07.md"
  - "stripe-changelog-endive-2026-09-30-failed-tax-calculation-error-2026-11-07.md"
  - "stripe-changelog-clover-2025-09-30-financial-connections-payment-method-error-codes-2026-11-07.md"
  - "stripe-changelog-acacia-2024-12-18-network-advice-code-network-decline-code-2026-11-07.md"
  - "stripe-changelog-2022-11-15-adds-decline-codes-paymentintent-paymentmethod-2026-11-07.md"
  - "stripe-api-request-ids-2026-11-07.md"
  - "stripe-api-errors-2026-11-07.md"
tags: [stripe, api-v1, errors, http, declines, idempotency]
---

## December 29, 2026 · Error codes

For `account_invalid`, Stripe’s December 29, 2026 catalog directs platforms to check both the account ID and the platform connection. It documents HTTP `403` for inaccessible accounts identified in the request header or path and adds guidance for v2 Account rejection and customer-related errors.

- `account_invalid` can mean the account does not exist, is disconnected or no longer grants the platform access. Stripe documents HTTP `403` with this code instead of `resource_missing` in those cases.
- `account_rejection_not_permitted` covers a platform’s inability to reject or unreject a v2 Account. For rejection, the platform must bear responsibility for negative balances and the account must have the `merchant` configuration. The row does not specify separate prerequisites for unrejection.
- For `action_blocked`, contact an account administrator who can edit Dashboard approval rules.
- For `customer_max_payment_methods`, detach payment methods from the affected customer-configured v2 Account or v1 Customer, or use another corresponding customer account or Customer.
- For `customer_tax_location_invalid`, supply `country` and `postal_code` under `identity.individual.address` for v2 individuals or `identity.business_details.address` for v2 businesses. A v1 Customer still needs at least a two-letter ISO country code and postal code.

On November 7, 2026, `account_invalid` described an invalid `Stripe-Account` header ID. December 29 covers API key access through the header or request path and specifies HTTP `403` instead of `resource_missing` for missing, unconnected or access-revoking accounts (November line 25, December line 25). December adds the v2 rejection row and directs readers to an account administrator for approval rules where November advised modifying or removing the rule directly (November lines 26–28, December lines 26–29). The payment-method limit and tax-address entries retain the earlier Customer guidance as v1 and add v2 Account remedies (November lines 64 and 66, December lines 65 and 67). The SEPA link moves from `/sources/sepa-debit.md` to `/payments/sepa-debit.md` with the same unsupported-account description (November line 172, December line 173). These edits document troubleshooting guidance without establishing a service rollout date.

Evidence — [[raw/stripe-error-codes-2026-12-29|Error codes, December 29]] · December 29, 2026, Error codes, lines 9–17, 25–29, 65–67, 169 and 173.

Related — [[stripe]] · [[stripe-api-operations]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] REST reference describes HTTP status codes and API error fields. In general, `2xx` indicates request success, `4xx` indicates failure given the supplied information, and `5xx` indicates a Stripe server error. A `4xx` can be a failed payment or a request problem (raw lines 7–26).

## HTTP status and error type

- `401` means no valid API key was supplied, and `403` means the key lacks permission. `402` means the parameters were valid but the request failed. `409` indicates a request conflict, possibly involving an idempotency key. `424` points to a failed external dependency. For `429` rate limiting, Stripe recommends exponential backoff (raw lines 17–26).
- The error `type` is one of `api_error`, `card_error`, `idempotency_error` or `invalid_request_error`. Stripe describes an idempotency error when an `Idempotency-Key` is reused with a request whose endpoint or parameters do not match the first request (raw lines 28–33 and 82–88).

- [[raw/stripe-changelog-2011-06-21-exceptions-unrecognized-api-parameters-2026-11-07]] — 2011-06-21 historical Stripe API change. Errors now produce exceptions for unrecognized API parameters.

- [[raw/stripe-changelog-2015-09-08-rate-limited-requests-return-429-no-rate-limit-2026-11-07]] — September 2015 archived change to HTTP 429 for rate-limited requests and removal of the historical `rate_limit` error code.

- [[raw/stripe-changelog-2015-10-12-invalid-parameters-throw-400-error-2026-11-07]] — October 2015 archived change from HTTP 402 to 400 for missing required card or bank-account parameters in the documented creation flows.

- [[raw/stripe-changelog-2016-10-19-insufficient-permissions-throw-403-error-2026-11-07]] — 2016-10-19 historical Stripe API note. Using insufficient permissions to make API requests now throws an HTTP 403 error.

- [[raw/stripe-error-handling-2026-11-07]] — Stripe SDK error-handling language selector.

- [[source-stripe-api-idempotent-requests#November 2026 Stripe advanced HTTP error handling]] — Dated retry, idempotency and low-level HTTP failure guidance.

## Declines and diagnostic fields

Use `code` for the short programmatic error identifier when present. For a card issuer decline, `decline_code` gives the reason and `advice_code` gives next-step guidance when provided. The nullable network fields have separate meanings. This REST error reference describes `network_advice_code` as two digits and `network_decline_code` as alphanumeric. The separate November [Card declines guide](https://docs.stripe.com/declines/card) describes two-to-four-digit network response codes in its declined-charge discussion. Keep the descriptions scoped to their respective sources when interpreting codes (Errors raw lines 37–59, Card declines capture lines 27–33). See [[stripe-declines]] for payment outcome and retry context.

The payload can point to a Dashboard request log via `request_log_url` or attach a nullable payment-related object when the request involves it. `payment_method_type` is only populated for invoice-related errors and applies when the error is specific to the method type (raw lines 61–80).

- [[source-stripe-api-invoices-pay#December 2017 declined Invoice payment behavior]] — December 2017 Invoice Pay card error on a declined charge.

- [[raw/stripe-changelog-acacia-2024-09-30-error-code-invalid-mandate-reference-prefix-2026-11-07]] — 2024-09-30.acacia reference. Acacia invalid mandate reference prefix error.

- [[raw/stripe-changelog-acacia-2024-09-30-error-code-transaction-limit-2026-11-07]] — 2024-09-30.acacia reference. Acacia transaction-limit error.

- [[source-stripe-api-charges-object#January 2025 Acacia Charge outcome and error advice codes]] — 2025-01-27.acacia reference. Charge outcome advice_code and versioned error response hashes.

- [[source-stripe-api-changelog#January 2026 preview Outbound Setup Intent errors]] — 2026-01-28.preview reference. Dated preview Outbound Setup Intent error codes and separate operation scope.

### November 2026 Stripe API error code catalog

The November 7 catalog points to Workbench for logged requests. Some API errors include a short `code`. When present, the catalog says `doc_url` links to that code's entry. For an issuer-declined card charge returning an API error, inspect the separate `decline_code` (catalog raw lines 5–17, 48–49).

- For `charge_already_captured` or `charge_already_refunded`, inspect the charge or its refunds to see whether the intended action is already complete. `capability_not_active` points to the response's capabilities array. `billing_invalid_mandate` calls for first confirming the PaymentMethod on-session with a PaymentIntent or SetupIntent (catalog raw lines 45–55).
- For Vault and Forward, the catalog advises retrying `forwarding_api_retryable_upstream_error` later. With `forwarding_api_upstream_error`, bytes might already have been sent and remote state can be indeterminate, so check the destination. `idempotency_key_in_use` describes simultaneous use. The catalog advises retrying intermittent `lock_timeout` and reducing concurrency on the same object if frequent (catalog raw lines 73–80 and 109–110).
- For the listed expired or failed PaymentIntent and SetupIntent attempts, check `last_payment_error` or `last_setup_error` and supply a new payment method as described. `token_already_used` requires a new token before retrying. `token_in_use` is concurrent token use (catalog raw lines 122–132, 148–149, 173–178 and 198–201).

The catalog includes a `rate_limit` row recommending exponential backoff (catalog raw line 164). The September 2015 archived change above describes historical removal of that code for its documented transition. The catalog is a dated code lookup. Use the relevant operation reference and request context to determine how a code applies.

### November 2022 PaymentIntent and PaymentMethod failure codes

The `2022-11-15` release adds five decline codes to the PaymentIntent and PaymentMethod APIs (Changelog raw lines 5–19 and 23–30).

- `payment_intent_payment_attempt_expired`
- `payment_method_customer_decline`
- `payment_method_provider_timeout`
- `payment_method_not_available`
- `payment_method_provider_decline`

The note lists the additions together and links to `2024-06-20` API references. It gives no example payload, mapping to a particular response property, or retry guidance. See [[source-stripe-decline-codes|Stripe decline codes]] for separate method-specific lookup.

### December 2024 Acacia network advice and decline codes

The `2024-12-18.acacia` changelog adds `network_decline_code` for card-network decline reasons and `network_advice_code` for network guidance on handling a decline. The REST table lists both on `StripeError`, [[source-stripe-api-charges-object#Authorization, capture, refunds and balance|`Charge.outcome`]], `Invoice.last_finalization_error`, `PaymentIntent.last_payment_error`, `SetupAttempt.setup_error` and `SetupIntent.last_setup_error` (changelog raw lines 5–17, 62–69).

Python lists the object locations and PHP lists `StripeError`. Consult the binding table for other SDKs. The release gives no retry map or universal population rule. See [[stripe-declines#Network Decline Codes|network-specific decline code references]] for separate interpretation guidance (changelog raw lines 19–58).

### September 2025 Clover Financial Connections payment method errors

The September 30, 2025 Clover release adds specific errors for creating a `us_bank_account` PaymentMethod with `financial_connections_account` when Stripe is still retrieving the account or routing numbers or those numbers are unavailable. Previously the release says this appeared as an invalid request without a specific code.

- `financial_connections_account_pending_account_numbers` means retry the request later.
- `financial_connections_account_unavailable_account_numbers` means prompt the customer to link a different bank account.

The REST table adds both codes to `StripeError`, Invoice `last_finalization_error`, PaymentIntent `last_payment_error`, SetupAttempt `setup_error`, and SetupIntent `last_setup_error`. These are schema locations. The prose describes the trigger for the PaymentMethod creation path above. Ruby, Java, and .NET are marked unaffected in Changes. The direct API upgrade uses `Stripe-Version: 2025-09-30.clover`. The release gives no HTTP status, example payload, retry interval, retry ceiling, or subsequent success guarantee. See [[source-stripe-ach-direct-debit#Timing and verification|ACH verification]] for the separate product timing guidance.

### August 2026 Dahlia payment method error codes

The August 26, 2026 Dahlia changelog adds `authentication_failure`, `expired_payment_method`, `incorrect_postal_code`, and `payment_method_restricted`. The first three cover failures across payment method types, countries and regions beyond the earlier object-specific authentication errors, `expired_card`, and `incorrect_zip`. `payment_method_restricted` identifies issuer or platform restrictions, such as restrictions after a card is reported lost or stolen. The release removes no existing codes and requires no immediate action. (Changelog raw lines 9–24.)

The REST table adds the codes to `Invoice.last_finalization_error`, `PaymentIntent.last_payment_error`, `SetupAttempt.setup_error`, `SetupIntent.last_setup_error`, `StripeError`, and `Terminal.Reader.action.api_error`. The Ruby, Java and .NET change sections list no binding changes. Direct REST uses `Stripe-Version: 2026-08-26.dahlia`. The listed schemas give no per-method trigger, HTTP status, retry rule or sample response. See [[source-stripe-decline-codes|decline-code reference]] for separately documented outcomes. (Changelog raw lines 28–79.)

### September 2026 Endive failed Tax Calculation error

The September 30, 2026 Endive changelog adds `failed_tax_calculation` and a new message when automatic tax cannot complete. Add the code to existing automatic-tax error handling. Stripe directs callers who encounter it to contact Stripe Support. The prose names Tax Calculation Create and Preview, Invoice Finalize, Pay and Retrieve, and Subscription Create and Update (changelog raw lines 9–25).

The REST table separately lists the code on `StripeError`, `Invoice.last_finalization_error`, `PaymentIntent.last_payment_error`, `QuotePreviewInvoice.last_finalization_error`, `SetupAttempt.setup_error`, `SetupIntent.last_setup_error` and `Terminal.Reader.action.api_error`. The table gives schema locations without mapping individual operations to those locations (raw lines 29–33).

The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.endive` (raw lines 73–80). The note gives no literal message, HTTP status, underlying failure cause, or retry rule. See [[source-stripe-api-tax-calculations-create#Limits and tax date|Tax Calculation Create]] for the separate operation reference.

### Request IDs

The [2026-11-07 Request IDs reference](https://docs.stripe.com/api/request_ids) says each API request has a request identifier. Find it in the `Request-Id` response header or in the URL of its individual Dashboard request log. Stripe asks for the identifier when contacting Support about a specific request (lines 14–16).

The curl illustration prints the response headers (lines 7–12). `Request-Id` identifies the request for troubleshooting. The separate `Idempotency-Key` request header is the input discussed under HTTP status and error type above.

## Detail locators

- HTTP status summary, raw lines 15–26.
- Error type descriptions and enum, raw lines 28–33 and 82–88.
- Field schema for advice, decline, messages, logs and related resources, raw lines 35–80.

## Related

- [[source-stripe-api-authentication]] — API credential and permissions context.
- [[source-stripe-api-versions]] — request and response versioning.
- [[source-stripe-card-declines]] — network-code interpretation and payment retry guidance.

## Raw Sources

- [[raw/stripe-error-codes-2026-12-29|December 29, 2026 · Error codes]]

- [[raw/stripe-error-codes-2026-11-07|November 2026 capture]]

- [[raw/stripe-changelog-dahlia-2026-08-26-adds-payment-method-error-codes-2026-11-07|August 26, 2026 Dahlia payment method error codes changelog]]
- [[raw/stripe-changelog-endive-2026-09-30-failed-tax-calculation-error-2026-11-07|September 2026 Endive failed Tax Calculation error]]
- [[raw/stripe-changelog-clover-2025-09-30-financial-connections-payment-method-error-codes-2026-11-07|September 30, 2025 Clover Financial Connections payment method errors changelog]]
- [[raw/stripe-changelog-acacia-2024-12-18-network-advice-code-network-decline-code-2026-11-07|Network advice and decline codes, 2024-12-18.acacia]]
- [[raw/stripe-changelog-2022-11-15-adds-decline-codes-paymentintent-paymentmethod-2026-11-07|PaymentIntent and PaymentMethod decline codes, API 2022-11-15]]
- [[raw/stripe-api-request-ids-2026-11-07|November Request IDs reference, 2026-11-07]]
- [[raw/stripe-api-errors-2026-11-07|Errors, captured 2026-11-07]]
