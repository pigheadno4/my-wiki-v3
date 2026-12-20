---
title: "Stripe — API v2 overview"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api-v2-overview"
raw_files:
  - "stripe-api-v2-overview-2026-11-07.md"
tags: [stripe, api-v2, api-versioning, pagination, idempotency, thin-events]
---

## Summary

Stripe's November 7, 2026 API overview describes distinct `/v1` and `/v2` endpoint namespaces that can coexist in one integration. The guide describes form-encoded v1 requests versus JSON v2 requests and JSON responses in both. It directs integrations to use the namespace in direct URL paths and include `Stripe-Version` in every v2 request. The guide says server SDKs and the CLI include an API version automatically. Its Java, curl and CLI examples are illustrative. Use the SDK links below for package-specific behavior (raw lines 9–19 and 37–89).

## Lists and response shaping

For v2 lists, use `page` tokens and follow `previous_page_url` or `next_page_url`, each null at its respective boundary. Keep the original filters for subsequent pages. The guide says SDKs handle auto-pagination. It describes v2 lists as eventually consistent by default, versus the immediately consistent top-level v1 lists and some eventually consistent v1 sublists (raw lines 28–31 and 91–110).

For direct GET query arrays, specify explicit indexes even for one element. The examples show `applied_configurations[0]`, `include[0]`, and nested `usage_status[payments][0]`. The API v2 column points to the `include` parameter on supported endpoints. It says v2 lacks `expand`. For metadata removal, the overview documents `null` in v2 and an empty string in v1 (raw lines 32–35 and 114–148). See [[source-stripe-api-includable-response-values]] for the endpoint-specific rules.

- [[source-stripe-api-pagination]] — Stripe v1 List pagination and the separate Search pagination shape.

## Idempotent replay

API v2 accepts idempotency keys on `POST` and `DELETE`. A replay uses the same key and API, is in the scope of the same account or sandbox, and occurs within 30 days. After prior success, Stripe makes no new changes and returns an updated response. After prior error or partial error, it tries the failed work again. If replay can no longer succeed, Stripe returns an error. The guide says Stripe generates a UUID if the key is omitted and that supplying one has no effect on `GET`. The v1 comparison describes `POST` replays within 24 hours and the saved first response, including an error (raw lines 150–178).

## Events, testing, and logs

The guide consistently describes v2 events as thin. Its namespace comparison also says some v1 APIs emit thin events, while the Limitations paragraph says Stripe only generates thin events using v2 endpoints and resources. The capture gives conflicting statements about v1 coverage (raw lines 25–27 and 214–215). Use Sandboxes for testing. The guide says legacy test mode does not support every v2 API and v2 request logs are visible in Workbench (raw lines 212–216).

## Related Pages

- [[stripe]]
- [[source-stripe-api-tour]]
- [[stripe-cli]]
- [[stripe-node-sdk]]
- [[stripe-php-sdk]]

- [[source-stripe-api-expanding-objects]] — Separately scoped v1 response expansion.

## Raw Sources

- [[raw/stripe-api-v2-overview-2026-11-07|Stripe API v2 overview, captured 2026-11-07]]
