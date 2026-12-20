---
title: "Stripe — PaymentMethod object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/payment_methods/object"
raw_files:
  - "stripe-changelog-acacia-2024-09-30-terminal-offline-details-card-present-paymentmethods-2026-11-07.md"
  - "stripe-api-payment-methods-object-2026-11-07.md"
tags: [stripe, api-v1, payment-methods, customers, redisplay]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference defines the `payment_method` response object. `type` identifies the same-named hash with method-specific details. Common fields include billing details, creation time, live mode and nullable metadata. The nullable, expandable `customer` identifies the Customer to which the method is saved. It is unset if no Customer owns the saved method (raw lines 51–57, 101–132, 170–177 and 254–255).

### September 2024 Acacia offline collection details

The `2024-09-30.acacia` changelog reports offline `card_present` collection through Terminal mobile SDKs using `offline.type=deferred` for reporting and reconciliation. The REST table adds the `offline` container on direct `PaymentMethod.card_present` and `ConfirmationToken.payment_method_preview.card_present` response branches (Changelog raw lines 5–18 and 62–69).

The REST `type` additions cover those direct branches and the `card.generated_from.payment_method_details.card_present.offline` branches on PaymentMethod and the ConfirmationToken payment-method preview. They also cover `payment_method_details.card_present.offline` on Charge and SetupAttempt. The SetupAttempt row labels the offline detail path but links to a `setup_error.code` fragment. Use the row label for the historical mapping (Changelog raw lines 13–18).

Java, Go and .NET list both direct offline containers and a narrower set of `type` paths than REST. Node.js lists both containers and lists `type` only for Charge. Ruby, Python and PHP list no binding change (Changelog raw lines 20–58). See [[source-stripe-terminal-offline-collect-card-payments#Offline PaymentIntent behavior|Terminal offline collection]] for separate flow guidance. The field addition provides no forwarding, authorization or settlement result.

## Redisplay and custom methods

Checkout and Elements use the nullable `allow_redisplay` field to decide whether the method can be shown as saved. The documented value when the field was not set is `unspecified`. `always` allows redisplay and `limited` restricts it to an applicable context, such as a particular subscription. See [[stripe-saved-payment-methods]] for the separate product and consent rules (raw lines 71–81).

The `custom` type represents a user-defined method Stripe does not process. The object reference excludes its use in PaymentIntents and SetupIntents. See [[stripe-custom-payment-methods]] for the separate integration options (raw lines 128–129 and 308–309).

The non-live US bank example has `customer=null` and `allow_redisplay=unspecified`. The example and type enum do not establish account eligibility or payment success. The method-specific query links lead to separate field descriptions (raw lines 9–49 and 254–450).

## Related

- [[source-stripe-payment-methods#PaymentMethod object structure]] — General instrument structure and operations.
- [[stripe-payment-methods]] — Supported payment methods and integration routes.

## Raw Sources

- [[raw/stripe-changelog-acacia-2024-09-30-terminal-offline-details-card-present-paymentmethods-2026-11-07|Terminal offline card-present response details, API 2024-09-30.acacia]]
- [[raw/stripe-api-payment-methods-object-2026-11-07|PaymentMethod object API, captured 2026-11-07]]
