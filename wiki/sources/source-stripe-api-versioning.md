---
title: "November 2026 Stripe API Versioning by Client"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/versioning"
raw_files:
  - "stripe-sdks-set-version-2026-11-07.md"
  - "stripe-api-versioning-2026-11-07.md"
tags: [stripe, api-versioning, sdk, webhooks]
date_updated: 2026-12-21
---

## November 2026 · sdks/set-version

The November 7, 2026 guide described how account defaults, server-side SDK release versions and explicit request overrides determined the API version used by different clients. It also explained why targeting a different version could cause failures in strongly typed SDKs.

- The guide said the first API request established the account default, which applied when requests omitted `Stripe-Version`. Sandboxes that copied settings inherited the live account’s default during setup. A default could also be chosen during sandbox creation. Events retrieved through the API retained the structure defined by the account default when the event occurred (lines 9–15).
- Ruby v9+, Python v6+, PHP v11+ and Node.js v12+ defaulted to the API version current at SDK release. Earlier versions used the account default. All four supported global and per-request overrides. Ruby, Python and PHP returned response objects in the overridden version (lines 21–106, 114–135).
- The Ruby and PHP prose identified `Stripe.api_version` and `\Stripe\Stripe::setApiVersion()` as global setters. The accompanying examples configured individual clients and did not establish global scope (lines 27–32, 86–93).
- The guide described Java, Go and .NET as fixed to the API version current at SDK release and said they could not target another version. It also advised against changing versions because responses could mismatch SDK types. Its failure example involved a target API version requiring parameters absent from the SDK types (lines 17, 110–112, 152–160).
- Node.js TypeScript types reflected the release-time API version recorded in `API_VERSION`. The guide recommended a default import and `new Stripe()` with that version. An `apiVersion` override could leave the types out of step with the API (lines 116–148).
- The cURL and CLI examples explicitly selected `2026-10-28.endive` using `Stripe-Version` and `--stripe-version`, respectively. The CLI example did not resolve which version applied without the flag (lines 162–174).
- Before upgrading the account default, the guide recommended reviewing the API changelog and the versions used by existing requests. It linked separately to the SDK versioning and support policy (lines 176–184).

See [[stripe-sdks]].

## Release cadence and client defaults

Stripe dates this release process to `2024-09-30.acacia`, with monthly nonbreaking API updates and twice-yearly major releases that can require code changes. This capture calls `2026-10-28.endive` current. It directs upgrades through Workbench and recommends testing the desired API version before committing to an upgrade (raw lines 7–9, 67).

| Client | Documented request API version and override |
| --- | --- |
| curl | Workbench account default unless overridden by the `Stripe-Version` header. |
| Stripe CLI | Workbench account default unless overridden by the `stripe-version` argument in this reference. See the separate CLI package evidence below for release-specific command behavior. |
| Ruby | Release-time pin from v9; account default on v8 and earlier. Override via `Stripe.api_version` or per request. |
| Python | Release-time pin from v6; account default on v5 and earlier. Override via `stripe.api_version` or per request. |
| PHP | Release-time pin from v11; account default on v10 and earlier. Override via `\Stripe\Stripe::setApiVersion()` or per request. |
| Node.js | Release-time pin from v12; account default on v11 and earlier. Override via the initialization `apiVersion` option or per request. An override may give inaccurate TypeScript types. |
| Java, Go and .NET | Requests use the API version current when the installed SDK version shipped. Change SDK versions to change the pin. |

The November `/api/versioning` client reference describes the Stripe CLI account default and `stripe-version` override (raw line 15). The November [[source-stripe-api-v2-overview#Summary|API v2 overview]] says the CLI automatically includes an API version and that upgrading the CLI changes the request and response API version (Overview raw lines 47–53). Together these captures establish no universal effective CLI default. The separate [[stripe-cli]] route carries release- and command-specific evidence.

For Ruby, Python and PHP, methods on a returned object reuse the same API version when the request specified an override (raw lines 11–24, 28–42, 46, 50–55, 59, 63).

- [[source-stripe-billing-subscriptions-usage-based-legacy-sdk-upgrade]] — November legacy Usage Records SDK guide and its pre-Basil request-version boundary.

- [[source-stripe-building-plugins]] — [Deprecated] Legacy plugins.

- [[source-stripe-api-changelog#Named release families and preview companions]] — The dated release index distinguishes stable and preview release rows, API and Stripe.js categories, and breaking-change labels.

## Separately versioned webhook events

Webhook endpoint creation may specify an event API version. Otherwise, the reference gives the account default. It recommends matching the endpoint version to the client pin for Ruby v9+, Python v6+, PHP v11+, and Java, Go and .NET. The pinned versions are available through `Stripe.api_version`, `stripe.api_version`, `\Stripe\Stripe::getApiVersion()`, `Stripe.API_VERSION`, `stripe.apiversion`, and `StripeConfiguration.ApiVersion`, respectively. The Node.js section states the endpoint/account default rule. The separately scoped v2 thin-event payload is covered in the Core Events source (raw lines 13–17, 26, 35, 44, 48, 57, 61, 65).

- [[raw/stripe-get-started-checklist-go-live-2026-11-07]] — Stripe developer go-live checklist and setup navigation.

## Related Pages

- [[stripe|Stripe]]
- [[source-stripe-api-versions#Request and event versions]]
- [[stripe-cli]] for package-specific CLI evidence.
- [[stripe-node-sdk#Versioning Boundary]]
- [[stripe-php-sdk#Version Boundary]]
- [[stripe-webhook-endpoints#Subscriptions and versions]]
- [[source-stripe-api-v2-core-events#Thin events and follow-up fetches]]

- [[stripe-node-sdk]] — Separate Stripe Node SDK version handling.

- [[stripe-php-sdk]] — Separate Stripe PHP SDK version handling.

## Raw Sources

- [[raw/stripe-sdks-set-version-2026-11-07|sdks/set-version · 2026-11-07]]

- [[raw/stripe-api-versioning-2026-11-07|Stripe API Versioning reference]]
