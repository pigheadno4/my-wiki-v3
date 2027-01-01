---
title: "November 2026 Terminal Onboarding Link Object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/terminal/onboarding-link/object"
raw_files:
  - "stripe-api-terminal-onboarding-link-object-2026-12-29.md"
  - "stripe-api-terminal-onboarding-link-object-2026-11-07.md"
tags: [stripe, stripe-terminal, tap-to-pay, api]
---

## December 29, 2026 · The Onboarding Link object

Pass the Stripe Terminal onboarding link’s `redirect_url` to the user. The URL expires 30 minutes after creation, so create a new onboarding link if it expires.

The `terminal.onboarding_link` object lists `apple_terms_and_conditions` as its `link_type`. `link_options` contains type-specific fields, and nullable `on_behalf_of` identifies the Stripe account for which the link is generated.

On November 7, 2026, the reference described the user onboarding redirect without specifying its lifetime (line 37). On December 29, 2026, it retains that purpose and specifies expiry 30 minutes after creation and replacement of expired links (line 37). The iPhone example host changed from `register.apple.com` to `business.apple.com` (line 19 in both captures).

Evidence — [[raw/stripe-api-terminal-onboarding-link-object-2026-12-29|The Onboarding Link object, December 29]] · December 29, 2026, The Onboarding Link object, lines 9–21, and Attributes, lines 25–37.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] reference defines the `terminal.onboarding_link` resource. `link_options` contains fields for the link type. Its `link_type` enum lists `apple_terms_and_conditions`. Nullable `on_behalf_of` identifies the Stripe account for which the link is generated. Pass the `redirect_url` to the onboarding user (raw lines 23–37).

The iPhone example shows Apple’s merchant landing page, `allow_relinking=true`, and a merchant display name. It omits `on_behalf_of`. The fixture does not define defaults for relinking, URL expiration, or whether the user accepted the terms (raw lines 9–21).

## Related Pages

- [[stripe-terminal#Tap to Pay: iPhone vs Android]] — separate platform integration context.
- [[source-stripe-terminal-tap-to-pay#November 2026 Create Terminal Onboarding Link API]] — the Create request and its required inputs.

## Raw Sources

- [[raw/stripe-api-terminal-onboarding-link-object-2026-12-29|December 29, 2026 · The Onboarding Link object]]

- [[raw/stripe-api-terminal-onboarding-link-object-2026-11-07|Terminal Onboarding Link object, captured 2026-11-07]]
