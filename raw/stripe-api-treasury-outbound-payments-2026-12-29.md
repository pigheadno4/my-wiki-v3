<!-- Source URL: https://docs.stripe.com/api/treasury/outbound_payments -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Outbound Payments

## Endpoints

### Create an OutboundPayment

- [POST /v1/treasury/outbound_payments](https://docs.stripe.com/api/treasury/outbound_payments/create.md)

### Retrieve an OutboundPayment

- [GET /v1/treasury/outbound_payments/:id](https://docs.stripe.com/api/treasury/outbound_payments/retrieve.md)

### List all OutboundPayments

- [GET /v1/treasury/outbound_payments](https://docs.stripe.com/api/treasury/outbound_payments/list.md)

### Cancel an OutboundPayment

- [POST /v1/treasury/outbound_payments/:id/cancel](https://docs.stripe.com/api/treasury/outbound_payments/cancel.md)

### Test helper: Fail an OutboundPayment

- [POST /v1/test_helpers/treasury/outbound_payments/:id/fail](https://docs.stripe.com/api/treasury/outbound_payments/test_mode_fail.md)

### Test helper: Post an OutboundPayment

- [POST /v1/test_helpers/treasury/outbound_payments/:id/post](https://docs.stripe.com/api/treasury/outbound_payments/test_mode_post.md)

### Test helper: Return an OutboundPayment

- [POST /v1/test_helpers/treasury/outbound_payments/:id/return](https://docs.stripe.com/api/treasury/outbound_payments/test_mode_return.md)

### Test helper: Update an OutboundPayment

- [POST /v1/test_helpers/treasury/outbound_payments/:id](https://docs.stripe.com/api/treasury/outbound_payments/test_mode_update.md)

Legacy OutboundPayments are part of the v1 version of Treasury for platforms and do not support many of the features introduced in [Treasury for platforms v2](https://docs.stripe.com/treasury/connect.md). Use [Outbound Payments](https://docs.stripe.com/api/v2/money-management/outbound-payments.md) instead of building a new v1 integration.

Use [OutboundPayments](https://docs.stripe.com/treasury/moving-money/financial-accounts/out-of/outbound-payments.md) to send funds to another party’s external bank account or [FinancialAccount](https://docs.stripe.com/api/treasury/outbound_payments.md#financial_accounts). To send money to an account belonging to the same user, use an [OutboundTransfer](https://docs.stripe.com/api/treasury/outbound_payments.md#outbound_transfers).

Simulate OutboundPayment state changes with the `/v1/test_helpers/treasury/outbound_payments` endpoints. These methods can only be called on objects in a sandbox.

Related guide: [Moving money with Treasury using OutboundPayment objects](https://docs.stripe.com/treasury/moving-money/financial-accounts/out-of/outbound-payments.md)
