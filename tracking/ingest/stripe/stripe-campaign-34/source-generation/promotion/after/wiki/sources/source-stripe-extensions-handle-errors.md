---
title: "Stripe — Handle script endpoint fetch errors"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/extensions/handle-errors"
raw_files:
  - "stripe-extensions-handle-errors-2026-11-07.md"
tags: [stripe, extensions, workflows, errors, retries]
---

## November 2026 handling Stripe extension errors

The November 7 [[stripe]] guide covers the runtime-injected `endpointFetch` global for custom workflow actions with an external endpoint configured. A 2xx response returns `ok`, status and, in the sample, a string body. The invocation guide documents the success body as a string or `undefined`. Non-2xx responses, network failures and configuration problems throw (error guide raw lines 9–17 and 47–75; invocation guide raw lines 51–60).

### Error properties

- **HTTP 4xx and 5xx:** Catch an exception with a mapped `EXT_*` code, numeric status, the response body string or null for an empty response, and a V8 stack. The guide illustrates a 404 fallback and returning caller-defined results for 429 or server errors (error guide raw lines 17–44 and 78–173).
- **Network:** DNS failure, connection refusal and timeout can produce `ERR_NETWORK` without lower-level connection details. This guide calls its uncaught `runtime_error` non-retryable (error guide raw lines 175–204).
- **Configuration:** A missing manifest endpoint or script can produce `ERR_CONFIG` without HTTP status or body. Fix the manifest or deployment. This guide calls its uncaught `bad_request` non-retryable (error guide raw lines 206–234).

### Retry boundaries

The [companion invocation guide](../../raw/stripe-extensions-invoke-endpoints-2026-11-07.md#L106-L121) documents at most one immediate additional delivery attempt for a declared `custom_http` endpoint after a 5xx response or a failure before Stripe receives a complete response, such as a connection failure or timeout, if enough time remains. It specifies no automatic call retry for 429, about 10 seconds per delivery attempt and about 11 seconds shared by the call and any retry, within the 30-second script run. Keep this call-level policy distinct from the error table's **Retryable?** column, which marks 429 and 503/504 as retryable and marks HTTP 500, other 5xx and network failure as non-retryable (error guide raw lines 236–254; invocation guide raw lines 102–121).

The sample caller-return flags are illustrative. Use the managed-script guide below for the separate workflow-level `execute` retry rules, including its own classification of network and script runtime failures.

## Related Pages

- [[source-stripe-extensions-invoke-endpoints#November 2026 endpoint invocation from Stripe scripts|Invoke endpoints from Stripe scripts]]
- [[source-stripe-extensions-custom-actions-build-with-script#November 2026 Workflows custom actions with managed scripts|Managed script execution and workflow retries]]
- [[source-stripe-billing-scripts-configure#November 2026 Stripe script monitoring and debugging|Monitor and debug script runs]]
- [[stripe-node-sdk#Runtime Additions in 22.5.0|Separate stripe-node SDK transport configuration]]

## Raw Sources

- [[raw/stripe-extensions-handle-errors-2026-11-07|November 2026 capture]]
