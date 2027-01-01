<!-- Source URL: https://docs.stripe.com/api/treasury/outbound_transfers -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Outbound Transfers

## Endpoints

### Create an OutboundTransfer

- [POST /v1/treasury/outbound_transfers](https://docs.stripe.com/api/treasury/outbound_transfers/create.md)

### Retrieve an OutboundTransfer

- [GET /v1/treasury/outbound_transfers/:id](https://docs.stripe.com/api/treasury/outbound_transfers/retrieve.md)

### List all OutboundTransfers

- [GET /v1/treasury/outbound_transfers](https://docs.stripe.com/api/treasury/outbound_transfers/list.md)

### Cancel an OutboundTransfer

- [POST /v1/treasury/outbound_transfers/:id/cancel](https://docs.stripe.com/api/treasury/outbound_transfers/cancel.md)

### Test helper: Fail an OutboundTransfer

- [POST /v1/test_helpers/treasury/outbound_transfers/:id/fail](https://docs.stripe.com/api/treasury/outbound_transfers/test_mode_fail.md)

### Test helper: Post an OutboundTransfer

- [POST /v1/test_helpers/treasury/outbound_transfers/:id/post](https://docs.stripe.com/api/treasury/outbound_transfers/test_mode_post.md)

### Test helper: Return an OutboundTransfer

- [POST /v1/test_helpers/treasury/outbound_transfers/:id/return](https://docs.stripe.com/api/treasury/outbound_transfers/test_mode_return.md)

### Test helper: Update an OutboundTransfer

- [POST /v1/test_helpers/treasury/outbound_transfers/:id](https://docs.stripe.com/api/treasury/outbound_transfers/test_mode_update.md)

Legacy OutboundTransfers are part of the v1 version of Treasury for platforms and do not support many of the features introduced in [Treasury for platforms v2](https://docs.stripe.com/treasury/connect.md). Use [Outbound Transfers](https://docs.stripe.com/api/v2/money-management/outbound-transfers.md?api-version=preview) instead of building a new v1 integration.

Use [OutboundTransfers](https://docs.stripe.com/treasury/moving-money/financial-accounts/out-of/outbound-transfers.md) to transfer funds from a [FinancialAccount](https://docs.stripe.com/api/treasury/outbound_transfers.md#financial_accounts) to a PaymentMethod belonging to the same entity. To send funds to a different party, use [OutboundPayments](https://docs.stripe.com/api/treasury/outbound_transfers.md#outbound_payments) instead. You can send funds over ACH rails or through a domestic wire transfer to a user’s own external bank account.

Simulate OutboundTransfer state changes with the `/v1/test_helpers/treasury/outbound_transfers` endpoints. These methods can only be called on objects in a sandbox.

Related guide: [Moving money with Treasury using OutboundTransfer objects](https://docs.stripe.com/treasury/moving-money/financial-accounts/out-of/outbound-transfers.md)
