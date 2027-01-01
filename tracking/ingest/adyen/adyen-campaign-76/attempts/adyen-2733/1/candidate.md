---
title: "Adyen Cloud Device API: get a device's cloud connection status"
type: source
date_ingested: 2026-11-07
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/cloud-device-api/latest/get/merchants/(merchantAccount)/devices/(deviceId)/status"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/cloud-device-api/latest/get/merchants/(merchantAccount)/devices/(deviceId)/status/2026-12-27.md"
  - "adyen/api-explorer/cloud-device-api/latest/get/merchants/(merchantAccount)/devices/(deviceId)/status/2026-11-07.md"
tags: [adyen, cloud-device-api, point-of-sale, device-status]
---

## Overview

The 2026-12-27 Cloud Device API v1 reference documents GET /merchants/{merchantAccount}/devices/{deviceId}/status. A caller checks whether a payment terminal or an IPP Mobile SDK installation has an active cloud connection. The API credential must have the Cloud Device API role. The result describes connectivity and cannot establish a payment outcome (lines 5–11, 40–48).

## Key takeaways

Both path strings are required. Supply the merchant account identifier and either a terminal ID in [terminal model]-[serial number] format or the Mobile SDK installation ID (lines 30–36). The reference lists TEST and Live /v1 servers for Australia, Europe, Northeast Asia and the United States (lines 13–28).

The 200 response marks deviceId, status and lastSeenOnlineAt optional. Status can be ONLINE or OFFLINE. Adyen returns the ISO 8601 lastSeenOnlineAt timestamp only when the device is OFFLINE and Adyen has a record of a previous connection (lines 40–48).

A 308 indicates that the resource is in another region. A 401 requires authentication and a 403 indicates insufficient permissions. Both error tables mark all top-level fields optional. Each item in the optional invalidFields array requires message, name and value (lines 51–90). The response examples illustrate ONLINE and two errors (lines 92–128).

> [!info] Documentation changes
> The 2026-11-07 reference listed East Asia at device-api-live-apse.adyen.com/v1 (lines 21–22). The 2026-12-27 reference instead lists Northeast Asia at device-api-live-nea.adyen.com/v1 (lines 24–25). TEST and the Australia, Europe and US Live servers remain listed (both dates, lines 13–28). The listings establish neither endpoint retirement nor an account migration. The operation, credential role and required path identifiers are unchanged (both dates, lines 5–11 and 30–36). The November 200 schema listed optional deviceId and status with ONLINE and OFFLINE (2026-11-07, lines 40–47). December retains them, rewords the success description and adds optional lastSeenOnlineAt only for an OFFLINE device with a recorded prior connection, plus a 308 for a resource in another region (2026-12-27, lines 40–52). The 2026-11-07 wiki overstated the evidence by calling the error-body envelope optional. Both captures mark individual top-level properties optional without specifying whether the body itself may be omitted. Each invalidFields item requires message, name and value. December reorders those fields and changes the 401 and 403 descriptions from Unauthorized and Forbidden to authentication required and insufficient permissions (2026-11-07, lines 50–85, 2026-12-27, lines 55–90). The example payloads retain the earlier error titles and ONLINE example unchanged (2026-11-07, lines 87–123, 2026-12-27, lines 92–128).

## Related

- [[adyen]] · [[adyen-terminal-api]]

## Historical snapshot · 2026-11-07

The following summary and its line numbers refer to the 2026-11-07 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-07

This November 2026 capture of the Cloud Device API v1 reference describes `GET /merchants/{merchantAccount}/devices/{deviceId}/status`: check whether a specified payment terminal or Mobile-solution SDK installation ID has an active cloud connection. This is connection state, not a Terminal API transaction or payment outcome. [[adyen]] [[adyen-terminal-api]]

### Key takeaways · 2026-11-07

- The API credential needs the **Cloud Device API role**. Both path parameters are required: `merchantAccount` identifies the merchant account; `deviceId` is a terminal ID in `[terminal model]-[serial number]` format for a payment terminal, or the SDK installation ID for a Mobile solution. No request body, query parameter, default, or idempotency rule is stated in this reference.
- The listed servers use `/v1`: one TEST endpoint and Live endpoints for Australia, East Asia, Europe, and the United States. The reference does not say that a listed endpoint proves account-specific Live availability.
- A `200` response can report `deviceId` and `status`, but the response table marks both fields optional. The listed status values are `ONLINE` and `OFFLINE`, indicating an active cloud connection or its absence; the `ONLINE` example is illustrative. Neither value establishes payment authorization, capture, settlement, or device readiness for a particular transaction.
- The reference lists `401 Unauthorized` and `403 Forbidden`, each with an optional error-body envelope and conditionally present validation fields. It does not define retry, reversal, asynchronous processing, or a connection-state propagation guarantee.

### Detail locators · 2026-11-07

- Purpose, required role and TEST/regional Live `/v1` servers: [[raw/adyen/api-explorer/cloud-device-api/latest/get/merchants/(merchantAccount)/devices/(deviceId)/status/2026-11-07#L5|raw lines 5–28]].
- Required path identities and optional `200` response fields/status values: [[raw/adyen/api-explorer/cloud-device-api/latest/get/merchants/(merchantAccount)/devices/(deviceId)/status/2026-11-07#L30|raw lines 30–47]].
- `401`/`403` response schemas and `200`/error examples: [[raw/adyen/api-explorer/cloud-device-api/latest/get/merchants/(merchantAccount)/devices/(deviceId)/status/2026-11-07#L50|raw lines 50–123]].

### Related · 2026-11-07

- [[adyen-terminal-api]] — Cloud Device transport and Terminal API message boundary.
- [[source-adyen-api-explorer-cloud-device-api-latest-overview]] — API family and transport overview.
- [[adyen]] — provider index.

## Raw Sources

- [[raw/adyen/api-explorer/cloud-device-api/latest/get/merchants/(merchantAccount)/devices/(deviceId)/status/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/cloud-device-api/latest/get/merchants/(merchantAccount)/devices/(deviceId)/status/2026-11-07|Captured Cloud Device API v1 GET device status reference]]
