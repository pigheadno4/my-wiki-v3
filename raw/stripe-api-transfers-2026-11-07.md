<!-- Source URL: https://docs.stripe.com/api/transfers -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Transfers

## Endpoints

### Create a transfer

- [POST /v1/transfers](https://docs.stripe.com/api/transfers/create.md)

### Update a transfer

- [POST /v1/transfers/:id](https://docs.stripe.com/api/transfers/update.md)

### Retrieve a transfer

- [GET /v1/transfers/:id](https://docs.stripe.com/api/transfers/retrieve.md)

### List all transfers

- [GET /v1/transfers](https://docs.stripe.com/api/transfers/list.md)

## Events

- `transfer.created`
Occurs whenever a transfer is created.

- `transfer.reversed`
Occurs whenever a transfer is reversed, including partial reversals.

- `transfer.updated`
Occurs whenever a transfer’s description or metadata is updated.

A `Transfer` object is created when you move funds between Stripe accounts as part of Connect.

Before April 6, 2017, transfers also represented movement of funds from a Stripe account to a card or bank account. This behavior has since been split out into a [Payout](https://docs.stripe.com/api/transfers.md#payout_object) object, with corresponding payout endpoints. For more information, read about the [transfer/payout split](https://docs.stripe.com/transfer-payout-split.md).

Related guide: [Creating separate charges and transfers](https://docs.stripe.com/connect/separate-charges-and-transfers.md)
