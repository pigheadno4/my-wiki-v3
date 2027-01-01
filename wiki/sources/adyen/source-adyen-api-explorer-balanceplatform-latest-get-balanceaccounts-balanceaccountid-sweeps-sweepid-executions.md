---
title: "Adyen Balance Platform API v2: GET custom payout sweep executions"
type: source
date_ingested: 2026-11-02
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/balanceplatform/latest/get/balanceAccounts/(balanceAccountId)/sweeps/(sweepId)/executions"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/balanceplatform/latest/get/balanceAccounts/(balanceAccountId)/sweeps/(sweepId)/executions/2026-12-27.md"
  - "adyen/api-explorer/balanceplatform/latest/get/balanceAccounts/(balanceAccountId)/sweeps/(sweepId)/executions/2026-11-02.md"
tags: [adyen, balance-platform, custom-payouts, sweeps, executions, api]
---

## Overview

The December 27, 2026 Balance Platform API v2 reference documents GET /balanceAccounts/{balanceAccountId}/sweeps/{sweepId}/executions. The caller retrieves a page of custom payout schedule executions using the required balance account and sweep configuration IDs. Only the TEST server is shown (lines 5–18).

## Key takeaways

All query parameters are optional. Use the cursor from a previous response’s next or previous link. The page limit defaults to 10. The comma-separated results filter lists succeeded and failed (lines 21–26).

HTTP 200 confirms retrieval. The response requires link and sweepExecutions. Individual links, their href values and all execution fields are optional. Each execution can report its ID, trigger time and result. Succeeded means the sweep payout completed successfully. Failed means an error prevented completion. Optional resultDetails can identify an unsuccessful execution’s reason and code, whether the configuration was disabled and any transfer created by the execution (lines 30–55).

The reference lists 401 for required authentication, 404 for a missing resource, 422 for validation errors and 500 for server processing failure. It names no credential role. Each optional invalidFields array requires message, name and value in each item (lines 58–131). The sample transfer ID and next link are illustrative (lines 133–156).

> [!info] Documentation changes
> On 2026-11-02, both the results query filter and sweepExecutions[].result listed skipped for a sweep payout that was not triggered as expected (lines 26 and 49). On 2026-12-27, both descriptions list only succeeded and failed, with unchanged meanings (lines 26 and 49). The omission does not establish that the API rejects skipped, stopped returning it or changed how sweeps execute. Both captures retain the same v2 TEST GET, required path IDs, pagination default, response structure, error schemas and success example (2026-11-02 and 2026-12-27, lines 5–25, 28–48 and 50–156). The 2026-11-02 wiki summary went beyond this reference in directing readers to Transfer webhooks for possible returns. Both API captures identify an optional resulting transfer ID but give no webhook or return procedure and do not establish beneficiary bank receipt (2026-11-02 and 2026-12-27, lines 47–55 and 133–156).

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-11-02

The following summary and its line numbers refer to the 2026-11-02 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-02

This 2026-11-02-captured Balance Platform API v2 reference describes `GET /balanceAccounts/{balanceAccountId}/sweeps/{sweepId}/executions` as a paginated read of custom payout schedule executions on a balance account. The required path IDs identify the balance account and sweep configuration, not a transfer. The only displayed server is `https://balanceplatform-api-test.adyen.com/bcl/v2`; the `latest` documentation URL does not establish current live version, access or account eligibility. See [[adyen]] and [[adyen-platforms]].

### Key takeaways · 2026-11-02

- Optional query `cursor` comes from a prior next/previous pagination link; optional `limit` defaults to 10 items per page. Optional comma-separated `results` filters for `succeeded`, `failed` or `skipped`. The 200 response requires `link` and `sweepExecutions`; individual pagination links and execution fields are optional.
- Each execution may have its own `id`, `triggeredAt`, `result` and `resultDetails`. The details may include a human-readable `reason`, `reasonCode`, `sweepConfigurationDisabled`, and `transferId` for a transfer created by the execution, if applicable. Do not confuse the sweep-configuration path `sweepId`, execution `id`, and optional resulting `transferId`.
- The API labels `succeeded` a completed sweep payout, `failed` a payout not completed due to error, and `skipped` a payout not triggered as expected. These are execution results. The companion custom-payout execution guide says to follow a resulting transfer ID through separate Transfer webhooks, including possible return; neither the list nor its illustrative `succeeded` item proves beneficiary bank receipt. [[source-adyen-docs-platforms-custom-payouts-scheduled-payouts-view-custom-payout-executions]]
- The page documents 401, 404, 422 and 500 errors. It does not state a credential role, request body, idempotency behavior, retry policy or execution-propagation timing. Its one 200 JSON sample is illustrative, not a guarantee that every execution has a transfer ID or next page.

### Detail locators · 2026-11-02

- Endpoint, TEST server, required path IDs and query filters/default: pinned raw lines 5–26.
- 200 pagination and execution/result-detail fields: `## Responses > ### 200 Success`, lines 28–55.
- Error schemas: `## Responses`, lines 58–131. Illustrative one-item success and next-link JSON: `## Response examples`, lines 133–155.

### Related · 2026-11-02

- [[adyen-platforms]] — custom payout and sweep context.
- [[source-adyen-docs-platforms-custom-payouts-scheduled-payouts-view-custom-payout-executions]] — separate execution and transfer-lifecycle guidance.
- [[source-adyen-api-explorer-balanceplatform-latest-post-balanceaccounts-balanceaccountid-sweeps]] — separate sweep configuration creation.

## Raw Sources

- [[raw/adyen/api-explorer/balanceplatform/latest/get/balanceAccounts/(balanceAccountId)/sweeps/(sweepId)/executions/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/balanceplatform/latest/get/balanceAccounts/(balanceAccountId)/sweeps/(sweepId)/executions/2026-11-02|Custom payout sweep execution GET snapshot]]
