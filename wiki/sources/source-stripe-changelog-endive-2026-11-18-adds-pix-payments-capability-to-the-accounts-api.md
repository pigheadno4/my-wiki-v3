---
title: "Stripe — Adds Pix payments to the Accounts v2 API"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-accounts-v2]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-11-18/adds-pix-payments-capability-to-the-accounts-api"
raw_files:
  - "stripe-changelog-endive-2026-11-18-adds-pix-payments-capability-to-the-accounts-api-2026-12-29.md"
---

## December 29, 2026 · Adds Pix payments to the Accounts v2 API

The November 18, 2026 Endive release documents how platforms can request `configuration.merchant.capabilities.pix_payments` when creating or updating an eligible connected account through Accounts v2. Use the capability’s `status` and `status_details` to track activation and identify any remaining steps to enable Pix.

- The REST API also adds `pix_payments` to the capability restriction values for current and future requirements and to `updated_capability` on the Merchant capability status update event.
- For `2026-11-18.endive`, upgrade to the corresponding SDK version or, without an SDK, send `Stripe-Version: 2026-11-18.endive`. Upgrade webhook endpoint API versions and test the integration, including Connect if used.
- The language-specific upgrade instructions document a 72-hour API version rollback window after the Workbench upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-11-18-adds-pix-payments-capability-to-the-accounts-api-2026-12-29|Adds Pix payments to the Accounts v2 API, December 29]] · What’s new, lines 9–11. Changes → REST API, lines 19–23. Upgrade → REST API, lines 91–96, and individual SDK instructions, lines 100–173.

## Related

[[stripe]] · [[stripe-accounts-v2]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-11-18-adds-pix-payments-capability-to-the-accounts-api-2026-12-29|December 29, 2026 · Adds Pix payments to the Accounts v2 API]]

