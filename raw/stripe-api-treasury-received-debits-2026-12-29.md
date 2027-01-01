<!-- Source URL: https://docs.stripe.com/api/treasury/received_debits -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Received Debits

## Endpoints

### Retrieve a ReceivedDebit

- [GET /v1/treasury/received_debits/:id](https://docs.stripe.com/api/treasury/received_debits/retrieve.md)

### List all ReceivedDebits

- [GET /v1/treasury/received_debits](https://docs.stripe.com/api/treasury/received_debits/list.md)

### Test helper: Create a ReceivedDebit

- [POST /v1/test_helpers/treasury/received_debits](https://docs.stripe.com/api/treasury/received_debits/test_mode_create.md)

Legacy ReceivedDebits are part of the v1 version of Treasury for platforms and do not support many of the features introduced in [Treasury for platforms v2](https://docs.stripe.com/treasury/connect.md). Use [Received Debits](https://docs.stripe.com/api/v2/money-management/received-debits.md?api-version=preview) instead of building a new v1 integration.

ReceivedDebits represent funds pulled from a [FinancialAccount](https://docs.stripe.com/api/treasury/received_debits.md#financial_accounts). These are not initiated from the FinancialAccount.
