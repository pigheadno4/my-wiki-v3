---
title: "Stripe — PaymentMethod object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/payment_methods/object"
raw_files:
  - "stripe-api-payment-methods-object-2026-12-29.md"
  - "stripe-changelog-dahlia-2026-06-24-blik-payments-buyer-id-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-03-25-stripe-balance-payment-method-source-type-2026-11-07.md"
  - "stripe-changelog-clover-2026-01-28-stripe-balance-remove-source-type-2026-11-07.md"
  - "stripe-changelog-basil-2025-04-30-add-tax-id-to-billing-details-2026-11-07.md"
  - "stripe-changelog-2023-08-16-platform-scope-rendering-payment-method-2026-11-07.md"
  - "stripe-changelog-acacia-2024-09-30-terminal-offline-details-card-present-paymentmethods-2026-11-07.md"
  - "stripe-api-payment-methods-object-2026-11-07.md"
tags: [stripe, api-v1, payment-methods, customers, redisplay]
---

## December 29, 2026 · The PaymentMethod object

Use `PaymentMethod.type` to find the matching object with method-specific details. The December reference includes `vipps` and explicitly identifies sandbox objects as `livemode=false`.

- The nullable, expandable `customer` identifies the Customer to whom the method is saved. It is unset for an unsaved method.
- Stripe does not process user-defined `custom` methods. You can’t use them in PaymentIntents or SetupIntents.

On November 7, 2026, the reference described `livemode=false` for test mode and omitted `vipps` from the type list and detail fields (lines 170–171, 425–429, 440–444). On December 29, 2026, it explicitly covers all non-live objects, including sandbox objects, and lists `vipps` with a nullable details object (lines 170–171, 425–432, 443–450).

Evidence — [[raw/stripe-api-payment-methods-object-2026-12-29|The PaymentMethod object, December 29]] · December 29, 2026, Attributes, lines 131–132, 170–171, 254–255, 308–309, 428–429 and 446–447.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] reference defines the `payment_method` response object. `type` identifies the same-named hash with method-specific details. Common fields include billing details, creation time, live mode and nullable metadata. The nullable, expandable `customer` identifies the Customer to which the method is saved. It is unset if no Customer owns the saved method (raw lines 51–57, 101–132, 170–177 and 254–255).

- [[raw/stripe-changelog-acacia-2024-09-30-adds-offline-details-card-present-paymentmethods-2026-11-07]] — Acacia card_present wallet-detail note behind an offline-themed URL. The REST rows cover Charge, PaymentMethod, and ConfirmationToken.

- [[raw/stripe-changelog-acacia-2024-09-30-card-interac-present-support-2026-11-07]] — 2024-09-30.acacia reference. Acacia card-present Interac branch.

