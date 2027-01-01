<!-- Source URL: https://docs.stripe.com/api/issuing/tokens -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Tokens

## Endpoints

### Update a token status

- [POST /v1/issuing/tokens/:id](https://docs.stripe.com/api/issuing/tokens/update.md)

### Retrieve an issuing token

- [GET /v1/issuing/tokens/:id](https://docs.stripe.com/api/issuing/tokens/retrieve.md)

### List all issuing tokens for card

- [GET /v1/issuing/tokens](https://docs.stripe.com/api/issuing/tokens/list.md)

## Events

- `issuing_token.created`
Occurs whenever an issuing digital wallet token is created.

- `issuing_token.updated`
Occurs whenever an issuing digital wallet token is updated.

An issuing token object is created when an issued card is added to a digital wallet. As a [card issuer](https://docs.stripe.com/issuing.md), you can [view and manage these tokens](https://docs.stripe.com/issuing/controls/token-management.md) through Stripe.
