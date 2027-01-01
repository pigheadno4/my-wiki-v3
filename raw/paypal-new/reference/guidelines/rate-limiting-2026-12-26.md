<!-- Source URL: https://developer.paypal.com/reference/guidelines/rate-limiting.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Rate limiting guidelines
description: Find out why PayPal might rate limit your requests and how to avoid it.
badges:
  - type: neutral
    text: API
---

# Rate limiting guidelines (/reference/guidelines/rate-limiting)



Plan your integration to avoid rate limiting, which PayPal uses to protect site availability and security for sellers.

PayPal does not publish a rate limiting policy, but might temporarily rate limit traffic that appears to be abusive. PayPal rate limits until it is confident that the activity is not problematic for PayPal, sellers, or customers.

PayPal continuously evaluates traffic as it surges and subsides, and adjusts its policies to protect the site and keep it stable. If you or your customers receive the HTTP `429 Unprocessable Entity - RATE_LIMIT_REACHED` status code, PayPal received too many requests, which might indicate anomalous traffic, and PayPal rate limits to keep the site stable.

If rate limiting negatively affects your integration, contact [merchant technical support](https://www.paypal.com/mts).

> **Note:** **Tips to avoid rate limiting:**
>
> * Use webhooks or Instant Payment Notification (IPN) instead of polling. To learn more, see [Webhooks](/api/webhooks) and [IPN](/api/nvp-soap/ipn).
> * Cache OAuth 2.0 access tokens instead of generating a token for each transaction. See [OAuth 2.0 authorization protocol](/api/rest/authentication/).
