---
title: "Stripe — Allows updating the capture method on payment links"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-payment-links]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-11-18/payment-links-update-capture-method"
raw_files:
  - "stripe-changelog-endive-2026-11-18-payment-links-update-capture-method-2026-12-29.md"
---

## December 29, 2026 · Allows updating the capture method on payment links

Stripe’s `2026-11-18.endive` release lets API users change how funds are captured through an existing Payment Link without replacing the URL shared with customers. The release adds `payment_intent_data.capture_method` to Payment Link Update, a setting previously available only at creation.

Check the API version in Workbench. Upgrade to the corresponding SDK or, for direct REST requests, send `Stripe-Version: 2026-11-18.endive`. Upgrade webhook endpoint versions and test the integration, including Connect if applicable. The SDK upgrade instructions specify a 72-hour rollback window after the Workbench upgrade. Separately, the Create request schema makes `capture_method` emptyable while retaining `automatic`, `automatic_async` and `manual`.

Evidence — [[raw/stripe-changelog-endive-2026-11-18-payment-links-update-capture-method-2026-12-29|Allows updating the capture method on payment links, December 29]] · What’s new and Impact, lines 7–13. Changes → REST API, lines 17–25. SDK parameter changes, lines 27–95. Upgrade → REST API and language-specific SDK versions, lines 97–185.

## Related

[[stripe]] · [[stripe-payment-links]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-11-18-payment-links-update-capture-method-2026-12-29|December 29, 2026 · Allows updating the capture method on payment links]]

