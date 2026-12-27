---
title: "PayPal developer portal · Choose between subscription solutions"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/subscriptions/choose-solution"
raw_files:
  - "paypal-new/subscriptions/choose-solution-2026-12-26.md"
tags: [paypal, subscriptions]
---

## Overview

PayPal compares two ways for merchants to create and manage subscriptions. The PayPal Business dashboard supports manual, no-code plan management. The Subscriptions REST API lets merchants automate product, plan and billing management from their backend (lines 32–42).

PayPal recommends the dashboard for low to moderate subscription volumes and the API for higher volumes, automation or integration with the merchant’s own checkout. These are recommendations, not volume limits. The API requires backend development, REST API integration and OAuth 2.0 authentication (lines 50–52).

Merchants can track and manage all subscriptions in the dashboard, including those created through the API. Dashboard controls include cancellation and pausing billing. The API option uses API calls and webhooks for lifecycle management (lines 44 and 54).

## Integration detail

The dashboard option provides a PayPal-managed checkout button for the merchant’s website. The API option uses a JavaScript SDK button in the merchant’s own checkout (line 55).

## Related

- Company [[paypal]]
- Topic [[paypal-subscriptions]]

## Raw Sources

- [[raw/paypal-new/subscriptions/choose-solution-2026-12-26|December 26, 2026 website snapshot]]
