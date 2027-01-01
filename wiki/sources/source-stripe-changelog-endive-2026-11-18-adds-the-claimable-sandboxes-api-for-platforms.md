---
title: "Stripe — Adds the Claimable Sandboxes API for platforms"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-sandboxes]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-11-18/adds-the-claimable-sandboxes-api-for-platforms"
raw_files:
  - "stripe-changelog-endive-2026-11-18-adds-the-claimable-sandboxes-api-for-platforms-2026-12-29.md"
---

## December 29, 2026 · Adds the Claimable Sandboxes API for platforms

Stripe’s November 18, 2026 release note introduces the API v2 `ClaimableSandbox` resource in `2026-11-18.endive`, enabling app-building platforms to give users preconfigured sandboxes before they sign up for Stripe. Each sandbox includes the platform’s Stripe App and an onboarding link that users can follow to claim the sandbox.

- Set `channel` to `public` for production with a published Stripe App or `testing` for prototyping. The release note does not specify preview status or establish current access.
- Creation returns one-time API key tokens. Retrieval returns sandbox state and includes API key descriptors when requested through `include` with `sandbox_details.api_keys`. Renew the onboarding link after it expires.
- The documented statuses are `unclaimed`, `claimed`, `live` and `expired`. Five events cover creation, claiming, updates, approaching expiry and expiry. The release adds separate creation rate-limit error codes for general and testing use without specifying numerical limits.
- Check the current API version in Workbench. Upgrade the corresponding SDK or send `Stripe-Version: 2026-11-18.endive` without an SDK. Upgrade webhook endpoint versions and test the integration, including Connect if used. The language-specific instructions also direct readers to perform the upgrade in Workbench and allow 72 hours to roll back the API version.

Evidence — [[raw/stripe-changelog-endive-2026-11-18-adds-the-claimable-sandboxes-api-for-platforms-2026-12-29|Adds the Claimable Sandboxes API for platforms, December 29]] · What’s new, lines 9–19. Impact, line 23. Changes, REST API and SDK tables, lines 27–153. Upgrade, REST API and language-specific versions, lines 155–243.

## Related

[[stripe]] · [[stripe-sandboxes]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-11-18-adds-the-claimable-sandboxes-api-for-platforms-2026-12-29|December 29, 2026 · Adds the Claimable Sandboxes API for platforms]]

