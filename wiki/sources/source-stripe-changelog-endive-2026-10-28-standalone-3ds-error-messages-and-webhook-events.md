---
title: "Stripe — Adds webhook events and error messages for the Standalone 3DS API"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-3d-secure]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/standalone-3ds-error-messages-and-webhook-events"
raw_files:
  - "stripe-changelog-endive-2026-10-28-standalone-3ds-error-messages-and-webhook-events-2026-12-29.md"
---

## December 29, 2026 · Adds webhook events and error messages for the Standalone 3DS API

Stripe’s `2026-10-28.endive` release adds Standalone 3DS Authentication events so integrations can subscribe to status changes instead of polling. Stripe also sends a separate event when the cardholder loads the challenge page.

- Skip authentication when an unsupported 3DS2 card produces a created Authentication with `status=error` and `outcome=not_supported`. Stripe returns no request error in this case, even though the REST API table lists `three_d_secure_authentication_not_supported` among the added codes.
- Automatically retry requests returning `three_d_secure_authentication_upstream_error` because an authentication partner error prevented Stripe from completing the request.
- Check the API version in Workbench. Upgrade to the corresponding SDK or send `Stripe-Version: 2026-10-28.endive` on direct API requests. Upgrade webhook endpoint versions and test the integration, including Connect if applicable.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-standalone-3ds-error-messages-and-webhook-events-2026-12-29|Adds webhook events and error messages for the Standalone 3DS API, December 29]] · What’s new and Impact, lines 7–17. Changes, REST API, lines 21–33. Upgrade, REST API, lines 113–120. SDK-specific changes and upgrade instructions appear at lines 35–109 and 124–199.

## Related

[[stripe]] · [[stripe-3d-secure]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-standalone-3ds-error-messages-and-webhook-events-2026-12-29|December 29, 2026 · Adds webhook events and error messages for the Standalone 3DS API]]

