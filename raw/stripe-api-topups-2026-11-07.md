<!-- Source URL: https://docs.stripe.com/api/topups -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Top-ups

## Endpoints

### Create a top-up

- [POST /v1/topups](https://docs.stripe.com/api/topups/create.md)

### Update a top-up

- [POST /v1/topups/:id](https://docs.stripe.com/api/topups/update.md)

### Retrieve a top-up

- [GET /v1/topups/:id](https://docs.stripe.com/api/topups/retrieve.md)

### List all top-ups

- [GET /v1/topups](https://docs.stripe.com/api/topups/list.md)

### Cancel a top-up

- [POST /v1/topups/:id/cancel](https://docs.stripe.com/api/topups/cancel.md)

## Events

- `topup.canceled`
Occurs whenever a top-up is canceled.

- `topup.created`
Occurs whenever a top-up is created.

- `topup.failed`
Occurs whenever a top-up fails.

- `topup.reversed`
Occurs whenever a top-up is reversed.

- `topup.succeeded`
Occurs whenever a top-up succeeds.

To top up your Stripe balance, you create a top-up object. You can retrieve individual top-ups, as well as list all top-ups. Top-ups are identified by a unique, random ID.

Related guide: [Topping up your platform account](https://docs.stripe.com/connect/top-ups.md)
