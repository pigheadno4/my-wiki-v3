---
title: "Stripe — Apple App Store connector for Revenue Recognition"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/data-import/apple-app-store"
raw_files:
  - "stripe-revenue-recognition-data-import-apple-app-store-2026-11-07.md"
tags: [stripe, revenue-recognition-data-import]
---

## Overview

The November 7, 2026 guide described daily automated imports of Apple App Store auto-renewable subscription purchases into Stripe Revenue Recognition, migration from manual CSV imports, accounting for purchases and refunds, and subscriber-level audits.

## Key takeaways and detail locators

- The connector excluded one-time in-app purchases. Report availability required at least one auto-renewable subscription sale, including sales at introductory prices. After connector setup, reports could take up to 24 hours to reflect imported data. (L9–13, L20, L79)
- Onboarding backfilled up to one year. To avoid double-counting, the guide instructed users to delete all manually uploaded Apple CSV transactions from the past year so the connector could replace them. It recommended retaining CSV uploads for Apple transactions older than one year. (L22–32)
- Revenue reflected developer proceeds because customer prices included taxes and Apple commissions. Apple supplied insufficient data for Stripe to book tax liabilities or commissions. Free trials generated no journal entries. (L40, L73, L78)
- In the December 3–January 3 monthly subscription example, the customer paid 32 USD and the developer received 31 USD, billed and paid in full on December 3. The illustrative December entries were External Asset +31, Revenue +28 and Deferred Revenue +3 USD. January showed Revenue +3 and Deferred Revenue −3 USD. (L38–48)
- In the January 2–April 2 subscription example, the customer paid 91 USD and the developer received 90 USD. A full refund on February 1 after 30 days of service reduced External Asset by 90 USD, offset 30 USD of recognized revenue through External Refunds as contra revenue, and cleared 60 USD of deferred revenue. (L52–60)

> [!warning] Contradiction
> The refund example described a January 2 purchase, a February 1 refund and an end-of-April summary, but the table labeled its columns December and January. December showed Revenue +30, Deferred Revenue +60 and External Asset +90 USD. January showed Deferred Revenue −60, External Asset −90 and External Refunds +30 USD. The guide did not reconcile those dates. (L52–69)

- Subscriber-level audits were the most detailed available because Apple financial reports omitted invoice IDs. The guide directed users to select a number in Period summary, identify Apple subscribers by their numeric-only names and select a subscriber to view account balances. (L77, L81–86)

## Related

- [[stripe]]
- [[stripe-revenue-recognition-data-import]]

## Raw Sources

- [[raw/stripe-revenue-recognition-data-import-apple-app-store-2026-11-07|revenue-recognition/data-import/apple-app-store · 2026-11-07]]
