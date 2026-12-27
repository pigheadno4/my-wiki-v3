---
title: "November 2026 Stripe API Versioning by Client"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/versioning"
raw_files:
  - "stripe-upgrades-2026-11-07.md"
  - "stripe-sdks-set-version-2026-11-07.md"
  - "stripe-api-versioning-2026-11-07.md"
tags: [stripe, api-versioning, sdk, webhooks]
date_updated: 2026-12-26
---

## November 2026 · upgrades

The November 7, 2026 upgrade guide described how to select and test a target API version, adapt request handling, replace snapshot event destinations and migrate webhook endpoints in stages while retaining a rollback option.

- Stripe recommended checking existing request versions in Workbench, reviewing relevant breaking changes in the changelog and updating code to handle changed responses. Developers could test newer API calls with the `Stripe-Version` header in live mode or a sandbox. The guide also covered SDK version constraints and overrides (L13–L23, L25–L178, L180–L184).
- For snapshot events delivered to webhooks, Amazon EventBridge or Azure Event Grid, the destination’s `snapshot_api_version` controlled payload rendering independently of the server-side SDK version. Thin event payloads were unversioned. Developers could set the snapshot version only at creation and had to create and test a replacement before deleting the existing destination. Overlapping active destinations required an idempotent handler because both received subscribed events (L186–L190).
- Webhook migration required verifying incoming signatures and allowing traffic from Stripe’s public IP addresses. Developers were to create a replacement with the original event subscriptions and URL, adding a query parameter to distinguish deliveries. The endpoint’s `api_version` set the target version. The Dashboard or API could create an endpoint for the latest version, while other versions required the API. The guide instructed developers to disable the replacement immediately after creation (L192–L204).
- Before enabling the replacement, developers were to use the URL query parameter to process old-version deliveries normally and ignore new-version deliveries with a `200` response to prevent retries. Once both endpoints were enabled, each event arrived twice, once in each version (L207–L214).
- At cutover, the handler was to process new-version deliveries and ignore old-version deliveries. Stripe recommended returning `400` for the old deliveries so automatic retries would support a rollback (L217–L222).
- If monitoring showed incorrect processing, Stripe advised reverting the code, temporarily disabling the new endpoint and processing failed events. Automatic resending depended on having returned `400` in the preceding step. Developers were then to fix the issue, re-enable the new endpoint and resume monitoring (L225–L235).
- After a successful upgrade, leaving the old endpoint enabled could disrupt integrations expecting `200` because the server continued returning `400`. Disabling the old endpoint stopped redelivery of events that had returned `400` (L237–L241).
- The guide recommended sandbox testing and linked to product-specific checks for Billing subscription simulations, Invoicing notifications and failures, Connect account verification, Terminal reader updates and PaymentIntent payment simulations (L244–L254).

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

- [[raw/stripe-upgrades-2026-11-07|upgrades · 2026-11-07]]

- [[raw/stripe-sdks-set-version-2026-11-07|sdks/set-version · 2026-11-07]]

- [[raw/stripe-api-versioning-2026-11-07|Stripe API Versioning reference]]
