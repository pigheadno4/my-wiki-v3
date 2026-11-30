<!-- Source URL: https://docs.stripe.com/api/capabilities -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Capabilities

## Endpoints

### Update an Account Capability

- [POST /v1/accounts/:id/capabilities/:id](https://docs.stripe.com/api/capabilities/update.md)

### Retrieve an Account Capability

- [GET /v1/accounts/:id/capabilities/:id](https://docs.stripe.com/api/capabilities/retrieve.md)

### List all account capabilities

- [GET /v1/accounts/:id/capabilities](https://docs.stripe.com/api/capabilities/list.md)

## Events

- `capability.updated`
Occurs whenever a capability has new requirements or a new status.

This is an object representing a capability for a Stripe account.

Related guide: [Account capabilities](https://docs.stripe.com/connect/account-capabilities.md)
