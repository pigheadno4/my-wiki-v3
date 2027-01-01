---
title: "Stripe — The Claimable Sandbox object"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-sandboxes]
canonical_url: "https://docs.stripe.com/api/v2/core/claimable-sandboxes/object"
raw_files:
  - "stripe-api-v2-core-claimable-sandboxes-object-2026-12-29.md"
---

## December 29, 2026 · The Claimable Sandbox object

Integrations can use `v2.core.claimable_sandbox.status` to distinguish an unclaimed sandbox, a completed claim, expiry and completed onboarding of the live mode owner account. The separate `livemode` flag identifies whether the object exists in live or test mode.

- `claimed_at` is set and the sandbox’s `expires_at` is null when `status` is `claimed` or `live`. `owner_details` is null until the user claims the sandbox.
- `onboarding_link_details` is null for `live` and `expired` sandboxes. An expired sandbox can no longer be claimed. At `live`, the owner account is ready to go live and the claimable sandbox receives no further updates.
- `channel` identifies the Stripe App version preinstalled on the sandbox. `testing` selects the external test version and `public` selects the published version. The user can edit `prefill` values when claiming the sandbox.

Evidence — [[raw/stripe-api-v2-core-claimable-sandboxes-object-2026-12-29|The Claimable Sandbox object, December 29]] · Attributes, L39–52 for identity and app distribution, L54–76 for timestamps, mode and nested fields, L78–91 for lifecycle states. The example at L9–35 shows separate sandbox and onboarding link expiry timestamps.

## Related

[[stripe]] · [[stripe-sandboxes]]

## Raw Sources

- [[raw/stripe-api-v2-core-claimable-sandboxes-object-2026-12-29|December 29, 2026 · The Claimable Sandbox object]]

