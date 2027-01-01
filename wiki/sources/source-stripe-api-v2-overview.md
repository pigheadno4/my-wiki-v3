---
title: "Stripe — API v2 overview"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api-v2-overview"
raw_files:
  - "stripe-api-v2-overview-2026-12-29.md"
  - "stripe-changelog-clover-2026-01-28-openapi-with-v2-apis-2026-11-07.md"
  - "stripe-changelog-basil-2025-03-31-remove-page-event-destinations-2026-11-07.md"
  - "stripe-api-v2-overview-2026-11-07.md"
tags: [stripe, api-v2, api-versioning, pagination, idempotency, thin-events]
---

## December 29, 2026 · API v2 overview

Integrators can combine `/v1` and `/v2` endpoints, but must use JSON and include `Stripe-Version` for `/v2` requests. The December guide clarifies when Stripe saves a v1 response for replay and confirms that some v1 resources also support thin events.

- Server SDKs and the CLI supply an API version automatically. For direct calls, include the namespace in the URL and explicitly index query arrays even for one value. Keep list filters fixed after the first request.
- For v2 `POST` and `DELETE` replays, reuse the same key for the same API and account or sandbox within 30 days. Stripe skips new changes after success and returns an updated response, retries failed work after full or partial failure, or returns an error if replay can no longer succeed.

> [!warning] Contradiction
> The overview’s `2025-12-15.clover` Accounts example still says `merchant` or `customer` (lines 117–125). The earlier November 7 Accounts List reference described a match on all supplied configurations (lines 60–61). Its `2026-10-28.endive` example used only one configuration, leaving the multi-value rule and any version difference unresolved.

On November 7, 2026, the v1 comparison said Stripe always returned the first saved response, and Limitations restricted thin events to v2 despite the table allowing some v1 events (lines 22, 25, 177, 215). On December 29, 2026, the guide specifies that v1 saves responses only once execution starts, rejects changed parameters under the same key, and consistently includes some v1 resources in thin-event coverage (lines 20–21, 175, 213). The revised curl examples use `--data-urlencode` while retaining explicit array indexes (November lines 116–148, December lines 106–146).

Evidence — [[raw/stripe-api-v2-overview-2026-12-29|API v2 overview, December 29]] · December 29, 2026, lines 29–43, 81–90, 104–146, 148–176 and 210–214.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

Stripe's November 7, 2026 API overview describes distinct `/v1` and `/v2` endpoint namespaces that can coexist in one integration. The guide describes form-encoded v1 requests versus JSON v2 requests and JSON responses in both. It directs integrations to use the namespace in direct URL paths and include `Stripe-Version` in every v2 request. The guide says server SDKs and the CLI include an API version automatically. Its Java, curl and CLI examples are illustrative. Use the SDK links below for package-specific behavior (raw lines 9–19 and 37–89).

