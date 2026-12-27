---
title: "PayPal developer portal · Integrate subscriptions with PayPal's JavaScript SDK v6 · v6"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/subscriptions/integrate/v6"
raw_files:
  - "paypal-new/subscriptions/integrate/v6-2026-12-26.md"
tags: [paypal, subscriptions]
---

## Overview

PayPal’s JavaScript SDK v6 guide covers server-hosted recurring payments. Merchants need a PayPal Business account enabled for Subscriptions, a client ID and secret, an existing `plan_id`, an API-capable back end and HTTPS in production (lines 21–30).

- Initialize the SDK with `paypal-subscriptions`. The `paypal-billing-agreements` component is deprecated in v6. The initialization table marks `clientId` as required, but the authentication note specifies `clientToken` for flows that include Fastlane (lines 45–49 and 125–133).
- Check PayPal eligibility with `findEligibleMethods()` and `paymentFlow: "RECURRING_PAYMENT"` before revealing the subscribe button. Create the subscription payment session when PayPal is eligible for that session (lines 135–162).
- On click, the merchant’s server uses an access token and the plan ID to create the subscription through the Subscriptions API. Pass the promise resolving to `{ subscriptionId }` directly to `session.start()`. Awaiting it first can cause popup blocking (lines 200–233 and 306–342).
- After buyer approval triggers `onApprove`, verify `ACTIVE` server-side before fulfillment. Authenticate callers, enforce subscription ownership before lookup and return only necessary fields to the browser (lines 350–381 and 419–430).

## Integration detail

The v5 comparison identifies `data.subscriptionID` as the approval property in v5. JavaScript SDK v6 uses `data.subscriptionId` and includes `data.payerId` when available (lines 461–472).

## Related

- Company [[paypal]]
- Topic [[paypal-subscriptions]]

## Raw Sources

- [[raw/paypal-new/subscriptions/integrate/v6-2026-12-26|December 26, 2026 website snapshot]]
