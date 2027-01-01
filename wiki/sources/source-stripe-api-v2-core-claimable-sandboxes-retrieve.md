---
title: "Stripe — Retrieve a Claimable Sandbox"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-sandboxes]
canonical_url: "https://docs.stripe.com/api/v2/core/claimable-sandboxes/retrieve"
raw_files:
  - "stripe-api-v2-core-claimable-sandboxes-retrieve-2026-12-29.md"
---

## December 29, 2026 · Retrieve a Claimable Sandbox

A platform can retrieve a previously created claimable sandbox by ID and optionally request `sandbox_details.api_keys`. Exposing that field does not establish that plaintext tokens can be recovered.

- Use `GET /v2/core/claimable_sandboxes/{id}` with the ID returned at creation. The example uses the managed app sandbox key for bearer authentication and API version `2026-12-16.endive`.
- Add `sandbox_details.api_keys` to the optional `include` array to expose the field. The example omits `include` and shows `api_keys` as `null`. Preserve plaintext tokens at creation rather than relying on retrieval for recovery.
- Stripe documents HTTP `404` with `not_found` when the resource cannot be found.

Evidence — [[raw/stripe-api-v2-core-claimable-sandboxes-retrieve-2026-12-29|Retrieve a Claimable Sandbox, December 29]] · L7 for the creation ID, Request L9–15 for authentication and version, Response L17–45 for the example object, Parameters L47–53 for key inclusion, Returns and Error Codes L55–63 for the result and missing resource.

## Related

[[stripe]] · [[stripe-sandboxes]]

## Raw Sources

- [[raw/stripe-api-v2-core-claimable-sandboxes-retrieve-2026-12-29|December 29, 2026 · Retrieve a Claimable Sandbox]]

