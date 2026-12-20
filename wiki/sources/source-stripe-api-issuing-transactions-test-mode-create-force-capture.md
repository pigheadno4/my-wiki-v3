---
title: "Stripe Issuing — Create a test-mode force capture"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/transactions/test_mode_create_force_capture"
raw_files:
  - "stripe-api-issuing-transactions-test-mode-create-force-capture-2026-11-07.md"
tags: [stripe, issuing, transactions, capture, test-mode, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/test_helpers/issuing/transactions/create_force_capture` to simulate a forced capture of a specified amount. This is an Issuing test-mode operation. See [[source-stripe-api-issuing-transactions-object#Capture, refund and reversal signs]] for Transaction semantics and [[source-stripe-payment-intents]] for separate payment acceptance flows (raw lines 5–17).

## Inputs and return value

Supply a Card ID and integer `amount` in the smallest currency unit. An optional supported lowercase three-letter `currency` defaults to the Card currency. Merchant and purchase details are optional. The helper returns an Issuing Transaction (raw lines 60–79).

The `2026-10-28.endive` request example sets `amount=1000` and a Card ID. Its non-live response shows a `capture` Transaction with amount and merchant amount of `-1000` USD, an Authorization reference and a Balance Transaction reference. The request does not supply an Authorization ID, and the capture does not specify how the sample Authorization was linked or whether one is generally required (raw lines 9–58).

## Related

- [[source-stripe-api-issuing-transactions#Test-mode transaction helpers]] — test helper map.
- [[source-stripe-api-issuing-authorizations-test-mode-capture]] — capture a specified test Authorization.
- [[stripe-issuing#Testing and shipping]] — issuer test flows.

## Raw Sources

- [[raw/stripe-api-issuing-transactions-test-mode-create-force-capture-2026-11-07|Create an Issuing test-mode force capture, captured 2026-11-07]]
