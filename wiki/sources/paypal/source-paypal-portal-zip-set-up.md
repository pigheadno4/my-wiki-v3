---
title: "PayPal · Zip · Set up Zip and onboard merchants"
type: source
date_ingested: 2027-01-01
original_format: webpage
canonical_url: "https://developer.paypal.com/limited-release/alternative-payment-methods/zip/set-up"
raw_files:
  - "paypal-new/limited-release/alternative-payment-methods/zip/set-up-2027-01-01.md"
tags: [paypal, apm, zip, onboarding, partner-referrals, webhooks]
---

## Overview

PayPal’s limited-release setup page covers sandbox testing, live configuration and Zip merchant onboarding. Line 65 has an Afterpay heading, but the steps below it, product array and referral example all specify Zip (lines 63–93 and 350–366).

## Key takeaways

- Create a sandbox Merchant app with a business account, register the listener, keep its webhook ID for verification and obtain app credentials. The sandbox walkthrough uses personal and business test logins (lines 20–44).
- In Live, enable Accept payments, configure Live Webhooks, retain the live ID and credentials and enable Zip. The setup page recommends `CHECKOUT.ORDER.COMPLETED` and `PAYMENT.CAPTURE.DENIED` (lines 48–63).
- Under Account Settings → Products & Services → Payment Methods, select Zip and Get Started. If missing, contact the account manager for eligibility and compliance review (lines 74–85).

## Details

### Partner Referrals v2

Use `POST /v2/customer/partner-referrals` with an access token and `products` set to `["ZIP"]`. Include `operations`, `legal_consents` and `business_entity` with structure, industry, incorporation, names, addresses, annual and monthly volume ranges and purpose code. `tracking_id` identifies the merchant. Without `SHARE_DATA_CONSENT` PayPal does not retain the customer data (lines 89–93 and 401–413).

The Australian example uses AUD. For US merchants the guide calls for US country codes and USD in both volume ranges (line 389). The response example represents links as an array by `rel`, although the table uses object notation. Redirect to the single-use `action_url`. GET `self` to replace an expired URL. Retrieval exposes only the partner-supplied merchant data (lines 370–395 and 421–423).

The partner note uses `PayPal-Partner-Attribution-Id` for the BN code on server-side Orders calls. URL onboarding is reserved for prior users or a specific need and requires a business account (lines 427–433).

## Related

- Companies: [[paypal]]
- Concepts: [[paypal-zip]], [[paypal-apm]]
- [[source-paypal-portal-zip-supported-countries-payment-options|Zip eligibility and merchant categories]]

## Raw Sources

- [[raw/paypal-new/limited-release/alternative-payment-methods/zip/set-up-2027-01-01|Zip · Set up Zip and onboard merchants · January 1, 2027]] — PayPal Developer, limited release
