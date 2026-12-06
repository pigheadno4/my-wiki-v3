* Replace the bundled CA certificates with Stripe's updated trusted root certificates (see https://docs.stripe.com/tls-certificates for more info). The previous bundle contained several certificates not used by Stripe, including emSign ECC Root CA - G3, whose intermediate CAs were compromised.

See [the changelog for more details](https://github.com/stripe/stripe-php/blob/v22.0.1/CHANGELOG.md).
