---
title: "November 2026 Stripe API Versioning by Client"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/versioning"
raw_files:
  - "stripe-upgrades-2026-12-29.md"
  - "stripe-sdks-set-version-2026-12-29.md"
  - "stripe-api-versioning-2026-12-29.md"
  - "stripe-upgrades-2026-11-07.md"
  - "stripe-sdks-set-version-2026-11-07.md"
  - "stripe-api-versioning-2026-11-07.md"
tags: [stripe, api-versioning, sdk, webhooks]
---

## December 29, 2026 · Upgrade your integration

Stripe recommends migrating snapshot destinations to thin events during an API upgrade unless the integration needs event-time object state or changed fields without another API call. Existing thin destinations need no version upgrade, but API fetches still follow normal versioning and return the related object’s latest state.

- Check request versions in Workbench, select a target from the changelog and adapt response handling. Developers can test API calls with `Stripe-Version` in live mode or a sandbox. Java, Go and .NET use fixed release-time versions. Incompatible SDK types can cause request failures (lines 13–23, 111–115, 153–163, 179–183).
- With no destinations, create thin destinations directly. Before migrating snapshots, verify a thin equivalent for every event type. Obtain code access, destination creation permission, monitoring and sandbox access. Use a restricted key with destination `Write` and relevant resource `Read` access. Verify signatures, accept requests only from Stripe IP addresses and complete the whole migration in a sandbox before live mode (lines 187–209).
- Deploy a separate route that initially verifies signatures and returns `200`. Create a disabled thin destination with corresponding `v1.` subscriptions. Store its signing secret separately and deploy it before enabling delivery. Run both destinations in parallel. For at least 24–48 hours, fetch and log proposed actions without thin-handler writes. Compare behavior, signatures, latency and errors and resolve discrepancies before cutover (lines 211–213, 277–342, 458–469).
- Enable thin writes only after clean shadow testing. Limit overlapping writes to a few hours or at most a day. Share a processed-event store using the snapshot ID and the complete thin event’s `snapshot_event` when present, otherwise its own `id`. Save the key before processing and delete it before returning an error on failure so retries can run. If problems appear, disable thin writes (lines 471–527).
- Once thin processing is reliable, disable the snapshot destination. Retain its handler through one successful full cycle of the slowest event. If stable, delete the destination, remove the handler and signing secret and update runbooks (lines 529–548).
- For retained snapshots, `snapshot_api_version` is independent of the SDK and set only at creation. Test a replacement before deleting the original and handle overlapping deliveries idempotently. For snapshot webhook version changes, verify signatures, allow Stripe IPs and create a disabled replacement with matching subscriptions, a distinguishing URL query parameter and target `api_version`. Versions other than the latest require the API. Initially process old deliveries and acknowledge ignored new ones with `200`, then enable the replacement. At cutover process new deliveries and consider `400` for ignored old ones to support rollback. If processing fails, revert code, temporarily disable the replacement, process failed events, fix and re-enable. After success disable the old endpoint to stop `400` responses and redelivery of those events (lines 550–605).

> [!warning] Contradiction
> The PHP instructions describe a global override but pass `stripe_version` to one `\Stripe\StripeClient` constructor. The example does not establish that other clients inherit it (lines 85–109).

On November 7, 2026, Stripe described unversioned thin payloads and explained how to replace snapshot destinations and stage webhook version changes (lines 186–241). On December 29, 2026, Stripe recommended thin events, specified when to retain snapshots and added sandbox-first migration, shadow testing, shared deduplication and staged retirement (lines 185–548). The snapshot replacement and rollback procedure remains, with a new Dashboard option to deselect `Activate destination` at creation (lines 550–605). November’s Ruby and PHP prose named global setters despite client examples. December scopes Ruby to a client or request, adds an empty parameters argument before Ruby request options and names the PHP constructor option while retaining the global label. TypeScript now loads `STRIPE_SECRET_KEY` in place of a publishable-key placeholder. Examples moved from `2026-10-28.endive` to `2026-12-16.endive` (November lines 25–54, 84–110, 141–151, 166–178, December lines 25–53, 83–109, 140–151, 165–177). These edits establish neither removal of older setters nor a new account default or mandatory snapshot shutdown.

Evidence — [[raw/stripe-upgrades-2026-12-29|Upgrade your integration, December 29]] · December 29, 2026 lines 13–183 cover target selection, SDK constraints and response changes. Lines 185–209 cover destination choice and prerequisites, 211–338 route setup and activation, 340–469 shadow testing, 471–548 cutover and retirement, 550–605 retained snapshots and webhook rollback, and 608–618 product-specific sandbox tests.

