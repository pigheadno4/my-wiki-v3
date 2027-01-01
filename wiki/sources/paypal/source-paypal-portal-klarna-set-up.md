---
title: "PayPal · Klarna · Account setup and partner referrals"
type: source
date_ingested: 2027-01-01
original_format: webpage
canonical_url: "https://developer.paypal.com/limited-release/alternative-payment-methods/klarna/set-up"
raw_files:
  - "paypal-new/limited-release/alternative-payment-methods/klarna/set-up-2027-01-01.md"
tags: [paypal, apm, klarna, onboarding, partner-referrals]
---

## Overview

PayPal’s limited-release setup guide separates merchant activation from app configuration. A business account with Expanded Checkout enabled is a prerequisite (lines 16–20).

## Key takeaways

- Create a sandbox Merchant app, retain the webhook ID for verification and test with separate personal and business credentials (lines 22–53).
- In Live, enable Accept payments, save the live credentials, register webhooks and enable Klarna. PayPal recommends `CHECKOUT.ORDER.APPROVED`, `PAYMENT.AUTHORIZATION.CREATED`, `PAYMENT.CAPTURE.COMPLETED` and `PAYMENT.CAPTURE.DENIED` (lines 55–74).

## Details

### Enablement

Under Account Settings → Products & Services → Payment Methods, eligible sellers choose Klarna and Get Started. If it is absent, use the appropriate sandbox or live unified onboarding URL with seller country and `products=KLARNA`. Activation follows eligibility and compliance review (lines 76–101).

### Partner referrals

Use `POST /v2/customer/partner-referrals` with the `KLARNA` product. The table marks `business_entity`, `operations`, `legal_consents` and `products` as required. The partner can track the merchant with `tracking_id`. Without `SHARE_DATA_CONSENT` PayPal does not store the customer data (lines 103–109, 190–198).

Redirect the merchant to the single-use `action_url`. GET the `self` link to renew an expired link. The referral read returns partner-supplied information only. Include the partner BN code in `PayPal-Partner-Attribution-Id` on server-side Orders requests (lines 186–208).

> [!warning] Contradiction · Referral field type
> The example uses a nested `business_entity` object (lines 113–164), but line 194 labels it a string. Verify the v2 field shape before implementing.

## Related

- Companies: [[paypal]]
- Concepts: [[paypal-klarna]], [[paypal-apm]]
- [[source-paypal-portal-klarna-supported-countries-payment-options|Merchant markets]] and [[source-paypal-portal-klarna-legal-privacy-requirements|Disclosures]]

## Raw Sources

- [[raw/paypal-new/limited-release/alternative-payment-methods/klarna/set-up-2027-01-01|Klarna · Account setup and partner referrals · January 1, 2027]] — PayPal Developer, limited release
