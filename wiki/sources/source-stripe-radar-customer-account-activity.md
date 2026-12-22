---
title: "Stripe — Radar customer account activity"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/radar/customer-account-activity"
raw_files:
  - "stripe-radar-customer-account-activity-2026-11-07.md"
tags: [stripe, radar]
---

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

- [[raw/stripe-radar-customer-account-activity-2026-11-07|radar/customer-account-activity · 2026-11-07]]
