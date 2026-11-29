---
title: "Stripe — How API versioning works"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api-versions"
raw_files:
  - "stripe-api-versions-2026-11-07.md"
tags: [stripe, api-versioning, webhooks, sdk, sandboxes, workbench]
---

## Summary

The November 7, 2026 guide names `2026-10-28.endive` as the current API version at capture time. Stripe describes monthly API releases without breaking changes within a named line and twice-yearly major releases that can require integration changes. It expects SDK minor versions with monthly API updates and SDK major versions with major API updates, with occasional SDK breaking changes shipping alongside a monthly API release (raw lines 9–19 and 76–78).

## Request and event versions

The guide describes request-version selection in this order: the request's explicit `Stripe-Version` header, the server-side SDK's pinned version when applicable, or the account default. An organization API key requires the header on every request. The account default is set on the first API request and is visible in Workbench. A sandbox that copies settings inherits the live default at setup, and the guide also documents selecting a default during sandbox creation (raw lines 30–52).

The API version also governs Stripe.js objects and automated Billing operations. The capture says an event retrieved through the API reflects the account default at the time the event occurred. An explicitly versioned webhook endpoint receives events in its own pinned version. Workbench's API versions view shows requests from the preceding week and labels the account default and latest version (raw lines 21–28 and 46–58).

## Compatibility

Stripe treats new resources, optional parameters, response properties, changes in response-property order, new event types, and changes to opaque string formats as compatible. Its guidance calls for tolerating unfamiliar fields and event types and accommodating case-sensitive object IDs up to 255 characters, including possible changes to prefixes (raw lines 60–74).

The [companion API versioning reference](https://docs.stripe.com/api/versioning) provides client-specific documentation. Use the linked CLI and SDK routes for package-version evidence and the [API upgrades guide](https://docs.stripe.com/upgrades.md) for upgrade steps.

## Related Pages

- [[stripe]]
- [[stripe-cli]]
- [[stripe-node-sdk]]
- [[stripe-php-sdk]]
- [[source-stripe-api-v2-overview]]

## Raw Sources

- [[raw/stripe-api-versions-2026-11-07|How API versioning works, captured 2026-11-07]]
