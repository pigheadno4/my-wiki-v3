---
title: "Stripe — Invoke endpoints from a script"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/extensions/invoke-endpoints"
raw_files:
  - "stripe-extensions-invoke-endpoints-2026-11-07.md"
tags: [stripe, extensions, workflows, http, stripe-apps]
---

## November 2026 endpoint invocation from Stripe scripts

The November 7 [[stripe]] guide requires an extension point that supports outbound HTTP. In the app manifest, declare a `custom_http` endpoint beside `methods` with an ID and environment-specific URL. Its example uses `managed_sandbox` and directs live accounts to use `live`. Await `endpointFetch` in async `execute`, with the declared endpoint ID, appended path and method. Body and headers are optional. A successful response has `ok`, a 2xx `status` and a string or undefined `body` (raw lines 9–60).

### Authorization

Create the secret on the account running the script. The endpoint's manifest `auth` supports `bearer_token` with `secret_name`, or `header` with `header_name` and `secret_name`. The guide's workflow example separates dynamic `request.customInput` from static extension configuration (raw lines 62–100 and 123–155).

### Automatic retries and time budgets

Non-2xx responses and network failures throw. For a declared `custom_http` endpoint, Stripe may immediately make one additional attempt after HTTP 5xx or failure before a complete response, such as a connection failure or timeout. Remaining call time determines whether the retry can occur. The endpoint call does not automatically retry 4xx, including 429, or successful responses. The guide gives about 10 seconds per attempt and 11 seconds shared by all attempts and processing time. Scripts invoking endpoints have 30 seconds total, including outbound waits. These limits govern the HTTP call within a script. Whole-workflow action retries and stripe-node SDK retry settings have separate authorities (raw lines 102–121).

### Mock endpoint calls

`withEndpointFetchMock` requires `@stripe/extensibility-test-helpers` 1.3.0 or later. The first matching stub wins. Specified request conditions must all match, and omitted fields match any value. Mandatory stubs must be called; optional stubs may be skipped. Non-2xx mock responses throw a same-shaped mock error. The mapping table includes `EXT_RATE_LIMIT` for 429 and `EXT_TIMEOUT` for 408 or 504 (raw lines 158–297).

## Related Pages

- [[stripe-apps#Application Model|Stripe Apps application model]]
- [[source-stripe-api-apps-installs-object#Granted access and pending authorization|App installation grants and pending authorization]]
- [[source-stripe-api-apps-secret-store-secret-resource#Secret Store scope and app isolation|Secret Store scope]]
- [[source-stripe-extensions-handle-errors#November 2026 handling Stripe extension errors|Script endpoint error handling]]
- [[source-stripe-extensions-custom-actions-build-with-script#November 2026 Workflows custom actions with managed scripts|Workflow script retries]]
- [[stripe-node-sdk#Runtime Additions in 22.5.0|Separate stripe-node transport configuration]]

## Raw Sources

- [[raw/stripe-extensions-invoke-endpoints-2026-11-07|November 2026 capture]]