- [[source-stripe-api-versioning#Release cadence and client defaults]] — The separate November Versioning reference describes the Workbench account default and a CLI version override (Versioning raw line 15). This v2 overview describes an automatically included version and changes on CLI upgrade (overview raw lines 47–53). The captures leave precedence for a specific CLI request unresolved.

### January 2026 Clover unified OpenAPI artifacts

The January 28, 2026 Clover changelog announces unified OpenAPI artifacts in `stripe/openapi` that cover both v1 and v2 endpoints and events in each file. The repository’s `/latest/` directory provides generally available public specs (`openapi.spec3.*`) and SDK specs (`openapi.sdk.spec3.*`). The `/preview/` directory provides the public preview as SDK specs only (`openapi.sdk.spec3.*`). Both directories provide JSON and YAML. The SDK specs include extra OpenAPI extensions Stripe uses internally.

The changelog says Stripe continues updating v1-only artifacts under `/openapi/` with each new API version. Third-party SDK and custom client generators can consume the new unified files. This announcement supplies directory and artifact selection guidance and leaves the repository revision and generated-client compatibility unspecified.

See [[stripe-index#Stripe API changelog navigation|Stripe API changelog navigation]] for release history.

## Lists and response shaping

For v2 lists, use `page` tokens and follow `previous_page_url` or `next_page_url`, each null at its respective boundary. Keep the original filters for subsequent pages. The guide says SDKs handle auto-pagination. It describes v2 lists as eventually consistent by default, versus the immediately consistent top-level v1 lists and some eventually consistent v1 sublists (raw lines 28–31 and 91–110).

- [[source-stripe-api-v2-overview#March 2025 Basil v2 Events and Event Destinations pagination]] — Historical March Basil exception for the two named v2 List endpoints.

For direct GET query arrays, specify explicit indexes even for one element. The examples show `applied_configurations[0]`, `include[0]`, and nested `usage_status[payments][0]`. The API v2 column points to the `include` parameter on supported endpoints. It says v2 lacks `expand`. For metadata removal, the overview documents `null` in v2 and an empty string in v1 (raw lines 32–35 and 114–148). See [[source-stripe-api-includable-response-values]] for the endpoint-specific rules.

> [!warning] Contradiction
> The API v2 overview describes the multiple-configuration example as merchant or customer (`2025-12-15.clover`, overview raw lines 126–132). The List parameter description requires all supplied configurations (List raw lines 60–61). Its `2026-10-28.endive` fixture uses only customer (List raw lines 12–16). The two captures leave multiple-value behavior and the role of the API version unresolved. See [[source-stripe-api-v2-core-accounts-list#Configuration and closure filters]].

- [[source-stripe-api-pagination]] — Stripe v1 List pagination and the separate Search pagination shape.

- [[source-stripe-api-v2-core-accounts-object]] — Accounts v2 object and fields requiring explicitly requested response values.

- [[source-stripe-api-v2-money-management-inbound-transfers-list]] — Money Management v2 Inbound Transfers List and its own filters and continuation token.

- [[source-stripe-api-v2-money-management-received-credits-list]] — Money Management v2 Received Credits List and its operation-specific continuation and filters.

- [[raw/stripe-changelog-2012-02-23-fields-null-values-included-api-responses-2026-11-07]] — 2012-02-23 historical Stripe API change. Fields with null values are now included in API responses.

- [[source-stripe-data-api-schemas#November 2026 Data API schema discovery]] — Data API schemas, table discovery and version-specific response form.

- [[source-stripe-custom-objects-records#November 2026 Stripe custom object records]] — The separate Custom Objects Records preview documents its record-list continuation.

### March 2025 Basil v2 Events and Event Destinations pagination

The March 31 release pins `Stripe-Version: 2025-03-31.basil` and removes the `page` token parameter from `v2_list_events` and `v2_list_event_destinations`. The migration uses SDK auto-pagination or manually fetches the prior response’s `next_page_url` or `previous_page_url`. The historical removal is specific to these two endpoints. Python, Java, Node.js and .NET list corresponding binding removals. Ruby, PHP and Go are marked unaffected (changelog raw lines 9–21, 23–57 and 61–68).

> [!warning] Version-specific documentation
> The November 7, 2026 [[source-stripe-api-v2-core-events-list#List and filter events|Events List]] and [[source-stripe-api-v2-core-event-destinations-list#List destinations and request webhook URLs|Event Destinations List]] references both list an optional `page` parameter and the two pagination URLs. Their `2026-10-28.endive` request examples omit `page` (Events raw lines 9–16, 76–77 and 89–93, Event Destinations raw lines 9–16, 69–70 and 79–83). The captures leave the exact version boundary and later runtime acceptance unresolved.

See [[source-stripe-api-changelog#Named release families and preview companions|Basil release navigation]].

## Idempotent replay

API v2 accepts idempotency keys on `POST` and `DELETE`. A replay uses the same key and API, is in the scope of the same account or sandbox, and occurs within 30 days. After prior success, Stripe makes no new changes and returns an updated response. After prior error or partial error, it tries the failed work again. If replay can no longer succeed, Stripe returns an error. The guide says Stripe generates a UUID if the key is omitted and that supplying one has no effect on `GET`. The v1 comparison describes `POST` replays within 24 hours and the saved first response, including an error (raw lines 150–178).

- [[source-stripe-custom-objects-records#November 2026 Stripe custom object records]] — The November 2026 preview excludes idempotency keys for custom record Create and describes a possible single SDK retry after certain closed-connection errors.

- [[raw/stripe-cli-post-2026-11-07]] — Exact website HTTP POST command, request fields and mode controls.

- [[source-stripe-cli-resources-http-commands#November 2026 Stripe CLI resource and HTTP commands]] — Dated Stripe website reference for HTTP, resources and fixtures.

- [[source-stripe-api-idempotent-requests#November 2026 Stripe advanced HTTP error handling]] — Dated retry, idempotency and low-level HTTP failure guidance.

## Events, testing, and logs

The guide consistently describes v2 events as thin. Its namespace comparison also says some v1 APIs emit thin events, while the Limitations paragraph says Stripe only generates thin events using v2 endpoints and resources. The capture gives conflicting statements about v1 coverage (raw lines 25–27 and 214–215). Use Sandboxes for testing. The guide says legacy test mode does not support every v2 API and v2 request logs are visible in Workbench (raw lines 212–216).

- [[source-stripe-api-v2-core-events-event-types#Thin events for v1 and v2 resources]] — The separate November thin-event catalog lists both v1 and v2 resources. It describes unversioned payloads and fetching the versioned event or current resource state. The API v2 overview gives conflicting statements about v1 thin-event scope.

- [[source-stripe-api-v2-core-events-object]] — The separate Core v2 Event object and its response fields.

- [[source-stripe-api-v2-core-event-destinations-create]] — Create a v2 Event Destination with its documented payload and delivery settings.

- [[source-stripe-api-v2-core-event-destinations#Destination transports and payloads]] — Core API v2 Event Destination family and its separate delivery transports and payload modes.

- [[source-stripe-api-changelog#April 2026 preview Workflows API invocation]] — 2026-04-22.preview reference. Dated programmatic workflow invocation and exact preview scope.

## Related Pages

- [[stripe]]
- [[source-stripe-api-tour]]
- [[stripe-cli]]
- [[stripe-node-sdk]]
- [[stripe-php-sdk]]

- [[source-stripe-api-expanding-objects]] — Separately scoped v1 response expansion.

## Raw Sources

- [[raw/stripe-api-v2-overview-2026-12-29|December 29, 2026 · API v2 overview]]

- [[raw/stripe-changelog-clover-2026-01-28-openapi-with-v2-apis-2026-11-07|January 2026 Clover unified Stripe OpenAPI artifacts changelog]]
- [[raw/stripe-changelog-basil-2025-03-31-remove-page-event-destinations-2026-11-07|March 31, 2025 Basil v2 Events and Event Destinations pagination changelog]]
- [[raw/stripe-api-v2-overview-2026-11-07|Stripe API v2 overview, captured 2026-11-07]]
