---
title: "PayPal developer portal · Troubleshoot PayPal Complete Payments integrations"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/troubleshoot"
raw_files:
  - "paypal-new/platforms/troubleshoot-2026-12-26.md"
  - "paypal-new/platforms/troubleshoot-2026-07-15.md"
tags: [paypal, platforms]
---

## Overview

This advanced JavaScript SDK v5 guide helps partners troubleshoot PayPal Complete Payments integrations and live accounts. Before a partner can authorize an order with `intent=auth`, the seller must complete onboarding and grant the app permission (line 29). Put the BN code in the SDK script’s `data-partner-attribution-id` attribute (lines 55–61). Going live requires line-item details in the Orders v2 request body for compliance review (lines 67–109).

For missing live webhooks, the allowlist contains stray `§` separators (lines 131–137). PayPal representatives provide support from testing through 30 days after launch. After that, contact merchant technical support (lines 147–151). Use the seller account’s primary email for ticket priority and never send API passwords (lines 183–196).

## Changes since July 15, 2026

December names PayPal Complete Payments and adds JavaScript SDK v5 and ADVANCED badges (December lines 6–21), while July used a generic troubleshooting title and introduction (July lines 5–9). December directs partners to put the BN code in the SDK script and corrects the malformed example (December lines 55–61), replacing July’s instruction to include the script in an Orders v2 API call (July lines 39–47).

## Related

- Company [[paypal]]
- Topic [[paypal-platforms]]

## Raw Sources

- [[raw/paypal-new/platforms/troubleshoot-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/platforms/troubleshoot-2026-07-15|July 15, 2026 comparison snapshot]]
