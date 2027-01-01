---
title: "Stripe — Extension points"
type: source
date_ingested: 2026-12-31
original_format: webpage
tags: [stripe, stripe-apps]
canonical_url: "https://docs.stripe.com/extensions/extension-points"
raw_files:
  - "stripe-extensions-extension-points-2026-12-29.md"
  - "stripe-extensions-extension-points-2026-11-07.md"
---

## December 29, 2026 · Extension points

Developers can use Stripe extension points in public preview without requesting access. For private previews, check the individual extension point’s guide for access requirements.

Each extension point specifies the input Stripe sends, the output the extension must return and the allowed implementation types. The December registry lists scripts for customer balance application, recurring billing item handling and discount calculation. Stripe Workflows custom actions support either scripts or remote functions.

On November 7, 2026, Stripe said release phases and access requirements varied and directed readers to each guide (line 11). On December 29, 2026, Stripe explicitly says public previews require no access request and directs readers to individual guides for private preview requirements (line 11). The November registry listed `billing.prorations` as a script for customizing mid-period subscription prorations (lines 23–27, especially line 24). The December registry omits that row and retains the other four entries with unchanged implementation types (lines 23–26). The omission does not establish that Stripe discontinued the extension point.

Evidence — [[raw/stripe-extensions-extension-points-2026-12-29|Extension points, December 29]] · Lines 9–17 and Available extension points, lines 19–26

## Related

[[stripe]] · [[stripe-apps]]

## Raw Sources

- [[raw/stripe-extensions-extension-points-2026-12-29|December 29, 2026 · Extension points]]

- [[raw/stripe-extensions-extension-points-2026-11-07|Previous November 7 capture for comparison]]

