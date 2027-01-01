---
title: "Stripe — How API versioning works"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api-versions"
raw_files:
  - "stripe-api-versions-2026-12-29.md"
  - "stripe-api-enums-2026-11-07.md"
  - "stripe-api-versions-2026-11-07.md"
tags: [stripe, api-versioning, webhooks, sdk, sandboxes, workbench]
---

## December 29, 2026 · How API versioning works

Stripe selects the API version for each request from the explicit `Stripe-Version` header, the server-side SDK’s pinned version or the account default. You can change a sandbox’s default API version independently of the live account’s default.

- Every request using an organization API key requires `Stripe-Version`. Workbench shows the account default and requests from the last week.
- An event retrieved through the API reflects the account default when the event occurred. Stripe delivers events to an explicitly versioned webhook endpoint using that endpoint’s version.

The 2026-11-07 guide named `2026-10-28.endive` and documented sandbox version selection at creation and inheritance when copying settings (lines 11, 42–44). The 2026-12-29 guide named `2026-12-16.endive` and clarified that you can change the sandbox default afterward without changing the live account’s default API version. When no version is chosen, sandboxes that copy settings inherit the live default at setup and blank sandboxes use the latest API version (lines 11, 42).

Evidence — [[raw/stripe-api-versions-2026-12-29|How API versioning works, December 29]] · 2026-12-29 lines 11–19, 30–56 and 58–76 cover release cadence, request selection, sandbox defaults, event versions and compatibility.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The November 7, 2026 guide names `2026-10-28.endive` as the current API version at capture time. Stripe describes monthly API releases without breaking changes within a named line and twice-yearly major releases that can require integration changes. It expects SDK minor versions with monthly API updates and SDK major versions with major API updates, with occasional SDK breaking changes shipping alongside a monthly API release (raw lines 9–19 and 76–78).

- [[source-stripe-api-changelog#Named release families and preview companions]] — Find the exact dated release and its API or Stripe.js change classification in the captured index.

## Request and event versions

The guide describes request-version selection in this order: the request's explicit `Stripe-Version` header, the server-side SDK's pinned version when applicable, or the account default. An organization API key requires the header on every request. The account default is set on the first API request and is visible in Workbench. A sandbox that copies settings inherits the live default at setup, and the guide also documents selecting a default during sandbox creation (raw lines 30–52).

The API version also governs Stripe.js objects and automated Billing operations. The capture says an event retrieved through the API reflects the account default at the time the event occurred. An explicitly versioned webhook endpoint receives events in its own pinned version. Workbench's API versions view shows requests from the preceding week and labels the account default and latest version (raw lines 21–28 and 46–58).

- [[source-stripe-api-events-list]] — v1 Events List and historical snapshot representation.

- [[source-stripe-api-events-object]] — Event object payload and event-specific API version.

- [[source-stripe-api-events-retrieve]] — Retrieval of a dated v1 Event snapshot.

- [[source-stripe-api-events-types]] — Public v1 snapshot trigger taxonomy.

- [[source-stripe-api-events]] — Public v1 snapshot Events API overview and retrieval routes.

- [[raw/stripe-api-webhook-endpoints-2026-11-07]] — v1 Webhook Endpoints management and API version context.

- [[source-stripe-api-webhook-endpoints-create]] — Create a v1 webhook endpoint with its own API version and enabled-event configuration.

- [[source-stripe-api-webhook-endpoints-object#Event version, subscriptions and signing secret]] — The v1 Webhook Endpoint object records the event version and subscriptions.

## Compatibility

Stripe treats new resources, optional parameters, response properties, changes in response-property order, new event types, and changes to opaque string formats as compatible. Its guidance calls for tolerating unfamiliar fields and event types and accommodating case-sensitive object IDs up to 255 characters, including possible changes to prefixes (raw lines 60–74).

The [companion API versioning reference](https://docs.stripe.com/api/versioning) provides client-specific documentation. Use the linked CLI and SDK routes for package-version evidence and the [API upgrades guide](https://docs.stripe.com/upgrades.md) for upgrade steps.

### Open and closed enums

The separate [2026-11-07 Enums API reference](https://docs.stripe.com/api/enums) describes closed enums as fixed and open enums as able to gain values without an API version upgrade. Each enum's reference entry indicates whether it is open (Enums API lines 5–10).

When reading open enum values in responses, include a safe fallback for unrecognized values. When sending a value in a request, use the documented values for that parameter. Request validation still checks the currently supported values for open enums (Enums API lines 12–18). See [[stripe-node-sdk#Versioning Boundary]] for package-specific TypeScript evidence.

## Related Pages

- [[stripe]]
- [[stripe-cli]]
- [[stripe-node-sdk]]
- [[stripe-php-sdk]]
- [[source-stripe-api-v2-overview]]

- [[raw/stripe-apis-2026-11-07]] — General Stripe API navigation and links to dedicated version guidance.

- [[source-stripe-api-versioning]] — API reference guidance for identifying and choosing request versions.

- [[source-stripe-billing-subscriptions-usage-based-legacy-sdk-upgrade]] — Billing subscriptions usage based legacy sdk upgrade.

## Raw Sources

- [[raw/stripe-api-versions-2026-12-29|December 29, 2026 · How API versioning works]]

- [[raw/stripe-api-enums-2026-11-07|2026-11-07 Open and closed enums API reference]]
- [[raw/stripe-api-versions-2026-11-07|How API versioning works, captured 2026-11-07]]
