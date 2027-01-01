<!-- Source URL: https://docs.stripe.com/api/v2/core/account-tokens -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Account Tokens

## Endpoints

### Create an account token

- [POST /v2/core/account_tokens](https://docs.stripe.com/api/v2/core/account-tokens/create.md)

### Retrieve an account token

- [GET /v2/core/account_tokens/:id](https://docs.stripe.com/api/v2/core/account-tokens/retrieve.md)

Account tokens are single-use tokens which tokenize an account’s `contact_email`, `display_name`, `contact_phone`, and `identity`. In live mode, you must create account tokens using a live publishable key. In a sandbox, you can create account tokens with secret or publishable keys.
