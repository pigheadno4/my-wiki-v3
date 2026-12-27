---
title: "Stripe — Handle webhook versioning"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/webhooks/versioning"
raw_files:
  - "stripe-webhooks-versioning-2026-11-07.md"
tags: [stripe, webhooks]
---

## Overview

The November 7, 2026 guide described how to upgrade snapshot webhook endpoints by running two API versions in parallel, switching which deliveries the server processes and retaining a rollback option. Thin event notifications were unversioned and required no destination configuration change for an API or SDK upgrade (L9–L13, L42–L66).

## Key takeaways and detail locators

- Stripe used each snapshot endpoint’s API version to structure its payloads. For .NET, Java and Go, the endpoint and SDK API versions had to match for event deserialization (L9–L17).
- The guide identified breaking changes in every version before `2024-09-30.acacia`. From that release onward, monthly updates within a major release required no integration changes. Each twice-yearly major release began with breaking changes that could require code updates (L21–L25).
- Create a second endpoint with the same event subscriptions and URL, adding a URL query parameter to distinguish deliveries. Set `api_version` to the target version. The guide allowed the Dashboard or API for the latest version and specified the API for other versions. Disable the new endpoint after creation (L27–L35).
- Initially, process old-version deliveries as usual. Ignore new-version deliveries and return `200` to prevent retries. Then enable the new endpoint so Stripe sends each event once per version (L38–L45).
- Before switching processing to the new version, match the Stripe library to the new endpoint and address breaking changes in the changelog. Process new-version deliveries and ignore old ones. Stripe recommended temporarily returning `400` for old-version deliveries to preserve automatic retries for rollback (L48–L55).
- If processing fails, revert the code, temporarily disable the new endpoint and process failed events. The guide said Stripe would automatically resend them if the server had returned `400`. Fix the issue, re-enable the new endpoint and resume monitoring (L58–L66).
- After a successful upgrade, disable the old endpoint. Continued `400` responses could disrupt integrations that depend on `200`. Once the old endpoint was disabled, Stripe would no longer redeliver events that had received `400` there (L68–L72).

## Related

- [[stripe]]
- [[stripe-webhooks]]

## Raw Sources

- [[raw/stripe-webhooks-versioning-2026-11-07|webhooks/versioning · 2026-11-07]]
