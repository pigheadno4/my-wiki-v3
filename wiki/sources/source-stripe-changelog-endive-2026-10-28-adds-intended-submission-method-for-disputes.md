---
title: "Stripe — Adds the ability to specify the intended submission method for Disputes"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-disputes]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/adds-intended-submission-method-for-disputes"
raw_files:
  - "stripe-changelog-endive-2026-10-28-adds-intended-submission-method-for-disputes-2026-12-29.md"
---

## December 29, 2026 · Adds the ability to specify the intended submission method for Disputes

Stripe’s `2026-10-28.endive` release adds `intended_submission_method` to the `Dispute` object and the dispute update operation. For accounts with Smart Disputes access, you can choose who submits the response for each dispute and when manual submission applies.

- With `manual`, you submit evidence yourself and Smart Disputes does not respond.
- With `prefer_manual`, you submit evidence manually if you provide it. Otherwise, Smart Disputes responds.
- With `prefer_smart_disputes`, Smart Disputes submits the response if it detects Stripe evidence. Otherwise, you submit evidence manually.
- With `smart_disputes`, Smart Disputes submits the response if it detects Stripe evidence. You do not submit evidence manually.
- Without Smart Disputes access, the property is `null`.
- To upgrade, check your API version in Workbench. Use the corresponding SDK or send `Stripe-Version: 2026-10-28.endive` on direct API requests. Upgrade webhook endpoint versions and test your integration, including Connect if applicable. The SDK instructions allow 72 hours to roll back the Workbench version upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-adds-intended-submission-method-for-disputes-2026-12-29|Adds the ability to specify the intended submission method for Disputes, December 29]] · What’s new, lines 9–18. Changes, lines 24–72. Upgrade, lines 74–162.

## Related

[[stripe]] · [[stripe-disputes]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-adds-intended-submission-method-for-disputes-2026-12-29|December 29, 2026 · Adds the ability to specify the intended submission method for Disputes]]

