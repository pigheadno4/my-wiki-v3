---
title: "Stripe — Makes Pix bank transaction and QR code properties generally available"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-pix]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/pix-payment-details-qr-code-preview-removal"
raw_files:
  - "stripe-changelog-endive-2026-12-16-pix-payment-details-qr-code-preview-removal-2026-12-29.md"
---

## December 29, 2026 · Makes Pix bank transaction and QR code properties generally available

Stripe’s December 16, 2026 Endive release documents general availability of Pix bank transaction IDs and PaymentIntent QR code details. The REST API marks these Pix response fields as required, and existing preview users need no integration changes.

- `payment_method_details.pix.bank_transaction_id` applies to `Charge`, `PaymentAttemptRecord` and `PaymentRecord`. The required fields under `PaymentIntent.next_action.pix_display_qr_code` are `data`, `expires_at`, `hosted_instructions_url`, `image_url_png` and `image_url_svg`.
- Ruby, Python, PHP and Node.js users can read these properties without checking for their presence. The change leaves Java, Go and .NET SDKs unaffected.
- To adopt `2026-12-16.endive`, check the current version in Workbench and upgrade the corresponding SDK or send `Stripe-Version: 2026-12-16.endive` on direct API requests. Upgrade webhook endpoint versions and test the integration, including Connect if used. The SDK upgrade instructions give a 72-hour rollback window after the Workbench upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-pix-payment-details-qr-code-preview-removal-2026-12-29|Makes Pix bank transaction and QR code properties generally available, December 29]] · What’s new and Impact, lines 7–22. Changes, lines 24–66. Upgrade, lines 68–156.

## Related

[[stripe]] · [[stripe-pix]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-pix-payment-details-qr-code-preview-removal-2026-12-29|December 29, 2026 · Makes Pix bank transaction and QR code properties generally available]]

