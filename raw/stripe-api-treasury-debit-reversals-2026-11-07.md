<!-- Source URL: https://docs.stripe.com/api/treasury/debit_reversals -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Debit Reversals

## Endpoints

### Create a DebitReversal

- [POST /v1/treasury/debit_reversals](https://docs.stripe.com/api/treasury/debit_reversals/create.md)

### Retrieve a DebitReversal

- [GET /v1/treasury/debit_reversals/:id](https://docs.stripe.com/api/treasury/debit_reversals/retrieve.md)

### List all DebitReversals

- [GET /v1/treasury/debit_reversals](https://docs.stripe.com/api/treasury/debit_reversals/list.md)

Legacy DebitReversals are part of the v1 version of Treasury for platforms and do not support many of the features introduced in [Treasury for platforms v2](https://docs.stripe.com/treasury/connect.md).

You can reverse some [ReceivedDebits](https://docs.stripe.com/api/treasury/debit_reversals.md#received_debits) depending on their network and source flow. Reversing a ReceivedDebit leads to the creation of a new object known as a DebitReversal.
