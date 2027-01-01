<!-- Source URL: https://docs.stripe.com/api/issuing/transactions -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Transactions

## Endpoints

### Update a transaction

- [POST /v1/issuing/transactions/:id](https://docs.stripe.com/api/issuing/transactions/update.md)

### Retrieve a transaction

- [GET /v1/issuing/transactions/:id](https://docs.stripe.com/api/issuing/transactions/retrieve.md)

### List all transactions

- [GET /v1/issuing/transactions](https://docs.stripe.com/api/issuing/transactions/list.md)

### Create a force capture in a sandbox

- [POST /v1/test_helpers/issuing/transactions/create_force_capture](https://docs.stripe.com/api/issuing/transactions/test_mode_create_force_capture.md)

### Create an unlinked refund in a sandbox

- [POST /v1/test_helpers/issuing/transactions/create_unlinked_refund](https://docs.stripe.com/api/issuing/transactions/test_mode_create_unlinked_refund.md)

### Refund a transaction in a sandbox

- [POST /v1/test_helpers/issuing/transactions/:id/refund](https://docs.stripe.com/api/issuing/transactions/test_mode_refund.md)

## Events

- `issuing_transaction.created`
Occurs whenever an issuing transaction is created.

- `issuing_transaction.purchase_details_receipt_updated`
Occurs whenever an issuing transaction is updated with receipt data.

- `issuing_transaction.updated`
Occurs whenever an issuing transaction is updated.

Any use of an [issued card](https://docs.stripe.com/issuing.md) that results in funds entering or leaving your Stripe account, such as a completed purchase or refund, is represented by an Issuing `Transaction` object.

Related guide: [Issued card transactions](https://docs.stripe.com/issuing/purchases/transactions.md)
