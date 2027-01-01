---
title: "Stripe Node.js SDK (stripe-node)"
type: concept
category: technology
tags: [stripe, node-js, sdk, payment-intents, webhooks, pagination, error-handling, typescript, idempotency]
---

## Historical v22 Definition

The official Stripe Node.js library (`stripe` npm package) wraps the Stripe REST API for server-side JavaScript. The latest ingested release is `stripe@22.6.2` at SHA `d9d092737b4a891f0beaf47c26c222972a4c7b0f`, pinning Stripe API `2026-08-26.dahlia` and OpenAPI marker `v2442`. Earlier `22.1.1`, `22.4.0`, `22.5.0` and `22.6.0` knowledge remains version-qualified in the cumulative source. It supports Node.js 18+ and exports builds for Node, browser/worker, Bun, Deno, and workerd environments, plus an opt-in `extensibility` export condition introduced in 22.5.0. Collected but uningested versions are not this page's knowledge baseline.

**Install**: `npm install stripe`

## Version 23.0.0 Full Baseline

The latest ingested baseline is now `stripe@23.0.0`, SHA `fe645f63d645011aca38dff9e245c1cf7b9ae60e`, API `2026-09-30.endive`, OpenAPI `v2526`, with Node.js **20+** and optional `@types/node >=20`. The definition and sections explicitly labeled 22.x below remain historical evidence, not v23 defaults.

- Selected request-side `payment_method_types` fields disappear from Checkout Session create, PaymentIntent create/update/confirm and SetupIntent create/update. Response fields and Payment Links/Invoice/Subscription payment settings are not globally removed. Checkout's new `allowed_payment_method_types` filters dynamically eligible methods, rather than guaranteeing the old static-list semantics.
- `withStripeContext(context)` constructs a new client with resources/request sender bound to it, preserving configuration, telemetry metrics and emitter but deliberately not inheriting `stripeAccount`. The exact-SHA notification-handler supplement uses this method for callback clients, addressing the v22 shallow-copy binding issue at source level. No executed routing test is claimed.
- Low-level `signature.verifyHeader/Async` now default to a 300-second age limit. Explicit zero skips age checking in those helpers and `webhooks.constructEvent/Async`, not HMAC verification. **Thin** `parseEventNotification/Async` still uses `tolerance || DEFAULT_TOLERANCE`, so zero remains 300 there. The handler uses the sync thin parser.
- Client-level `constructEventWithoutVerification` and the `ErrorType` namespace are removed; `webhooks.constructEventWithoutVerification` and `Stripe.errors` remain. `V2List<T>` drops `object`, `has_more` and `url`; V1 lists remain distinct.
- Incomplete JSON response bodies now produce `StripeConnectionError` for all body-read errors; invalid complete JSON remains `StripeAPIError`. Body-read failure does not enter a new SDK retry loop. Node sends `write/end` without waiting for `connect`, fixing interceptor compatibility.
- `subscriptions.pause()` and typed pause schedules, item-level trials and object-shaped update/resume billing anchors expand Billing contracts. PayPay/SeQura and BLIK off-session mandate types are declaration evidence, not merchant availability.

> [!warning] Contradiction
> The 23.0.0 source still documents a retry default of one in README/config comments while the base/Node platform returns two (extensibility returns zero). Explicitly configure retries. Its subscription status comment still says pause can only follow a trial without a payment method, despite the new explicit pause endpoint. Keep both conflicts version-qualified; neither stale comment overrides implementation. See [[source-github-stripe-node]] and [[stripe-subscriptions]].

Source: [[source-github-stripe-node]] and [[changelog-github-stripe-node]]. Full ingest used the expressly approved focused-reading exception; no SDK build, upstream tests or payment execution.

## Version 23.0.1

The verified event notification handler awaits signature checking, so async crypto providers are supported. Blank ASCII-whitespace signing secrets are rejected rather than used as HMAC keys. V2 Search uses POST with a preserved request body across pages; Fetch disposes discarded retry responses and exposes HTTP status on successful JSON responses. The 23.0.0 API pin stays in place. See [[source-github-stripe-node]] and [[changelog-github-stripe-node]].

## Version 23.1.0

The October Endive API pin changes by default. Generated Checkout declarations add `hi-IN` and a limited PaymentIntent update payload for active Elements Sessions. Card credential-usage types and typed V2 error mappings expand. The comparison shows the notification handler change is confined to its known-event table. See [[source-github-stripe-node]] and [[changelog-github-stripe-node]].

## Version 23.2.0

