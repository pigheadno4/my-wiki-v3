<!-- Source URL: https://docs.stripe.com/api/shared-payment/issued-token -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Shared Payment Issued Tokens

## Endpoints

### Create a SharedPaymentIssuedToken

- [POST /v1/shared_payment/issued_tokens](https://docs.stripe.com/api/shared-payment/issued-token/create.md)

### Retrieve a SharedPaymentIssuedToken

- [GET /v1/shared_payment/issued_tokens/:id](https://docs.stripe.com/api/shared-payment/issued-token/retrieve.md)

### Revoke a SharedPaymentIssuedToken

- [POST /v1/shared_payment/issued_tokens/:id/revoke](https://docs.stripe.com/api/shared-payment/issued-token/revoke.md)

A SharedPaymentIssuedToken is a limited-use reference to a PaymentMethod that you create on your server. Sharing it with another Stripe account (the seller) lets that account process a payment on Stripe with your account’s PaymentMethod, or forward a usable credential to process the payment off-Stripe.
