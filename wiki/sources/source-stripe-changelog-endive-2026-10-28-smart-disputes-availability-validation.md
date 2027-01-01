---
title: "Stripe — Adds validation for Smart Disputes availability when submitting a dispute"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-disputes]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/smart-disputes-availability-validation"
raw_files:
  - "stripe-changelog-endive-2026-10-28-smart-disputes-availability-validation-2026-12-29.md"
---

## December 29, 2026 · Adds validation for Smart Disputes availability when submitting a dispute

Stripe API version `2026-10-28.endive` checks Smart Disputes availability when an integration updates a dispute with `submit=true` and `intended_submission_method` set to `smart_disputes`, whether selected in that request or saved earlier. If Smart Disputes is unavailable for the dispute, the API returns HTTP 400 with `smart_disputes_not_available`.

The check includes evidence in the submission request. If validation fails, Stripe saves neither that evidence nor any requested change to the intended submission method. With `submit=false` or `submit` omitted, an integration can save `smart_disputes` as its intended method without triggering this check.

Handle `smart_disputes_not_available` explicitly. To adopt the release, upgrade to the corresponding SDK version or send `Stripe-Version: 2026-10-28.endive` on direct API requests. Upgrade webhook endpoint versions and test the integration, including Connect if applicable.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-smart-disputes-availability-validation-2026-12-29|Adds validation for Smart Disputes availability when submitting a dispute, December 29]] · What’s new, lines 9–13. Impact, line 17. Changes, lines 19–61. Upgrade, lines 63–151.

## Related

[[stripe]] · [[stripe-disputes]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-smart-disputes-availability-validation-2026-12-29|December 29, 2026 · Adds validation for Smart Disputes availability when submitting a dispute]]

