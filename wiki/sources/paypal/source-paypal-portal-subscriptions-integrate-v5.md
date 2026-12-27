---
title: "PayPal developer portal · Integrate Subscriptions · v5"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/subscriptions/integrate/v5"
raw_files:
  - "paypal-new/subscriptions/integrate/v5-2026-12-26.md"
  - "paypal-new/subscriptions/integrate-2026-07-15.md"
tags: [paypal, subscriptions]
---

## Overview

PayPal’s JavaScript SDK v5 guide covers troubleshooting or maintaining existing Subscriptions integrations for recurring billing only. PayPal recommends JavaScript SDK v6 for new integrations (lines 18–20).

The merchant needs a sandbox client ID, access token and business and personal account credentials (lines 26–35). On the server, create a product with the Catalog Products REST API, then pass its ID to the Subscriptions REST API to create a plan. Each currency needs a separate plan (lines 40–75, 120–126 and 175–191).

The client-side v5 example loads `vault=true&intent=subscription`, passes the plan ID to `actions.subscription.create` and displays the subscription ID on approval (lines 239–260). The JavaScript SDK v5 guide lists `onShippingChange`, `onShippingAddressChange` and `onShippingOptionsChange` as incompatible with Subscriptions (line 279). The [[source-paypal-portal-subscriptions-integrate-v6|v6 guide]] describes optional shipping address and shipping option callbacks.

In sandbox, the buyer selects **Agree & Subscribe**. Verify the subscription in the buyer’s active automatic payments and the merchant’s **Subscriptions** tab (lines 271–298).

## Related July 15, 2026 guide

The July guide used `/subscriptions/integrate` and introduced the integration without an SDK version warning (July lines 5–24). The December guide at the different URL `/subscriptions/integrate/v5` limits v5 to existing integrations and recommends v6 for new integrations (December lines 11–20).

## Related

- Company [[paypal]]
- Topic [[paypal-subscriptions]]

## Raw Sources

- [[raw/paypal-new/subscriptions/integrate/v5-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/subscriptions/integrate-2026-07-15|July 15, 2026 related guide, different URL]]
