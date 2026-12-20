---
title: "November 2026 Terminal Onboarding Link Object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/terminal/onboarding-link/object"
raw_files:
  - "stripe-api-terminal-onboarding-link-object-2026-11-07.md"
tags: [stripe, stripe-terminal, tap-to-pay, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference defines the `terminal.onboarding_link` resource. `link_options` contains fields for the link type. Its `link_type` enum lists `apple_terms_and_conditions`. Nullable `on_behalf_of` identifies the Stripe account for which the link is generated. Pass the `redirect_url` to the onboarding user (raw lines 23–37).

The iPhone example shows Apple’s merchant landing page, `allow_relinking=true`, and a merchant display name. It omits `on_behalf_of`. The fixture does not define defaults for relinking, URL expiration, or whether the user accepted the terms (raw lines 9–21).

## Related Pages

- [[stripe-terminal#Tap to Pay: iPhone vs Android]] — separate platform integration context.
- [[source-stripe-terminal-tap-to-pay#November 2026 Create Terminal Onboarding Link API]] — the Create request and its required inputs.

## Raw Sources

- [[raw/stripe-api-terminal-onboarding-link-object-2026-11-07|Terminal Onboarding Link object, captured 2026-11-07]]
