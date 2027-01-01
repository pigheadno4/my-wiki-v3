---
title: "Stripe — Retrieve a ReserveRelease"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-reserves]
canonical_url: "https://docs.stripe.com/api/reserve/release/retrieve"
raw_files:
  - "stripe-api-reserve-release-retrieve-2026-12-29.md"
  - "stripe-api-reserve-release-retrieve-2026-11-07.md"
---

## December 29, 2026 · Retrieve a ReserveRelease

You can retrieve a `ReserveRelease` on your own account or on one of your connected accounts. Supply the release’s required string `id` to retrieve the `ReserveRelease` object.

The request example uses `GET /v1/reserve/releases/{id}` with `Stripe-Version: 2026-12-16.endive`. The non-live response illustrates an early release with a `reserve_hold` ID and a null `reserve_plan` (lines 11–34).

November 7, 2026 described retrieving a `ReserveRelease` without specifying account scope (line 7). December 29, 2026 explicitly includes your own account and one of your connected accounts (line 7). The curl example adds a trailing colon after the secret key and changes the example API version from `2026-10-28.endive` to `2026-12-16.endive` (both dates, lines 12–14). The required string `id`, returned object and response example remain unchanged (both dates, lines 17–43). The clarification does not establish new permissions or a required version upgrade.

Evidence — [[raw/stripe-api-reserve-release-retrieve-2026-12-29|Retrieve a ReserveRelease, December 29]] · December 29, 2026, line 7, Request lines 9–15, Response lines 17–34, Parameters lines 36–39 and Returns lines 41–43.

## Related

[[stripe]] · [[stripe-reserves]]

## Raw Sources

- [[raw/stripe-api-reserve-release-retrieve-2026-12-29|December 29, 2026 · Retrieve a ReserveRelease]]

- [[raw/stripe-api-reserve-release-retrieve-2026-11-07|Previous November 7 capture for comparison]]

