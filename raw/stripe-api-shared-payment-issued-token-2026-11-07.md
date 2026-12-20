<!-- Source URL: https://docs.stripe.com/api/shared-payment/issued-token -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Shared Payment Issued Tokens

## Endpoints

### Create a SharedPaymentIssuedToken

- [POST /v1/shared_payment/issued_tokens](https://docs.stripe.com/api/shared-payment/issued-token/create.md)

### Retrieve a SharedPaymentIssuedToken

- [GET /v1/shared_payment/issued_tokens/:id](https://docs.stripe.com/api/shared-payment/issued-token/retrieve.md)

### Revoke a SharedPaymentIssuedToken

- [POST /v1/shared_payment/issued_tokens/:id/revoke](https://docs.stripe.com/api/shared-payment/issued-token/revoke.md)

A SharedPaymentIssuedToken is a limited-use reference to a PaymentMethod that can be created with a secret key. When shared with another Stripe account (Seller), it enables that account to either process a payment on Stripe against a PaymentMethod that your Stripe account owns, or to forward a usable credential created against the originalPaymentMethod to then process the payment off-Stripe.
