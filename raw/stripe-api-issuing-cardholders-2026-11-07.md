<!-- Source URL: https://docs.stripe.com/api/issuing/cardholders -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Cardholders

## Endpoints

### Create a cardholder

- [POST /v1/issuing/cardholders](https://docs.stripe.com/api/issuing/cardholders/create.md)

### Update a cardholder

- [POST /v1/issuing/cardholders/:id](https://docs.stripe.com/api/issuing/cardholders/update.md)

### Retrieve a cardholder

- [GET /v1/issuing/cardholders/:id](https://docs.stripe.com/api/issuing/cardholders/retrieve.md)

### List all cardholders

- [GET /v1/issuing/cardholders](https://docs.stripe.com/api/issuing/cardholders/list.md)

## Events

- `issuing_cardholder.created`
Occurs whenever a cardholder is created.

- `issuing_cardholder.updated`
Occurs whenever a cardholder is updated.

An Issuing `Cardholder` object represents an individual or business entity who is [issued](https://docs.stripe.com/issuing.md) cards.

Related guide: [How to create a cardholder](https://docs.stripe.com/issuing/cards/virtual/issue-cards.md#create-cardholder)
