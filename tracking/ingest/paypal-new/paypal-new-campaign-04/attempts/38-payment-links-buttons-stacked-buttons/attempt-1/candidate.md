---
title: "PayPal developer portal · Stacked buttons"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/payment-links-buttons/stacked-buttons"
raw_files:
  - "paypal-new/payment-links-buttons/stacked-buttons-2026-12-26.md"
tags: [paypal, payment-links]
---

## Overview

The December 26 guide describes how merchants create a PayPal-hosted button in a vertical stack of funding buttons using `POST /v1/checkout/payment-resources` with `integration_mode=BUTTON`. Merchants need a PayPal Business account, Payment Links and Buttons enabled in Apps and Credentials, and an OAuth 2.0 access token for each call (lines 19–25, 37–53).

If you include `customization`, set `customization.stacked.paypal_button.label` to `paypal`, `checkout`, `buynow` or `pay` in lowercase. The guide documents `201 Created` with HTML and React snippets in `code_snippets.stacked`. Add `head` to the page head and `button_placement` where the button should appear (lines 31–35, 68–70, 110–128).

`PUT` replaces the entire resource. Omitting `customization` clears the label. After a bodyless `204 No Content`, use `GET` with the button ID to confirm the update (lines 170–174, 202–204).

This conflicts with the separate December Payment Links and Buttons API guide, which limits support to payment links and says the API returns no button code. The stacked button sandbox examples specify no JavaScript SDK version and do not establish production availability (lines 46–53, 110–120).

## Integration detail

The December guide says `GET` regenerates the embed snippets on each request using the current configuration and resolved client ID, although the example response omits `code_snippets` and `links` (lines 132–146).

## Related

- Company [[paypal]]
- Topic [[paypal-payment-links]]

## Raw Sources

- [[raw/paypal-new/payment-links-buttons/stacked-buttons-2026-12-26|December 26, 2026 website snapshot]]
