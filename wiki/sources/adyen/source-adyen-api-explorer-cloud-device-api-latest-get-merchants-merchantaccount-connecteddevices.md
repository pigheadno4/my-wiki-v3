---
title: "Adyen Cloud Device API: list connected devices for a merchant"
type: source
date_ingested: 2026-11-07
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/cloud-device-api/latest/get/merchants/(merchantAccount)/connectedDevices"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/cloud-device-api/latest/get/merchants/(merchantAccount)/connectedDevices/2026-12-27.md"
  - "adyen/api-explorer/cloud-device-api/latest/get/merchants/(merchantAccount)/connectedDevices/2026-11-07.md"
tags: [adyen, cloud-device-api, point-of-sale, devices]
---

## Overview

The 2026-12-27 Cloud Device API v1 reference documents GET /merchants/{merchantAccount}/connectedDevices. A caller whose API credential has the Cloud Device API role can request a list of the merchant’s payment terminals or Mobile solution SDK installations with active cloud connections. The list reports connectivity and does not establish a payment outcome (lines 5–11, 45–51).

## Key takeaways

The caller must supply the merchant account ID in the path and may use the store query parameter to restrict results to a store belonging to that merchant (2026-12-27, lines 30–41). The reference lists one test server without a regional designation and four live servers for Australia, Europe, Northeast Asia and the United States (lines 13–28).

The 200 response requires uniqueDeviceIds, an array of strings containing model–serial terminal IDs or SDK installation IDs. The schema specifies no minimum count (lines 45–51). A 308 indicates that the resource is in another region. A 401 indicates that authentication is required and a 403 indicates insufficient permissions. Both error schemas make invalidFields optional but require message, name and value in every supplied object (lines 54–93). Lines 95–137 show example responses.

> [!warning] Contradiction
> Conflict arises if the wiki’s 2026-11-07 guidance on the 200 response is applied to 2026-12-27. The November wiki correctly described uniqueDeviceIds as optional under the 2026-11-07 schema (lines 45–51). The 2026-12-27 schema marks it required and rewords the success description (lines 45–51). The string array type and ID formats remain unchanged. Neither schema specifies a minimum count. The 2026-11-07 live server list showed East Asia at device-api-live-apse.adyen.com/v1. The 2026-12-27 list shows Northeast Asia at device-api-live-nea.adyen.com/v1 instead. Europe moved within the list with its URL unchanged. The single test server and the Australian and US live servers retain their URLs (both captures, lines 13–28). December adds 308 for a resource in another region (2026-12-27, lines 54–55). November went directly from 200 to 401 (2026-11-07, lines 45–55). The 401 and 403 descriptions changed from Unauthorized and Forbidden to authentication required and insufficient permissions. The error fields retain their types and requiredness despite reordering within invalidFields (2026-11-07, lines 54–89 and 2026-12-27, lines 58–93). The operation, credential role, merchant scope and optional store filter stayed the same (both captures, lines 5–11 and 30–41). The 200, 401 and 403 examples are unchanged (2026-11-07, lines 91–133 and 2026-12-27, lines 95–137). These changes do not establish a deployment date, retirement of the earlier host or automatic regional rerouting.

## Related

- [[adyen]] · [[adyen-terminal-api]]

## Historical snapshot · 2026-11-07

The following summary and its line numbers refer to the 2026-11-07 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-07

Captured Cloud Device API v1 `GET /merchants/{merchantAccount}/connectedDevices` reference from [[adyen]]. It lists payment terminal IDs or Mobile solution SDK installation IDs belonging to a specified merchant account that have an active cloud connection. An optional `store` query parameter narrows the list to a store under that merchant account. The API credential needs the Cloud Device API role.

### Key takeaways · 2026-11-07

- `merchantAccount` is the required path identifier; `store` is an optional store ID query filter. The documented 200 response has an optional `uniqueDeviceIds` array. Terminal IDs use a model–serial format; Mobile solutions use SDK installation IDs.
- This read reports active cloud connection in the captured response. It is not a device boarding, payment authorization, or settlement result. The reference also documents 401 Unauthorized and 403 Forbidden responses.

### Detail locators · 2026-11-07

- Servers (test and regional live v1 endpoints): raw lines 13–28.
- Parameters and 200 response schema: raw lines 30–51. The `uniqueDeviceIds` property is marked optional.
- 401/403 error schemas and examples: raw lines 54–89 and 109–133; 200 example: raw lines 91–107. Example IDs and error details are samples, not guaranteed values.

### Related · 2026-11-07

- [[adyen-terminal-api]] — Terminal API message interface and Cloud Device transport distinction.

## Raw Sources

- [[raw/adyen/api-explorer/cloud-device-api/latest/get/merchants/(merchantAccount)/connectedDevices/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/cloud-device-api/latest/get/merchants/(merchantAccount)/connectedDevices/2026-11-07|Cloud Device API connected devices, 2026-11-07]]
