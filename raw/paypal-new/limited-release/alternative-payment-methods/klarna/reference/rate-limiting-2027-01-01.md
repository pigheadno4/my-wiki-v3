<!-- Source URL: https://developer.paypal.com/limited-release/alternative-payment-methods/klarna/reference/rate-limiting.md -->
<!-- Fetched: 2027-01-01 -->
<!-- Discovery: paypal-new linked supplement -->

---
title: Rate limiting guideline
badges:
  - type: neutral
    text: LIMITED
---

# Rate limiting guideline (/limited-release/alternative-payment-methods/klarna/reference/rate-limiting)



PayPal may temporarily apply rate limiting when detecting unusual or abusive traffic to ensure platform stability.
While no fixed rate limits are published, if your integration exceeds limits, you may receive an
`HTTP 429 - RATE_LIMIT_REACHED` error.

> **Note:** * [Use webhooks](/limited-release/alternative-payment-methods/crypto/accept-crypto-payments/use-webhooks) instead of polling to receive updates.
> * Reuse OAuth 2.0 access tokens until they expire to avoid unnecessary auth requests.

If rate limiting affects your integration, contact
[Merchant Technical Support](https://www.paypal.com/smarthelp/contact-us).
