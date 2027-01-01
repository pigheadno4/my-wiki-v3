---
title: "Stripe — Import external data into Stripe"
type: source
date_ingested: 2026-12-31
original_format: webpage
tags: [stripe, stripe-data-import]
canonical_url: "https://docs.stripe.com/data/import-external-data"
raw_files:
  - "stripe-data-import-external-data-2026-12-29.md"
  - "stripe-data-import-external-data-2026-11-07.md"
---

## December 29, 2026 · Import external data into Stripe

Choose a recurring connector for scheduled imports or upload a one-time CSV from the destination product for backfills and corrections. Verify both the import result and the destination product’s output before treating processing as complete.

- Manage recurring connections in Data management under Connectors. For Amazon S3 or Google Cloud Storage, match the template to the product and file format. The general S3 list includes CSV, TSV, JSON and JSON Lines, without establishing TSV support for Billing meter events.
- Apple App Store auto-renewable subscriptions and Google Play financial reports feed Revenue Recognition. Billing meter events support Dashboard uploads or S3 imports. Importing non-Stripe transactions for Capital underwriting for connected accounts is in public preview through transaction CSV uploads or Amazon S3 imports.
- Shopify transactions support Stripe Tax threshold monitoring, reporting and filing. Request private preview access to connect a Campfire workspace, Rillet organization or QuickBooks account. Campfire covers invoice sales as you send invoices or receive payments, Rillet covers fully paid invoices, and QuickBooks Online covers invoices and refund receipts when you email them from QuickBooks.
- Check Import sets or the product’s import page for status and record-level errors. Resolve failed records and verify the product’s output. Manual Revenue Recognition reports typically update in 3–4 hours. Stripe fetches Apple App Store data on a schedule, then Revenue Recognition processing takes approximately 24 hours after connector import. Check the report’s freshness timestamp before re-importing missing data.

On November 7, 2026, the guide described no-code Dashboard imports, Import Set monitoring, one-time uploads, recurring S3 and app store imports, bulk JSON meter events and third-party Stripe Tax transactions (lines 7–38). On December 29, 2026, it separates scheduled connectors from product-specific CSV uploads, adds Google Cloud Storage, documents public-preview imports of non-Stripe transactions for connected-account Capital underwriting and identifies Stripe Tax integrations with their access conditions. It also directs users to verify product output separately from file processing (lines 7–56). Both captures instruct users to enter an email address to request access for unsupported data ingestion (November lines 40–50, December lines 58–68). The expanded guidance does not establish rollout dates, account eligibility or removal of JSON meter-event imports.

Evidence — [[raw/stripe-data-import-external-data-2026-12-29|Import external data into Stripe, December 29]] · December 29, 2026, lines 7–16 for import methods and monitoring, 18–36 for connectors and preview access, 38–47 for product requirements, 49–56 for completion and report timing, and 58–68 for unsupported data access requests.

## Related

[[stripe]] · [[stripe-data-import]]

## Raw Sources

- [[raw/stripe-data-import-external-data-2026-12-29|December 29, 2026 · Import external data into Stripe]]

- [[raw/stripe-data-import-external-data-2026-11-07|Previous November 7 capture for comparison]]