- [[source-stripe-api-payment-methods-object#September 2024 Acacia offline collection details]] — 2024-09-30.acacia reference. Acacia offline collection details on card_present PaymentMethods.

- [[raw/stripe-changelog-acacia-2024-12-18-regulated-status-2026-11-07]] — 2024-12-18.acacia reference. regulated_status on the listed Issuing Card, Charge, ConfirmationToken and PaymentMethod card surfaces.

- [[source-stripe-api-charges-object#January 2025 Acacia PayPal buyer country]] — 2025-01-27.acacia reference. Read-only PayPal buyer country and separate ConfirmationToken schema row.

- [[source-stripe-naver-pay-set-up-future-payments#May 2025 Basil Naver Pay Checkout saving and buyer ID]] — 2025-05-28.basil reference. Checkout Naver Pay future-use option and required buyer ID on named response branches.

- [[source-stripe-api-mandates-object#August 2025 preview Mandates List and latest active mandate]] — 2025-08-27.preview reference. Dated Mandates List operation and latest active mandate lookup.

- [[source-stripe-api-financial-connections-accounts-object#November 2025 Clover tokenized account number lifecycle]] — 2025-11-17.clover reference. Tokenized account number deactivation as a US bank PaymentMethod blocked reason for payments and top-ups.

### August 2023 platform-scoped bank PaymentMethod fingerprints

The `2023-08-16` changelog says that when a Connect platform views a PaymentMethod of type `us_bank_account`, `acss_debit`, `sepa_debit`, `bacs_debit` or `au_becs_debit`, Stripe renders its fingerprint in the viewing platform's scope instead of the owning connected merchant's scope. The statement concerns the five listed types and the platform view (Changelog raw lines 5–13 and 17–24). The note points to the separate [[source-stripe-api-cards-object#January 2018 Connect fingerprint scope|January 2018 Card and Bank Account change]].

### September 2024 Acacia offline collection details

The `2024-09-30.acacia` changelog reports offline `card_present` collection through Terminal mobile SDKs using `offline.type=deferred` for reporting and reconciliation. The REST table adds the `offline` container on direct `PaymentMethod.card_present` and `ConfirmationToken.payment_method_preview.card_present` response branches (Changelog raw lines 5–18 and 62–69).

The REST `type` additions cover those direct branches and the `card.generated_from.payment_method_details.card_present.offline` branches on PaymentMethod and the ConfirmationToken payment-method preview. They also cover `payment_method_details.card_present.offline` on Charge and SetupAttempt. The SetupAttempt row labels the offline detail path but links to a `setup_error.code` fragment. Use the row label for the historical mapping (Changelog raw lines 13–18).

Java, Go and .NET list both direct offline containers and a narrower set of `type` paths than REST. Node.js lists both containers and lists `type` only for Charge. Ruby, Python and PHP list no binding change (Changelog raw lines 20–58). See [[source-stripe-terminal-offline-collect-card-payments#Offline PaymentIntent behavior|Terminal offline collection]] for separate flow guidance. The field addition provides no forwarding, authorization or settlement result.

### April 2025 Basil PaymentMethod billing tax ID

The April 30 release pins `Stripe-Version: 2025-04-30.basil` and introduces `billing_details.tax_id` to collect and store a buyer’s tax identifier for the described Latin American cross-border requirements. In that flow, Checkout and Payment Element collect it automatically. Other integrations must handle collection. The specific rule in this release requires the identifier when a US Stripe account accepts Pix. The release prohibits populating it in other circumstances and states the API returns `tax_id_prohibited` when set on a transaction that does not require it. It gives no HTTP status or exact error response (changelog raw lines 9–15, 67–74).

The REST table lists `tax_id` on PaymentMethod Create, Update and the object, and on the Charge object's `billing_details`. It also names ConfirmationToken payment method preview and test-helper Create, and PaymentIntent and SetupIntent Create, Update and Confirm `payment_method_data.billing_details`. Several operation labels link to object URLs with operation-specific fragments. The SDK tables are separate and their coverage differs (changelog raw lines 19–63). These schema additions do not broaden the specific dated rule. See [[source-stripe-pix-accept-payment#One-time payment paths|Pix one-time payment paths]] for separately dated integration guidance and [[source-stripe-api-changelog#Named release families and preview companions|Basil release navigation]].

### January 2026 preview Stripe Balance PaymentMethod source type

The January 28, 2026 Clover changelog documents a Stripe balance PaymentMethod creation change. The previously required `source_type` input now produces an error if supplied. Omit it from creation requests and handle `null` on newly created Stripe balance PaymentMethods. The note says existing methods are unaffected and gives no error code or HTTP status.

The REST table makes the `bank_account`, `card`, or `fpx` enum nullable at `PaymentMethod.stripe_balance.source_type`, at `ConfirmationToken.payment_method_preview.stripe_balance.source_type`, and under `payment_method_details.stripe_balance.source_type` on Charge, PaymentAttemptRecord, and PaymentRecord. Ruby, Python, PHP, and Node.js list binding changes. Java, Go, and .NET are marked unaffected at the SDK level.

The changelog links the previous field in `2025-12-15.preview` and gives `Stripe-Version: 2026-01-28.preview` for the new REST behavior. See [[source-stripe-payment-methods#Create a PaymentMethod directly|PaymentMethod creation]] and [[stripe-payment-methods#Sources|PaymentMethod source routes]].

### March 2026 preview Stripe Balance PaymentMethod source type

The March 25, 2026 preview changelog removes `source_type` from the listed API branches for the `stripe_balance` payment method. Remove the field from affected requests and parsing logic. Affected requests that supply it fail with `parameter_unknown`, and affected responses omit it. The January preview above separately documents nullable readback for its earlier change.

| REST surface | Branch that loses `source_type` |
| --- | --- |
| PaymentMethod Create and object | `stripe_balance` |
| PaymentIntent and SetupIntent Create, Update, and Confirm | `payment_method_data.stripe_balance` |
| ConfirmationToken test-helper Create | `payment_method_data.stripe_balance` |
| ConfirmationToken object | `payment_method_preview.stripe_balance` |
| Charge, PaymentAttemptRecord, and PaymentRecord objects | `payment_method_details.stripe_balance` |

The prose links the earlier field examples at `2026-02-25.preview`; the direct REST upgrade uses `Stripe-Version: 2026-03-25.preview`. The SDK tables have their own operation coverage. For example, Go lists Intent Create and Confirm bindings and .NET lists Create. The release gives no replacement field or HTTP status and scopes the removal to Stripe balance payments. See [[source-stripe-balance-pay#Key Details|Pay with Stripe Balance]] and [[source-stripe-api-changelog#Named release families and preview companions|API changelog preview navigation]].

### June 2026 Dahlia BLIK buyer ID

The June 24, 2026 changelog describes BLIK `buyer_id` as a read-only identifier unique within the merchant’s scope. Stripe populates it automatically when BLIK provides it. The changelog names Charge as the prior surface and gives `Stripe-Version: 2026-06-24.dahlia` for the direct REST upgrade (changelog raw lines 5–21 and 73–84).

> [!warning] Documentation scope differs
> The prose names `PaymentMethod.blik.buyer_id` and `SetupAttempt.payment_method_details.blik.buyer_id`. The REST change table lists the PaymentMethod branch and `ConfirmationToken.payment_method_preview.blik`, with no SetupAttempt row. The SDK tables also list PaymentMethod and ConfirmationToken branches. The capture supplies no response fixture reconciling these surfaces or showing a format, cross-merchant identity, or when BLIK supplies the value (changelog raw lines 9–29 and 31–71).

See [[source-stripe-blik#Customer payment and eligibility|BLIK payment and eligibility]], [[source-stripe-api-setup-attempts-object#Overview|SetupAttempt object]], [[source-stripe-api-charges-object#September 2024 Acacia BLIK buyer ID|earlier Charge identifier]] and [[source-stripe-api-changelog#Named release families and preview companions|release navigation]].

## Redisplay and custom methods

Checkout and Elements use the nullable `allow_redisplay` field to decide whether the method can be shown as saved. The documented value when the field was not set is `unspecified`. `always` allows redisplay and `limited` restricts it to an applicable context, such as a particular subscription. See [[stripe-saved-payment-methods]] for the separate product and consent rules (raw lines 71–81).

The `custom` type represents a user-defined method Stripe does not process. The object reference excludes its use in PaymentIntents and SetupIntents. See [[stripe-custom-payment-methods]] for the separate integration options (raw lines 128–129 and 308–309).

The non-live US bank example has `customer=null` and `allow_redisplay=unspecified`. The example and type enum do not establish account eligibility or payment success. The method-specific query links lead to separate field descriptions (raw lines 9–49 and 254–450).

- [[raw/stripe-changelog-clover-2025-10-29-custom-payment-methods-2026-11-07]] — 2025-10-29.clover reference. Dated custom payment method creation and response schema and separate reporting route.

## Related

- [[source-stripe-payment-methods#PaymentMethod object structure]] — General instrument structure and operations.
- [[stripe-payment-methods]] — Supported payment methods and integration routes.

## Raw Sources

- [[raw/stripe-api-payment-methods-object-2026-12-29|December 29, 2026 · The PaymentMethod object]]

- [[raw/stripe-changelog-dahlia-2026-06-24-blik-payments-buyer-id-2026-11-07|June 2026 Dahlia BLIK buyer ID changelog]]
- [[raw/stripe-changelog-dahlia-2026-03-25-stripe-balance-payment-method-source-type-2026-11-07|March 2026 preview Stripe Balance PaymentMethod source type removal changelog]]
- [[raw/stripe-changelog-clover-2026-01-28-stripe-balance-remove-source-type-2026-11-07|January 2026 preview Stripe Balance PaymentMethod source type changelog]]
- [[raw/stripe-changelog-basil-2025-04-30-add-tax-id-to-billing-details-2026-11-07|April 30, 2025 Basil PaymentMethod billing tax ID changelog]]
- [[raw/stripe-changelog-2023-08-16-platform-scope-rendering-payment-method-2026-11-07|Platform-scoped fingerprints for five bank PaymentMethods, API 2023-08-16]]
- [[raw/stripe-changelog-acacia-2024-09-30-terminal-offline-details-card-present-paymentmethods-2026-11-07|Terminal offline card-present response details, API 2024-09-30.acacia]]
- [[raw/stripe-api-payment-methods-object-2026-11-07|PaymentMethod object API, captured 2026-11-07]]
