---
title: "Stripe API: List Charges"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/charges/list"
raw_files:
  - "stripe-api-charges-list-2026-11-07.md"
tags: [stripe, charges, payment-intents, api, pagination]
---

## Overview

The November 7, 2026 [[stripe]] reference documents `GET /v1/charges` for listing previously created Charges, newest first. The optional `payment_intent` filter lists Charges created by the specified PaymentIntent ID. Other filters cover creation date interval, Customer, and transfer group. The transfer-group filter is limited to 100 (raw lines 5–16 and 113–134). See [[stripe-payment-intents|Stripe Payment Intents]] for the PaymentIntent lifecycle.

## Empty lists and errors

The response contains a `data` array of Charge objects. When no more Charges are available, the array is empty. A non-existent Customer ID raises an error (raw lines 136–138). See raw lines 121–131 for pagination parameters. The secret-key cURL example uses API version `2026-10-28.endive` and its test-mode record has `payment_intent: null` (raw lines 9–16 and 18–111).

See [[source-stripe-legacy-apis#Charges API create and capture deprecation|Stripe Legacy APIs]] for the separate Create and Capture deprecation.

- [[raw/stripe-changelog-2015-09-23-charges-support-offset-list-pagination-source-2026-11-07]] — September 2015 archived List Charges rule requiring a source-type filter when using the deprecated `offset` parameter.

## Raw Sources

- [[raw/stripe-api-charges-list-2026-11-07|List Charges API, 2026-11-07]]

## Related raw API references

- [[raw/stripe-api-charges-object-2026-11-07|Charge object reference]]
