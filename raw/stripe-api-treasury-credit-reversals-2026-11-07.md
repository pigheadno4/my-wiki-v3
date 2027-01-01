<!-- Source URL: https://docs.stripe.com/api/treasury/credit_reversals -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Credit Reversals

## Endpoints

### Create a CreditReversal

- [POST /v1/treasury/credit_reversals](https://docs.stripe.com/api/treasury/credit_reversals/create.md)

### Retrieve a CreditReversal

- [GET /v1/treasury/credit_reversals/:id](https://docs.stripe.com/api/treasury/credit_reversals/retrieve.md)

### List all CreditReversals

- [GET /v1/treasury/credit_reversals](https://docs.stripe.com/api/treasury/credit_reversals/list.md)

Legacy CreditReversals are part of the v1 version of Treasury for platforms and do not support many of the features introduced in [Treasury for platforms v2](https://docs.stripe.com/treasury/connect.md). Use [Received Credits](https://docs.stripe.com/api/v2/money-management/received-credits.md?api-version=preview) instead of building a new v1 integration.

You can reverse some [ReceivedCredits](https://docs.stripe.com/api/treasury/credit_reversals.md#received_credits) depending on their network and source flow. Reversing a ReceivedCredit leads to the creation of a new object known as a CreditReversal.
