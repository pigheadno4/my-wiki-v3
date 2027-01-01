---
title: "Stripe — Create a Claimable Sandbox"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-sandboxes]
canonical_url: "https://docs.stripe.com/api/v2/core/claimable-sandboxes/create"
raw_files:
  - "stripe-api-v2-core-claimable-sandboxes-create-2026-12-29.md"
---

## December 29, 2026 · Create a Claimable Sandbox

`POST /v2/core/claimable_sandboxes` creates a prefilled sandbox and returns an onboarding link for a user to claim it into a new or existing Stripe account. Omitting `channel` selects the published Stripe App version by default.

- The calling account must be an app-managed sandbox associated with a claimable sandbox Stripe App. The request example uses `2026-12-16.endive`. (L12–14, L118)
- Supply `enable_mcp_access`, `onboarding_link_details` and `prefill`. Setting `enable_mcp_access` to `true` returns a Stripe MCP server key. The user can edit prefilled values when claiming the sandbox. (L92–99)
- Choose `testing` for the external test version or `public` for the published version. A missing version for the selected channel causes HTTP 400. Reaching the testing channel’s live mode installation limit blocks further testing-channel provisioning. (L101–108, L119–121)
- Stripe distinguishes the rolling 30-day creation quota (HTTP 400) from channel-specific creation rate limits (HTTP 429). Keep request parameters unchanged on an idempotent retry to avoid HTTP 409. (L122–125)

Evidence — [[raw/stripe-api-v2-core-claimable-sandboxes-create-2026-12-29|Create a Claimable Sandbox, December 29]] · L7–26 for creation and the versioned request example, L29–87 for the example response and separate expiry fields, L90–112 for required parameters, channel selection and return type, L114–125 for account, version, quota, retry and rate errors.

## Related

[[stripe]] · [[stripe-sandboxes]]

## Raw Sources

- [[raw/stripe-api-v2-core-claimable-sandboxes-create-2026-12-29|December 29, 2026 · Create a Claimable Sandbox]]

