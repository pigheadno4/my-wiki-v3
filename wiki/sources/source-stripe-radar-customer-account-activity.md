---
title: "Stripe — Radar customer account activity"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/radar/customer-account-activity"
raw_files:
  - "stripe-radar-customer-account-activity-2026-12-29.md"
  - "stripe-radar-customer-account-activity-2026-11-07.md"
tags: [stripe, radar]
---

## December 29, 2026 · Customer account activity

Stripe’s Account Activities API records customer registration and login attempts without returning a risk score. A customer account evaluation can provide multi-accounting or account-sharing scores and record the activity in the same call.

- Send requests from your back-end server. Create or reuse a `Customer`, use the same customer ID across registration, login and payments, and keep all objects in the request’s sandbox or live environment. Store the API key in an environment variable or secrets manager and use a restricted key with the necessary permissions when possible. (L15–16)
- Create a short-lived Radar Session shortly before each attempt is reported using Radar.js on the web or the Stripe iOS or Android SDK in native apps. Send its ID to the server. If creation fails, supply `client_details.data.ip` instead of `client_details.radar_session`. User agent and referrer are optional. (L20–22)
- Send `registration_attempt` when a customer tries to create an account and `login_attempt` for every existing customer login attempt. For earlier events, override the default creation time in `occurred_at` with the actual ISO 8601 timestamp. In a sandbox, check the returned type, customer ID and attempt-specific Radar Session ID for both event types. Success confirms recording only. (L26–82)

On November 7, 2026, the guide directed clients to use Stripe.js. On December 29, 2026, it specified Radar.js for web pages and the Stripe iOS or Android SDK for native apps (both L20). The two examples changed from `2026-10-28.preview` to `2026-12-16.preview` and replaced masked IDs with named placeholders (both captures L29–42, L52–65). The endpoint, reporting conditions and distinction between recording and scoring stayed the same (both L9–11, L26–68, L82).

Evidence — [[raw/stripe-radar-customer-account-activity-2026-12-29|Customer account activity, December 29]] · Capture device data (L18–22), registration and login request examples (L24–68), event timing and sandbox verification (L70–82).

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described how to build a customer activity history by reporting registration and login attempts through the Account Activities API without requesting a risk evaluation. Creating an `AccountActivity` returned no risk score. A customer account evaluation could provide multi-accounting or account-sharing scores and record the activity in the same call.

## Key takeaways and detail locators

- The guide instructed businesses to create or reuse a `Customer`, use the same customer ID across registration, login and payments, and keep all objects in the same sandbox or live environment as the request. Requests came from the back-end server. Stripe advised storing the API key in an environment variable or secrets manager and using a restricted key with the necessary permissions when possible. (L15–16)
- For each attempt, the client used Stripe.js to create a short-lived Radar Session shortly before reporting and sent its ID to the server. If session creation failed, the guide directed businesses to substitute `client_details.data.ip` for `client_details.radar_session`. User agent and referrer were optional. A Radar Session supplied more device information than an IP address alone. (L20–22)
- Both examples used `POST /v2/signals/account_activities` with `Stripe-Version: 2026-10-28.preview`. The request body identified the customer in `account_details.customer` and placed device details under the matching attempt object. The guide called for `registration_attempt` when a customer tried to create an account and `login_attempt` for every existing customer login attempt, including those without an evaluation. (L26–68)
- `occurred_at` defaulted to the activity’s creation time. For an earlier event, the guide specified its actual occurrence time as an ISO 8601 timestamp. (L70–72)
- The sandbox check used a customer and Radar Session from the same environment for each attempt type. The guide instructed readers to verify the returned type, customer ID and attempt-specific Radar Session ID. Success confirmed recording only. It directed readers to the separate customer account evaluation guide for testing scores and reporting decisions. (L74–82)

## Related

- [[stripe]]
- [[stripe-radar]]

## Raw Sources

- [[raw/stripe-radar-customer-account-activity-2026-12-29|December 29, 2026 · Customer account activity]]

- [[raw/stripe-radar-customer-account-activity-2026-11-07|radar/customer-account-activity · 2026-11-07]]