Parsed notification `fetchEvent()` and `fetchRelatedObject()` now use the event-context client rather than the original client's request sender, avoiding inherited `stripeAccount` on these paths. Webhook mismatch diagnostics can distinguish a wrong signing secret or changed body when supported metadata is present; verification still applies. Multipart file requests omit undefined values, serialize null as empty text, and serialize dates as Unix seconds. See [[source-github-stripe-node]] and [[changelog-github-stripe-node]].

## SDK Initialization

```js
import Stripe from 'stripe';
const stripe = new Stripe('sk_...', { apiVersion: '2024-06-20' });
```

Key options: `apiVersion`, `maxNetworkRetries`, `timeout` (default 80,000ms), `telemetry`, `emitEventBodies`, `httpClient`, `stripeAccount`, and `stripeContext`.

> [!warning] Version-specific retry default
> In `stripe@22.4.0`, the README documents `maxNetworkRetries: 1`, but the retained constructor source passes `2` as the fallback to `validateInteger`. Treat the effective default as an evidence conflict and set `maxNetworkRetries` explicitly for deterministic behavior.

In 22.5.0 the shared core obtains the fallback from the platform: `2` on the base/Node platform, `0` on the new extensibility platform. The unchanged README still documents one retry; this does not resolve the historical conflict. Source: [[source-github-stripe-node]].

⚠️ Initialize outside request handlers — don't recreate per request.

## Resource Pattern

Resources are nested namespaces mirroring the API: `stripe.paymentIntents`, `stripe.checkout.sessions`, `stripe.issuing.cards`, `stripe.billing.invoicing`. Each resource inherits from `StripeResource` and delegates to `RequestSender`.

## Error Handling

The SDK maps API and transport failures to typed classes extending `StripeError`. Common classes include:

| Class | When |
| --- | --- |
| `StripeCardError` | Card declined |
| `StripeRateLimitError` | Too many requests |
| `StripeAuthenticationError` | Invalid API key |
| `StripeIdempotencyError` | Idempotency conflict |
| `StripeInvalidRequestError` | Bad parameters |
| `StripeAPIError` | Stripe server error |
| `StripeConnectionError` | Network failure |

The current namespace also exposes permission, signature-verification, OAuth, and V2 session/rate-limit error types. Do not assume the historical seven-class summary is exhaustive.

```js
try {
  await stripe.paymentIntents.create({ ... });
} catch (err) {
  if (err instanceof Stripe.errors.StripeCardError) { /* decline */ }
}
```

## Retry Logic

`RequestSender` implements exponential backoff with jitter. Set `maxNetworkRetries` on the client or per request. Through 22.5.0, V1 POST requests get an automatic idempotency key when retries are enabled; 22.6.0 generates one even with `maxNetworkRetries: 0`, protecting the existing first `ECONNRESET`/`EPIPE` retry exception. V2 POST and DELETE behavior is unchanged. Separate application calls still need an explicit stable operation key for application-level deduplication. Retry decisions cover connection errors, HTTP 409, HTTP 5xx, and the `stripe-should-retry` response header. Source: [[source-github-stripe-node]].

In 22.6.0, JSON response-body timeouts become `StripeConnectionError`; other body-read failures and invalid JSON remain `StripeAPIError`. Body-read failures terminate that call rather than entering a new SDK retry loop. Fetch keeps its timeout through JSON body consumption but releases it on streaming handoff; Node stream consumers can now receive an `ETIMEDOUT` TypeError instead of an `ECONNRESET` error on a stalled body. These are transport-specific boundaries, not a universal wall-clock deadline.

- [[source-stripe-api-idempotent-requests]] — November 2026 REST reference for API v1 keyed replay and the server's execution boundary.

## Webhook Verification

```js
const event = stripe.webhooks.constructEvent(rawBody, sig, secret);
// or async:
const event = await stripe.webhooks.constructEventAsync(rawBody, sig, secret);
```

Requires raw (unparsed) request body — Express needs `express.raw()` middleware. Default clock skew tolerance: 300 seconds.

V2 event notifications use `parseEventNotification()` or `parseEventNotificationAsync()`. These verify the signature and attach helpers for fetching the full event and related object; they are distinct from V1 webhook events handled by `constructEvent()`.

- [[source-stripe-api-events-types]] — Public v1 snapshot trigger and object taxonomy. SDK parsing and thin notifications have separate contracts.

- [[source-stripe-api-v2-core-accounts-event-types]] — Accounts v2 thin event names and resource triggers.

