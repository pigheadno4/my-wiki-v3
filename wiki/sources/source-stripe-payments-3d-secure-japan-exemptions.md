---
title: "Stripe — Japan 3DS mandate exemptions"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/3d-secure/japan-exemptions"
raw_files:
  - "stripe-payments-3d-secure-japan-exemptions-2026-11-07.md"
tags: [stripe, 3d-secure]
---

## Overview

The November 7, 2026 guide describes exemptions from Japan’s industry requirement for online businesses to use 3D Secure by the end of March 2025. Businesses must meet the applicable criteria and complete relevant operational steps before enabling exemptions. The guide distinguishes saved-card requirements for customer-initiated and merchant-initiated transactions, Link eligibility and integrations requiring Stripe Support. Payments made without 3DS under an exemption lose fraud liability shift.

## Key takeaways and detail locators

- **Mandate and compliance** (Japan 3DS mandate exemptions, L9–17, including Compliance). Stripe does not force 3DS where the guidelines allow an exemption. It generally attempts authentication at least once when a card is saved or first used. Previously authenticated cards do not ordinarily require another 3DS authentication.
- **Fraud liability** (L19). Payments made without 3DS under an exemption receive no fraud liability shift. To seek liability shift on an otherwise exempt payment, request 3DS by setting `request_three_d_secure` to `any` on the PaymentIntent or SetupIntent.
- **Existing cards** (L23). Stripe treats cards entered before April 1, 2025, or migrated from another processor as previously authenticated with 3DS.
- **Automatic authentication and enablement** (L24–34). Stripe does not automatically use 3DS for debit or prepaid cards, Apple Pay, Google Pay or MOTO payments. Integrations must contact Stripe Support to request enablement if they do not use Stripe Customer objects, store and authenticate cards outside Stripe, or process payments from devices without 3DS support.
- **Customer-initiated transactions (CIT)** (L35–39). A SetupIntent with `usage=on_session` skips 3DS unless requested. If the card was not authenticated when saved, its first payment requires 3DS. After authentication, Stripe treats the saved card as exempt, but the integration must assess risk at each subsequent payment and request 3DS when warranted. Stripe Radar is one option for that assessment.
- **CIT login controls** (L40–45). The login process must meet at least two of five checklist requirements to use this exemption. The controls cover restricting suspicious IP addresses, limiting login attempts, two-factor authentication or similar measures, login notifications or throttling, and device fingerprinting or similar measures. Otherwise, manually request 3DS on every payment with `request_three_d_secure=any`.
- **Merchant-initiated transactions (MIT), including Stripe Billing** (L46–48). Saving a card requires a SetupIntent with `usage=off_session` and 3DS. If authenticated when saved, the card can be used for later MIT payments without requiring 3DS. When a contract, service or product change requires customer approval, the associated payment must be customer-initiated and explicitly request 3DS.
- **Link** (L49–51). The exemption requires prior successful 3DS authentication of the card. The guide attributes eligibility to Link’s login attempt limits and login notifications, throttling or similar measures.

## Related

- [[stripe]]
- [[stripe-3d-secure]]

## Raw Sources

- [[raw/stripe-payments-3d-secure-japan-exemptions-2026-11-07|payments/3d-secure/japan-exemptions · 2026-11-07]]
