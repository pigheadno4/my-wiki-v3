<!-- Source URL: https://docs.stripe.com/api/v2/core/person-tokens -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Person Tokens

## Endpoints

### Create a person token

- [POST /v2/core/accounts/:account_id/person_tokens](https://docs.stripe.com/api/v2/core/person-tokens/create.md)

### Retrieve a person token

- [GET /v2/core/accounts/:account_id/person_tokens/:id](https://docs.stripe.com/api/v2/core/person-tokens/retrieve.md)

Person Tokens are single-use tokens which tokenize person information, and are used for creating or updating a Person. In live mode, you must create person tokens using a live publishable key. In a sandbox, you can create person tokens with secret or publishable keys.