- [[source-stripe-api-v2-core-events-list]] — List v2 Events for follow-up retrieval and delivery workflows.

### Previously Verified Events in 22.5.0

`stripe.webhooks.constructEventWithoutVerification(payload)` and its client-level alias parse snapshot events; `stripe.parseEventNotificationWithoutVerification(payload)` parses thin notifications. These accept JSON strings and unwrap AWS EventBridge `detail` or Azure CloudEvents `data` when `specversion` is present. They perform no signature or timestamp verification. Use only after verification or an independently trusted delivery boundary, never as a replacement for verification on a public webhook endpoint. Envelope shape alone is not evidence of authenticity. Source: [[source-github-stripe-node]].

> [!warning] Contradiction
> The 22.5.0 comments name `webhooks.verifySignatureHeader(...)`, but the implemented low-level method is `stripe.webhooks.signature.verifyHeader(...)` (or `verifyHeaderAsync`). That low-level helper needs an explicit positive tolerance for timestamp-age checking; the high-level verified constructors/parsers retain their default 300-second age limit.

> [!warning] Contradiction
> In this exact release, shared core permits absent/null `object` after envelope extraction or verified parsing, while the Node ESM implementation requires `object === 'v2.core.event'`. Both reject a V1 event in the thin parser. The direct unverified raw-JSON path requires a recognized `object` before reaching that check. Do not assume import/require parity for omitted-object inputs; this is source/diff evidence, not a packaged-runtime test. See [[changelog-github-stripe-node]].

### Thin Notification Handlers in 22.6.0

Create handlers with `stripe.notificationHandler(secret, fallback)` or, only behind an authenticated delivery boundary, `stripe.notificationHandlerWithoutVerification(fallback)`. Register one `.on(type, callback)` per type and at most one `.preHandle(callback)` before the first `.handle()` invocation. A failed parse also locks further registration. A false pre-hook result skips both the registered callback and fallback; durable deduplication remains application-owned. Despite returning a promise, verified `handle` calls the synchronous parser, not the async-crypto parser.

> [!warning] Contradiction
> The 22.6.0 handler comment promises an event-context client, but its shallow copy shares resource objects and RequestSender still bound to the original client. Source tracing therefore does not establish automatic context propagation for ordinary callback-client API calls. Prefer event fetch helpers, which explicitly pass context, or explicit per-request context; validate the packaged runtime before relying on implicit routing. This is a source-level finding, not an executed SDK reproduction. See [[source-github-stripe-node]].

The client-level `constructEventWithoutVerification` alias is deprecated in 22.6.0; use `stripe.webhooks.constructEventWithoutVerification`. The thin unverified parser now accepts `Uint8Array` as well as strings. The historical 22.5.0 APIs above remain evidence for that version.

## Runtime Additions in 22.5.0

- `Stripe.MAJOR_API_VERSION` is the static constant, with value `dahlia`; the release note's lowercase `stripe.major_api_version` spelling is not the implementation. It does not change the full API pin.
- The conditional extensibility entrypoint uses runtime-provided `endpointFetch`, defaults to zero configured retries, and permits runtime-injected authentication. It only targets `api.stripe.com`, exposes no response headers or streaming, and requires an explicit crypto provider for crypto-dependent helpers. This is not a keyless ordinary Node integration.
- `HttpClientRuntimeError` bypasses connection retry/wrapping in RequestSender. This exception means not every transport/runtime failure is a `StripeError` subclass.
- Initializing under `CLAUDECODE` or `CLAUDE_CODE_CHILD_SESSION` can write a plugin hint to stderr; synchronous hint-write failures are caught.

Source: [[source-github-stripe-node]]. Existing checkout resource files are unchanged across this release boundary.

## Request Hardening in 22.6.1

- Multipart uploads use cryptographically secure UUID boundaries and fail generation if that randomness is unavailable. Node uses imported `crypto.randomUUID`; automatic idempotency keys alone retain a non-cryptographic fallback. File MIME Content-Type now replaces CR/LF with spaces; name/filename escaping already existed.
- The shared request sender rejects paths that are non-strings, lack a leading slash, or begin with `//`, before authentication/network dispatch. Thin notification `fetchEvent()` additionally URL-encodes its event ID. These guards do not replace webhook authentication or validate every possible URL property.
- Schema-marked V2 int64/Decimal request fields are coerced before splitting GET/DELETE query data from the body, fixing query serialization while keeping those bodies null. This does not add structured non-POST parameters to `rawRequest()`.
- README/OtherString comments clarify open enums; the marker type itself, generated checkout resource files and API pin do not change.

