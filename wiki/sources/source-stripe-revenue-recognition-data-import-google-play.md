---
title: "Stripe — Connector for Google Play in Revenue Recognition"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/data-import/google-play"
raw_files:
  - "stripe-revenue-recognition-data-import-google-play-2026-11-07.md"
tags: [stripe, revenue-recognition-data-import]
---

## Overview

The November 7, 2026 guide described daily automated imports of Google Play subscription purchases into Stripe Revenue Recognition, migration from manual CSV imports, illustrative purchase and refund accounting, and audits by Google order.

## Key takeaways and detail locators

- The guide linked to separate connector setup instructions. Reports could take up to 24 hours to reflect imported data. The connector discovered apps through Google Play reports, so apps without report data did not appear. Each catalog required service account access to its app. A successful catalog fetch did not establish complete subscription details or recognition. The guide advised reviewing imported transactions and recognition reports before reconciliation. (L13–21)
- Onboarding backfilled up to one year. To avoid double-counting when switching from manual imports, the guide directed users to the separate deletion procedure for all manually uploaded Google transactions from the past year. Connector imports would replace those entries. It explicitly warned against deleting Google CSV transactions older than one year. (L23–35)
- In the illustrative monthly purchase, the subscriber paid 31 USD in full on December 3 for service through January 3. December showed External Asset +31, Revenue +28 and Deferred Revenue +3. January showed Revenue +3 and Deferred Revenue −3. (L37–57)
- In the illustrative refund, a 90 USD subscription ran from January 2 to April 2, with a full refund on February 1 after 30 days of service. The example showed initial External Asset +90, Revenue +30 and Deferred Revenue +60. The refund reduced External Asset by 90 USD, cleared Deferred Revenue by 60 USD and recorded External Refunds +30 USD in a contra revenue account to offset recognized revenue. (L59–76)

> [!warning] Contradiction
> The refund narrative described a January purchase, a February refund and an end-of-April summary, but the table labeled its columns December and January. The guide did not resolve which months the columns represented. (L61–76)

- Stripe generated no journal entries for free trials. Revenue Recognition did not support withholding taxes or commission fees reported by Google. (L78–84)
- To audit an order’s account balances, the guide directed users to click a number in Period summary, open the Invoice tab and select a Google order identified by the `GPA` prefix. (L86–92)

## Related

- [[stripe]]
- [[stripe-revenue-recognition-data-import]]

## Raw Sources

- [[raw/stripe-revenue-recognition-data-import-google-play-2026-11-07|revenue-recognition/data-import/google-play · 2026-11-07]]
