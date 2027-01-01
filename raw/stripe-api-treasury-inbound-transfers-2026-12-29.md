<!-- Source URL: https://docs.stripe.com/api/treasury/inbound_transfers -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Inbound Transfers

## Endpoints

### Create an InboundTransfer

- [POST /v1/treasury/inbound_transfers](https://docs.stripe.com/api/treasury/inbound_transfers/create.md)

### Retrieve an InboundTransfer

- [GET /v1/treasury/inbound_transfers/:id](https://docs.stripe.com/api/treasury/inbound_transfers/retrieve.md)

### List all InboundTransfers

- [GET /v1/treasury/inbound_transfers](https://docs.stripe.com/api/treasury/inbound_transfers/list.md)

### Cancel an InboundTransfer

- [POST /v1/treasury/inbound_transfers/:id/cancel](https://docs.stripe.com/api/treasury/inbound_transfers/cancel.md)

### Test helper: Fail an InboundTransfer

- [POST /v1/test_helpers/treasury/inbound_transfers/:id/fail](https://docs.stripe.com/api/treasury/inbound_transfers/test_mode_fail.md)

### Test helper: Return an InboundTransfer

- [POST /v1/test_helpers/treasury/inbound_transfers/:id/return](https://docs.stripe.com/api/treasury/inbound_transfers/test_mode_return.md)

### Test helper: Succeed an InboundTransfer

- [POST /v1/test_helpers/treasury/inbound_transfers/:id/succeed](https://docs.stripe.com/api/treasury/inbound_transfers/test_mode_succeed.md)

Legacy InboundTransfers are part of the v1 version of Treasury for platforms and do not support many of the features introduced in [Treasury for platforms v2](https://docs.stripe.com/treasury/connect.md). Use [Inbound Transfers](https://docs.stripe.com/api/v2/money-management/inbound-transfers.md) instead of building a new v1 integration.

Use [InboundTransfers](https://docs.stripe.com/treasury/moving-money/financial-accounts/into/inbound-transfers.md) to add funds to your [FinancialAccount](https://docs.stripe.com/api/treasury/inbound_transfers.md#financial_accounts) via a PaymentMethod that is owned by you. The funds will be transferred via an ACH debit.

Related guide: [Moving money with Treasury using InboundTransfer objects](https://docs.stripe.com/treasury/moving-money/financial-accounts/into/inbound-transfers.md)
