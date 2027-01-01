---
title: "Stripe — Renew a Claimable Sandbox Onboarding Link"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-sandboxes]
canonical_url: "https://docs.stripe.com/api/v2/core/claimable-sandboxes/renew-onboarding-link"
raw_files:
  - "stripe-api-v2-core-claimable-sandboxes-renew-onboarding-link-2026-12-29.md"
---

## December 29, 2026 · Renew a Claimable Sandbox Onboarding Link

Renewing a claimable sandbox’s onboarding link invalidates the existing link. Stripe documents renewal only for sandboxes with status `unclaimed` or `claimed`.

- The platform calls `POST /v2/core/claimable_sandboxes/{id}/renew_onboarding_link`. The example uses the managed app sandbox key and API version `2026-12-16.endive`. (L11–19)
- Omit `onboarding_link_details` to reuse existing details. When updating individual URLs, omitted URL fields retain their values. The operation returns a Claimable Sandbox object with the renewed link shown in `onboarding_link_details.url`. (L32–36, L52–59)
- Other sandbox statuses produce HTTP 400 with `claimable_sandbox_cannot_renew_link`. (L61–65)

Evidence — [[raw/stripe-api-v2-core-claimable-sandboxes-renew-onboarding-link-2026-12-29|Renew a Claimable Sandbox Onboarding Link, December 29]] · L7 for invalidation and eligible states, L9–36 for the example request and renewed URL, L52–65 for parameter retention, return type and status error.

## Related

[[stripe]] · [[stripe-sandboxes]]

## Raw Sources

- [[raw/stripe-api-v2-core-claimable-sandboxes-renew-onboarding-link-2026-12-29|December 29, 2026 · Renew a Claimable Sandbox Onboarding Link]]

