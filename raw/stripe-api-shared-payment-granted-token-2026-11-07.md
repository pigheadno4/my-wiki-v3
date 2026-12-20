<!-- Source URL: https://docs.stripe.com/api/shared-payment/granted-token -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Shared Payment Granted Tokens

## Endpoints

### Retrieve a SharedPaymentGrantedToken

- [GET /v1/shared_payment/granted_tokens/:id](https://docs.stripe.com/api/shared-payment/granted-token/retrieve.md)

### Create a test SharedPaymentGrantedToken

- [POST /v1/test_helpers/shared_payment/granted_tokens](https://docs.stripe.com/api/shared-payment/granted-token/create.md)

### Revoke a test SharedPaymentGrantedToken

- [POST /v1/test_helpers/shared_payment/granted_tokens/:id/revoke](https://docs.stripe.com/api/shared-payment/granted-token/revoke.md)

SharedPaymentGrantedToken is the view-only resource of a SharedPaymentIssuedToken, which is a limited-use reference to a PaymentMethod. When another Stripe merchant shares a SharedPaymentIssuedToken with you, you can view attributes of the shared token using the SharedPaymentGrantedToken API, and use it with a PaymentIntent.
