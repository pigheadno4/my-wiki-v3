<!-- Source URL: https://docs.stripe.com/api/issuing/authorizations -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Authorizations

## Endpoints

### Update an authorization

- [POST /v1/issuing/authorizations/:id](https://docs.stripe.com/api/issuing/authorizations/update.md)

### Retrieve an authorization

- [GET /v1/issuing/authorizations/:id](https://docs.stripe.com/api/issuing/authorizations/retrieve.md)

### List all authorizations

- [GET /v1/issuing/authorizations](https://docs.stripe.com/api/issuing/authorizations/list.md)

### Approve an authorization

- [POST /v1/issuing/authorizations/:id/approve](https://docs.stripe.com/api/issuing/authorizations/approve.md)

### Decline an authorization

- [POST /v1/issuing/authorizations/:id/decline](https://docs.stripe.com/api/issuing/authorizations/decline.md)

### Create an Authorization in a sandbox

- [POST /v1/test_helpers/issuing/authorizations](https://docs.stripe.com/api/issuing/authorizations/test_mode_create.md)

### Capture an Authorization in a sandbox

- [POST /v1/test_helpers/issuing/authorizations/:id/capture](https://docs.stripe.com/api/issuing/authorizations/test_mode_capture.md)

### Expire an Authorization in a sandbox

- [POST /v1/test_helpers/issuing/authorizations/:id/expire](https://docs.stripe.com/api/issuing/authorizations/test_mode_expire.md)

### Finalize an Authorization's amount in a sandbox

- [POST /v1/test_helpers/issuing/authorizations/:id/finalize_amount](https://docs.stripe.com/api/issuing/authorizations/test_mode_finalize_amount.md)

### Increment an Authorization in a sandbox

- [POST /v1/test_helpers/issuing/authorizations/:id/increment](https://docs.stripe.com/api/issuing/authorizations/test_mode_increment.md)

### Respond to fraud challenge

- [POST /v1/test_helpers/issuing/authorizations/:id/fraud_challenges/respond](https://docs.stripe.com/api/issuing/authorizations/respond_to_fraud_challenges.md)

### Reverse an Authorization in a sandbox

- [POST /v1/test_helpers/issuing/authorizations/:id/reverse](https://docs.stripe.com/api/issuing/authorizations/test_mode_reverse.md)

## Events

- `issuing_authorization.created`
Occurs whenever an authorization is created. For verification authorizations, this event is only accessible via private preview.

- `issuing_authorization.request`
Represents a synchronous request for authorization, see [Using your integration to handle authorization requests](https://docs.stripe.com/issuing/purchases/authorizations.md#authorization-handling).

- `issuing_authorization.updated`
Occurs whenever an authorization is updated. For verification authorizations, this event is only accessible via private preview.

When an [issued card](https://docs.stripe.com/issuing.md) is used to make a purchase, an Issuing `Authorization` object is created. [Authorizations](https://docs.stripe.com/issuing/purchases/authorizations.md) must be approved for the purchase to be completed successfully.

Related guide: [Issued card authorizations](https://docs.stripe.com/issuing/purchases/authorizations.md)
