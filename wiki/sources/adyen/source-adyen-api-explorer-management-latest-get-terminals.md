---
title: "Adyen Management API: list terminals"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/get/terminals"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/get/terminals/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/get/terminals/2026-09-15.md"
tags: [adyen, management-api, terminals, point-of-sale, api-reference]
---

## Overview

The December 27, 2026 Management API v3 reference documents GET /terminals on the test server. It lists accessible payment terminals matching the query. The API credential needs the Management API — Terminal actions read role. Live requests are subject to rate limits, with no numeric limit specified here (lines 5–15).

## Key takeaways

All query parameters are optional. pageSize defaults to 20 and permits at most 100. Filters cover model, store, merchant and country. otpQuery finds terminals associated with one-time passwords and searchQuery matches terminal ID substrings. Each overrides other parameters. Their mutual precedence is unspecified (lines 19–29).

A 200 response requires itemsTotal and pagesTotal. Both data and _links are optional. If present, _links requires first, last and self. The example shows next despite pagesTotal being 1, so it cannot establish pagination rules (lines 39–50, 77–78, 187–202).

Optional assignment requires companyId and status when present. For reassignmentInProgress, wait for terminal synchronization. Inventory terminals cannot process transactions. A listing cannot confirm live readiness (lines 52–57).

For NYC1 readers, firmwareVersion reports vendor firmware. Optional applicationFirmwareVersion and bluetoothFirmwareVersion apply only to NYC1. Activity and transaction timestamps are omitted when the corresponding event is more than 14 days old (lines 51, 58, 66, 72–73).

> [!warning] Contradiction
> Conflict in the pagination example persists. On 2026-09-15 the schema allowed next only when another page existed, yet the example showed next with pagesTotal equal to 1 and self on page 0 while first pointed to page 1 (lines 39–49, 185–200). The same discrepancy appears on 2026-12-27 (lines 39–49, 187–202). The October 30 wiki summary’s advice to use actual links needs qualification. Neither capture requires href on any link object or establishes the page numbering convention.
>
> On 2026-09-15, firmwareVersion was described generally as the terminal’s current software release (lines 50–64). On 2026-12-27, the reference specifies vendor-reported reader firmware for NYC1 instead of an Adyen software release and adds two optional NYC1-only strings, applicationFirmwareVersion and bluetoothFirmwareVersion (lines 50–51, 58, 66). The operation, credential role, live rate-limit notice, test server and query rules remain unchanged (both dates, lines 5–29). Assignment states, response requirements, errors and the AMS1 example also remain unchanged (2026-09-15 lines 33–56, 65–76, 79–228 and 2026-12-27 lines 33–50, 52–57, 67–78, 81–230). The documentation changes do not date a runtime rollout.

## Related

- [[adyen]] · [[adyen-terminal-management]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Captured Management API v3 test-server `GET /terminals` reference. It lists payment terminals accessible to the API credential and matching the supplied filters. The credential needs the **Management API — Terminal actions read** role. This is fleet inventory and assignment information, not proof of a device's live connectivity or successful transaction. See [[adyen]] and [[adyen-terminal-management]].

### Key takeaways · 2026-09-15

- All query parameters are optional. `pageSize` defaults to 20 and has a maximum of 100; `pageNumber` chooses the page. Filters cover brand/model, store IDs, merchant IDs and countries. `otpQuery` or `searchQuery` causes other query parameters to be ignored; `searchQuery` matches terminal IDs containing the given text.
- A 200 response requires `itemsTotal` and `pagesTotal`; `_links` and `data` are optional. Where `_links` is present, its `first`, `last`, and `self` objects are marked required, with `next`/`prev` conditional on page availability. Returned terminal details can include terminal `id`, model, serial number, firmware, store/merchant/company assignment, and connectivity information. Do not conflate these IDs with each other.
- Assignment status distinguishes `inventory` (cannot process transactions), `boarded` (boarded to store or store-representing merchant account and can process transactions), `deployed`, and `reassignmentInProgress` (wait for synchronization). An inventory read does not prove a particular terminal is online, synchronized, fully configured, or able to complete a payment. Last-activity and last-transaction timestamps are omitted when older than 14 days.
- The sample includes a `next` link while `pagesTotal` is 1. Treat sample pagination as illustrative; use the response schema and actual links rather than inferring a guaranteed next page.

### Detail locators · 2026-09-15

- Raw `## Parameters` / `### Query parameters`: all filters, precedence, and paging values.
- Raw `## Responses` / `### 200 Success`: assignment-state meanings, nested terminal fields, page links and counts.
- Raw `## Response examples`: illustrative terminal and link object; error schemas under 400/401/403/422/500.

### Related · 2026-09-15

- [[source-adyen-docs-point-of-sale-automating-terminal-management-assign-terminals-api]] — reassignment and boarding flow.
- [[adyen-payment-terminals]] — physical terminal context.

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/get/terminals/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/get/terminals/2026-09-15|Management API v3 GET /terminals reference (2026-09-15 capture)]]
