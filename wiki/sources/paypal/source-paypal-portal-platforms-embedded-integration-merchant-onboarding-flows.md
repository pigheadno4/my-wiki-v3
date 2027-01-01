---
title: "PayPal developer portal · Merchant onboarding flows for embedded integration"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/embedded-integration/merchant-onboarding-flows"
raw_files:
  - "paypal-new/platforms/embedded-integration/merchant-onboarding-flows-2026-12-26.md"
  - "paypal-new/platforms/embedded-integration/merchant-onboarding-flows-2026-07-15.md"
tags: [paypal, embedded-integration]
---

## Overview

After Partner SDK integration, merchants link a qualified PayPal business account or create one and consent to data sharing. PayPal creates a partner delegated merchant account and sends `CUSTOMER.MANAGED-ACCOUNT.ACCOUNT-CREATED` with `account_id`.

- **Existing merchants (lines 19–51).** Verified accounts receive instant approval and can process payments immediately. Unverified merchants must complete their profile and submit documents. PayPal enables payment capabilities after approval.
- **New merchants (lines 55–71).** Merchants provide business and beneficial owner details. `ACCOUNT-STATUS-CHANGED` can indicate verification in progress, required document upload after failed instant verification, or verification completion. PayPal sends no webhook for rejected documents.

Line 73 describes payment status checks using `account_id` or `tracking_id` but links to onboarding status.

## Changes since July 15, 2026

December lines 19–23 clarify that existing business accounts can be linked and distinguish immediate processing for verified accounts, where July lines 13–17 described linking and immediate processing together for verified accounts. Both versions document additional verification for unverified merchants and the rejected-document webhook exception for new merchants (July lines 29–44 and 61–64, December lines 35–50 and 67–70).

## Related

- Company [[paypal]]
- Topic [[paypal-embedded-integration]]

## Raw Sources

- [[raw/paypal-new/platforms/embedded-integration/merchant-onboarding-flows-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/platforms/embedded-integration/merchant-onboarding-flows-2026-07-15|July 15, 2026 comparison snapshot]]
