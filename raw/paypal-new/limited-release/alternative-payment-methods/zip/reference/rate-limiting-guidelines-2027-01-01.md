<!-- Source URL: https://developer.paypal.com/limited-release/alternative-payment-methods/zip/reference/rate-limiting-guidelines.md -->
<!-- Fetched: 2027-01-01 -->
<!-- Discovery: paypal-new linked supplement -->

---
title: Rate limiting guideline
badges:
  - type: neutral
    text: LIMITED
---

# Rate limiting guideline (/limited-release/alternative-payment-methods/zip/reference/rate-limiting-guidelines)



PayPal may temporarily apply rate limiting when detecting unusual or abusive traffic to ensure platform stability. While no fixed rate limits are published, if your integration exceeds limits, you may receive an `HTTP 429 - RATE_LIMIT_REACHED` error.

> **Note:** **Note:**
>
> * Use webhooks instead of polling to receive updates.
> * Reuse OAuth 2.0 access tokens until they expire to avoid unnecessary auth requests.
> * Avoid repeated order status checks during the session timeout period (10 minutes for the US, 168 hours for Australia).
> * Allow sufficient time for buyer approval on Zip's hosted page before retrying.

If rate limiting affects your integration, contact [Merchant Technical Support.](https://www.paypal.com/cshelp/contact-us?_ga=2.19520511.633336376.1761021105-325691038.1759223823)
