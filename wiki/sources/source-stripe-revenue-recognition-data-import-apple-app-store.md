---
title: "Stripe — Apple App Store connector for Revenue Recognition"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/data-import/apple-app-store"
raw_files:
  - "stripe-revenue-recognition-data-import-apple-app-store-2026-12-29.md"
  - "stripe-revenue-recognition-data-import-apple-app-store-2026-11-07.md"
tags: [stripe, revenue-recognition-data-import]
---

## December 29, 2026 · Stripe Connector for the Apple App Store

The Stripe Connector imports Apple App Store auto-renewable subscription purchases daily into Revenue Recognition. It neither collects another payment nor creates a Stripe Billing subscription. Reports reflect imported data approximately 24 hours after import, and a successful sync alone does not establish accounting visibility.

- The connector excludes one-time in-app purchases. Report availability requires at least one auto-renewable subscription sale, including sales at introductory prices. Onboarding backfills up to one year. Delete all manually uploaded Apple CSV transactions from the past year when migrating to avoid double-counting. Stripe recommends retaining older uploads. (L43–51, L98)
- Check the latest sync in Data management, then the Revenue Recognition freshness timestamp and subscriber balances. Avoid manual copies during processing. For failed syncs, resolve authentication or Apple agreement issues. Allow up to 24 hours for overlapping CSV deletions to appear in reports. For unexpected amounts or service periods, compare the source report with the subscriber audit and contact Stripe support before manual replacement or re-import. Do not assume CSV uploads replace connector records or reconnection reverses entries. Open past periods requiring correction and wait for recalculation. (L26–39)
- Revenue uses developer proceeds. Stripe lacks the data to book Apple commissions or tax liabilities or provide invoice-level audits. Full refunds offset recognized revenue through contra revenue and clear unused deferred revenue. Free trials generate no journal entries. (L57–59, L71–79, L92–97)

On November 7, 2026, the guide described near real-time availability and allowed up to 24 hours for reports to reflect imported data without specifying the starting event (L13, L20). On December 29, 2026, it specified an estimate of approximately 24 hours after connector import, distinguished sync success from accounting visibility and added verification and correction instructions (L13, L20–39). The December 29 refund table corrected the November 7 December and January headings to January and February, matching the purchase and refund dates. The amounts and end-of-April summary remained unchanged (November 7 L52–69, December 29 L71–88). The earlier concept warning applies to the November capture.

Evidence — [[raw/stripe-revenue-recognition-data-import-apple-app-store-2026-12-29|Stripe Connector for the Apple App Store, December 29]] · Get started and Follow an import through to revenue, L18–39. CSV migration, L41–51. Subscription refund, L69–88. Limitations and Audit numbers, L94–105.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-revenue-recognition-data-import-apple-app-store-2026-12-29|December 29, 2026 · Stripe Connector for the Apple App Store]]

- [[raw/stripe-revenue-recognition-data-import-apple-app-store-2026-11-07|revenue-recognition/data-import/apple-app-store · 2026-11-07]]
