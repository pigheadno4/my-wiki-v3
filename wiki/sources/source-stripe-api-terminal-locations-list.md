---
title: "Stripe — List all Locations"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-terminal]
canonical_url: "https://docs.stripe.com/api/terminal/locations/list"
raw_files:
  - "stripe-api-terminal-locations-list-2026-12-29.md"
  - "stripe-api-terminal-locations-list-2026-11-07.md"
---

## December 29, 2026 · List all Locations

API callers can filter Stripe Terminal Locations by supplying a DeviceDeployGroup ID in the optional `device_deploy_group` parameter of `GET /v1/terminal/locations`. The response contains a page of Location objects in `data`.

Use `ending_before` with an object ID for the previous page or `starting_after` for the next page. The optional `limit` ranges from 1 to 100 Locations and defaults to 10. The `data` array contains up to `limit` Locations and is empty when no more are available.

On November 7, 2026, the parameter list documented only `ending_before`, `limit` and `starting_after` (lines 45–54). On December 29, 2026, it added the optional string `device_deploy_group` to filter Locations by DeviceDeployGroup ID (lines 45–57). Pagination and return semantics stayed the same (November lines 47–58, December lines 50–61). The curl example added a trailing colon after the secret key and changed `Stripe-Version` from `2026-10-28.endive` to `2026-12-16.endive` (both captures, lines 12–15). These edits establish neither a minimum version for the filter nor its rollout date.

Evidence — [[raw/stripe-api-terminal-locations-list-2026-12-29|List all Locations, December 29]] · December 29, 2026, Request lines 9–15, Response lines 18–43, Parameters lines 45–57 and Returns lines 59–61.

## Related

[[stripe]] · [[stripe-terminal]]

## Raw Sources

- [[raw/stripe-api-terminal-locations-list-2026-12-29|December 29, 2026 · List all Locations]]

- [[raw/stripe-api-terminal-locations-list-2026-11-07|Previous November 7 capture for comparison]]