Source: [[source-github-stripe-node]] and [[changelog-github-stripe-node]]. These are source-reviewed changes, not executed SDK or live payment tests.

## Historical Webhook Secret Guard in 22.6.2

The latest ingested patch is `stripe@22.6.2` (SHA `d9d092737b4a891f0beaf47c26c222972a4c7b0f`), superseding the 22.6.1 baseline above without changing its API pin. Sync/async signature verification now rejects an empty or nullish secret with `StripeSignatureVerificationError` before calculating HMAC, but after parsing the payload/signature header. The message mentions `whsec_`; the guard does not enforce that prefix or reject whitespace-only strings. WithoutVerification helpers remain unauthenticated and unchanged.

Examples now explicitly check missing environment configuration: Express/Koa exit, NestJS config throws, Next.js Pages returns 500, and App Router catches the configuration error as 400. These are example-specific choices, not a universal SDK response contract. Source: [[source-github-stripe-node]] and [[changelog-github-stripe-node]].

## Pagination

```js
// Iterate all items automatically
for await (const item of stripe.paymentIntents.list().autoPagingEach()) { ... }

// Collect all into array (careful with large datasets)
const all = await stripe.paymentIntents.list().autoPagingToArray({ limit: 10000 });
```

- [[source-stripe-api-pagination-auto]] — November 2026 website reference for SDK List auto-pagination patterns, with package compatibility covered separately.

- [[source-stripe-api-pagination]] — Dated REST pagination contract. SDK auto-pagination has its own scope.

## Key PaymentIntent Methods

`create`, `retrieve`, `update`, `list`, `confirm`, `capture`, `cancel`, `incrementAuthorization`, `applyCustomerBalance`, `verifyMicrodeposits`, `search`

## Key Checkout Session Methods

`create`, `retrieve`, `update`, `list`, `expire`, `listLineItems`

## Versioning Boundary

Stripe Node types always follow the latest API shape retained by that SDK release. Minor releases can add response enum values or otherwise weaken TypeScript exhaustiveness without a runtime-breaking API change, so minor upgrades still require a TypeScript check. Major SDK releases normally accompany major API releases. A breaking change in an SDK can also require a major SDK release alongside a monthly API update. Check the [[source-stripe-api-versions#December 29, 2026 · How API versioning works|December versioning guide]] before inferring an API break. The cumulative source history retains earlier versions.

22.6.0 adds discriminated-union V2 coercion: a missing/non-string discriminator on a non-null request object throws; a recognized variant enables int64/decimal conversion; an unknown string passes through. Response coercion is in-place and tolerates missing/unknown discriminators. This is not complete schema validation and cannot recover precision already lost in a JavaScript number. Its generated types also make PaymentIntent/SetupIntent response allowlists required but nullable, extend open enums, and remove `OtherString` from WebhookEndpoint create/update `enabled_events`. Recheck typed mocks and exhaustive switches. Source: [[source-github-stripe-node]].

- [[source-stripe-api-versions#Open and closed enums]] — 2026-11-07 REST reference for open response-enum fallback and request validation, alongside package-specific TypeScript guidance.

The November API Versioning reference places the request-version pin cutover at Node v12 and describes the account default on v11 and earlier. An initialization or per-request API version override can make TypeScript types inaccurate. See [[source-stripe-api-versioning#Release cadence and client defaults]].

## Sources

- [[source-github-stripe-node]] — cumulative SDK repository evidence through `stripe@22.6.2`, preserving all earlier ingested versions
- [[changelog-github-stripe-node]] — package-qualified retained release history

- [[source-stripe-api-versions]] — Stripe's November 7, 2026 guide to header overrides, SDK-pinned request versions, account defaults, and webhook endpoint versions.

## December 2026 documentation

- [[source-stripe-api-versions#December 29, 2026 · How API versioning works|How API versioning works]] — Stripe’s 2026-12-29 API versioning guide covers request overrides, server-side SDK pins, sandbox defaults and webhook endpoint versions.
- [[source-stripe-api-idempotent-requests#December 29, 2026 · Idempotent requests|Idempotent requests]] — Stripe REST reference for API v1 keyed `POST` retries, result replay and automatic key removal, with separate API v2 retry behavior.

- [[source-stripe-extensions-handle-errors#December 29, 2026 · Handle script endpoint fetch errors|Handle script endpoint fetch errors]] — Stripe custom workflow actions guide to handling `endpointFetch` exceptions and distinguishing automatic call retries from example return flags.
