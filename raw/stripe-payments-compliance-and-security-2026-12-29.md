<!-- Source URL: https://docs.stripe.com/payments/compliance-and-security -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Payment compliance and security

Check when customers need to authenticate a payment, choose a 3D Secure flow, and interpret the results.

When a customer pays online by card, their bank can ask them to verify their identity. Authentication requirements depend on your business location, the country of the customer’s bank, and whether the customer is present for the payment.

## Check which authentication rules apply

For European card payments, check whether [Strong Customer Authentication (SCA)](https://docs.stripe.com/strong-customer-authentication.md) applies to your business. The readiness guide covers both one-time payments and cards you save for later use. Even when a payment qualifies for an [SCA exemption](https://docs.stripe.com/payments/3d-secure/strong-customer-authentication-exemptions.md), the customer’s bank can still request authentication.

If you accept online card payments in Japan, check the [exemptions to Japan’s 3D Secure mandate](https://docs.stripe.com/payments/3d-secure/japan-exemptions.md) before applying one to a payment.

## Choose a 3D Secure flow

[3D Secure (3DS)](https://docs.stripe.com/payments/3d-secure.md) lets an issuing bank authenticate a card payment. Choose a guide based on who authenticates the cardholder and who processes the payment:

- **Use Stripe for both:** [Integrate 3DS into your checkout](https://docs.stripe.com/payments/3d-secure/authentication-flow.md) to handle and test a bank’s authentication challenge.
- **Authenticate with Stripe and process elsewhere**: Use [standalone 3DS](https://docs.stripe.com/payments/3d-secure/standalone-3d-secure.md). For a subsequent payment when the cardholder isn’t present, see how to [reference a previous authentication](https://docs.stripe.com/payments/3d-secure/standalone-3d-secure/3ri.md).
- **Authenticate elsewhere and process with Stripe**: Check availability and learn how to [import your provider’s 3DS results](https://docs.stripe.com/payments/payment-intents/three-d-secure-import.md).

If you use Authorization Boost, Stripe can also use [Data Only](https://docs.stripe.com/payments/3d-secure/data-only.md) to share transaction data with the issuing bank through 3DS without asking the cardholder to authenticate.

## Interpret authentication results

For a single Visa or Mastercard payment, use the [Electronic Commerce Indicator (ECI)](https://docs.stripe.com/payments/electronic-commerce-indicator.md) to see the authentication level the network reported. To see how often customers complete authentication or which exemptions Stripe used across payments, [query authentication attempts in Stripe Sigma](https://docs.stripe.com/payment-authentication/writing-queries.md).

## Meet payment requirements for India

If you charge an India-issued card or use UPI when the customer isn’t present, check how to [set up an e-mandate for off-session payments](https://docs.stripe.com/india-recurring-payments.md). These requirements can apply even if your business is outside India.