## December 29, 2026 · Set a Stripe API version

Developers can change a sandbox’s default API version after creation without changing the live account’s default. The December 29, 2026 guide also explains how to select request versions within the limits of each server-side SDK.

- Without an explicit choice, a sandbox that copies settings inherits the live default during setup and a blank sandbox uses the latest API version. The first API request establishes the ordinary account default. Requests without `Stripe-Version` use that default. Retrieved events retain the structure determined by the account default when they occurred (lines 9–13).
- Ruby v9+, Python v6+, PHP v11+ and Node.js v12+ default to the API version current at SDK release. Earlier releases use the account default. All four document per-request overrides. Ruby uses `stripe_version` on `StripeClient`, Python uses `stripe.api_version` globally and Node.js uses `apiVersion` at initialization. Ruby, Python and PHP return response objects in the overridden version (lines 19–103, 111–132).
- Java, Go and .NET use a fixed release-time version. Incompatible types can cause request failures. Node.js TypeScript types reflect the release-time version in `API_VERSION`. The TypeScript example loads the secret key from `STRIPE_SECRET_KEY` (lines 15, 105–109, 134–157).
- Before upgrading the account default, review the changelog and the versions used by existing requests (lines 173–175).

> [!warning] Contradiction
> The PHP guide calls the override global but passes `stripe_version` to an individual `\Stripe\StripeClient` constructor. The example does not establish that other clients inherit the setting (lines 79–103).

November 7, 2026 described choosing a sandbox version at creation and inheriting the live default when copying settings (lines 11–13). December 29, 2026 explicitly allows independent changes afterward and specifies both fallback versions when no choice is made (line 11). November’s Ruby and PHP prose named global setters while the examples constructed clients (lines 23–50, 82–106). December scopes Ruby to a client or request and places the Ruby request override after an empty parameters argument. PHP now names the constructor option but retains the global label (lines 21–47, 79–103). The TypeScript example moved from a publishable-key placeholder to a secret key loaded from the environment. Example versions moved from `2026-10-28.endive` to `2026-12-16.endive` (November lines 141–147, 162–174, December lines 138–144, 159–171). These edits do not establish a rollout, removal of older setters or an automatic account upgrade.

Evidence — [[raw/stripe-sdks-set-version-2026-12-29|Set a Stripe API version, December 29]] · December 29, 2026 lines 9–15 cover defaults and retrieved events. Lines 19–103 cover Ruby, Python and PHP. Lines 105–157 cover Java, Node.js, TypeScript, Go and .NET. Lines 159–175 cover cURL, Stripe CLI and upgrade checks.

## December 29, 2026 · Versioning

Stripe’s request API version depends on the client, its release and any supported override. Webhook events use the version selected at endpoint creation or otherwise the account default.

- Monthly API releases are nonbreaking under the process introduced with `2024-09-30.acacia`. Twice-yearly major releases begin with breaking changes and can require integration changes. Test the target version before upgrading in Workbench.
- For Go, read `stripe.APIVersion` and create the webhook endpoint with that version. Changing the request client does not select the endpoint version.

November 7, 2026 identified `2026-10-28.endive` as current and named the `stripe.apiversion` property for finding the Go SDK pin (lines 9, 61). December 29, 2026 identified `2026-12-16.endive` as current and named the `stripe.APIVersion` constant (lines 9, 61). Both retained the Go release-time request pin and endpoint matching guidance (lines 59–61). The captures do not establish an SDK change or account upgrade.

Evidence — [[raw/stripe-api-versioning-2026-12-29|Versioning, December 29]] · Lines 7–17 cover releases, curl and CLI defaults. Lines 19–57 cover Ruby, Python, PHP, Java and Node.js. Lines 59–67 cover Go, .NET and upgrade testing.

Related — [[stripe]] · [[stripe-api-operations]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-upgrades-2026-12-29|December 29, 2026 · Upgrade your integration]]

- [[raw/stripe-sdks-set-version-2026-12-29|December 29, 2026 · Set a Stripe API version]]

- [[raw/stripe-api-versioning-2026-12-29|December 29, 2026 · Versioning]]

- [[raw/stripe-upgrades-2026-11-07|upgrades · 2026-11-07]]

- [[raw/stripe-sdks-set-version-2026-11-07|sdks/set-version · 2026-11-07]]

- [[raw/stripe-api-versioning-2026-11-07|Stripe API Versioning reference]]
