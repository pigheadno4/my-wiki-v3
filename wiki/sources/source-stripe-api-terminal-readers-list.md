---
title: "Stripe — List all Readers"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-terminal]
canonical_url: "https://docs.stripe.com/api/terminal/readers/list"
raw_files:
  - "stripe-api-terminal-readers-list-2026-12-29.md"
  - "stripe-api-terminal-readers-list-2026-11-07.md"
---

## December 29, 2026 · List all Readers

The December 29, 2026 Stripe Terminal REST reference documents filtering readers by deployment details, device deploy group and five Devkit device types. `GET /v1/terminal/readers` returns a paginated list of Terminal `Reader` objects.

- The optional `deployment_details` object and `device_deploy_group` string filter the reader list. The optional `device_type` filter includes `stripe_s700_devkit`, `stripe_s710_devkit`, `stripe_t600_devkit`, `verifone_ux700_devkit` and `verifone_v660p_devkit`.
- Callers can also filter by location ID, serial number or `online` or `offline` status. `limit` defaults to 10 and accepts 1–100 readers. Use `ending_before` for the previous page and `starting_after` for the next page. The `data` array is empty when no more readers are available.

The November 7, 2026 parameter list began with `device_type` and omitted the five Devkit values (L45–109). December 29 adds `deployment_details` and `device_deploy_group` (L45–51) and the five Devkit values (L95–128). The request example adds a trailing colon to the secret-key argument and changes the `Stripe-Version` header from `2026-10-28.endive` to `2026-12-16.endive` (both captures L11–15). Pagination, location, serial number and status filters, and the return contract remain unchanged (November L111–134, December L130–153). The edits establish documented query options without establishing rollout dates or a minimum API version.

Evidence — [[raw/stripe-api-terminal-readers-list-2026-12-29|List all Readers, December 29]] · Request L9–16, Response L18–43, Parameters L45–149, Returns L151–153

## Related

[[stripe]] · [[stripe-terminal]]

## Raw Sources

- [[raw/stripe-api-terminal-readers-list-2026-12-29|December 29, 2026 · List all Readers]]

- [[raw/stripe-api-terminal-readers-list-2026-11-07|Previous November 7 capture for comparison]]

