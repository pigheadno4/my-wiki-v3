---
title: "Stripe API: Create a Test ConfirmationToken"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/confirmation_tokens/test_create"
raw_files:
  - "stripe-api-confirmation-tokens-test-create-2026-11-07.md"
tags: [stripe, confirmation-tokens, payment-intents, testing, api]
---

## Overview

The November 7, 2026 [[stripe]] API reference documents `POST /v1/test_helpers/confirmation_tokens` for creating a test-mode ConfirmationToken server-side for integration tests. The secret-key cURL example uses API version `2026-10-28.endive` and the `pm_card_visa` fixture. Its returned token is non-live, has a card preview, and has null PaymentIntent and SetupIntent references (raw lines 5–76 and 106–108). See [[stripe-payment-intents]] and the [[source-stripe-two-step-confirmation#Flow and boundaries|two-step confirmation guide]] for the separate Payment Element and Intent flow.

## Test inputs and conditional attachment

The reference lists an optional existing PaymentMethod ID in `payment_method`. If provided, `payment_method_data` is used to create a PaymentMethod. See raw lines 78–90 and 103–104 for optional payment-method configuration, return URL and shipping.

`setup_future_usage=on_session` indicates reuse only when the customer is present. `off_session` allows for reuse with or without them present. The reference says the property attaches the payment method to the PaymentIntent's Customer, if present, after confirmation and any required user actions are complete (raw lines 92–101).

- [[source-stripe-two-step-confirmation#April 2025 Basil ConfirmationToken card installments]] — 2025-04-30.basil reference. ConfirmationToken card installment readback and test-helper plan input.

## Raw Sources

- [[raw/stripe-api-confirmation-tokens-test-create-2026-11-07|Create a Test ConfirmationToken API, 2026-11-07]]
