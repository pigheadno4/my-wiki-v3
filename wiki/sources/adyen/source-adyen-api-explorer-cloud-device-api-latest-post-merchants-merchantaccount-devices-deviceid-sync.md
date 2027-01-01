---
title: "Adyen Cloud device API synchronous Terminal API request"
type: source
date_ingested: 2026-11-07
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/cloud-device-api/latest/post/merchants/(merchantAccount)/devices/(deviceId)/sync"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/cloud-device-api/latest/post/merchants/(merchantAccount)/devices/(deviceId)/sync/2026-12-27.md"
  - "adyen/api-explorer/cloud-device-api/latest/post/merchants/(merchantAccount)/devices/(deviceId)/sync/2026-11-07.md"
tags: [adyen, cloud-device-api, terminal-api, point-of-sale, api-explorer]
---

## Overview

The 2026-12-27 Cloud Device API v1 reference describes POST /merchants/{merchantAccount}/devices/{deviceId}/sync. The caller sends a JSON object containing a Terminal API request to a payment device and receives a Terminal API response synchronously. The reference delegates the request structure to the individual Terminal API request types (lines 5–11).

## Key takeaways

The caller’s API credential must have the Cloud Device API role (lines 13–15). The reference lists a test server and live servers for Australia, Europe, Northeast Asia and the United States (lines 17–32).

Both path parameters are required strings. merchantAccount identifies the merchant account. deviceId must match MessageHeader.POIID in the Terminal API request. For a payment terminal, use the terminal model followed by a hyphen and serial number. For a Mobile solution, use the SDK installation ID (lines 34–40).

HTTP 200 indicates that the request succeeded. It does not establish payment authorization, capture or settlement. HTTP 308 indicates that the resource is in a different region. The reference gives no retry or forwarding instructions (lines 42–49).

> [!info] Documentation changes
> The 2026-11-07 wiki summary described the captured server list as comprising four live regions. That list establishes only which servers the reference named on that date. On 2026-11-07, lines 25–29 listed East Asia at https://device-api-live-apse.adyen.com/v1 followed by Europe. On 2026-12-27, lines 25–29 list Europe followed by Northeast Asia at https://device-api-live-nea.adyen.com/v1. The test, Australia, Europe and US URLs remain unchanged (both captures, lines 17–32). The wiki cannot infer that the East Asia server was retired or that callers must migrate. The 2026-11-07 response section documented only HTTP 200 (lines 42–45). On 2026-12-27, HTTP 200 retains its meaning and HTTP 308 describes a resource in a different region (lines 42–49). The operation, credential role, message descriptions, required path parameters and device ID example are unchanged (both captures, lines 5–15 and 34–40).

## Related

- [[adyen]] · [[adyen-terminal-api]]

## Historical snapshot · 2026-11-07

The following summary and its line numbers refer to the 2026-11-07 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-07

This 2026-11-07 capture of the Cloud device API v1 `POST /merchants/{merchantAccount}/devices/{deviceId}/sync` reference describes sending a JSON Terminal API request to a payment device and receiving a Terminal API response synchronously. The Cloud Device API transports the message; the response's transaction meaning depends on the Terminal API response itself. [[adyen]] [[adyen-terminal-api]]

### Key takeaways · 2026-11-07

- The API credential needs the **Cloud Device API role**. The captured servers comprise a test v1 endpoint and regional live v1 endpoints for Australia, East Asia, Europe and the United States.
- Both path parameters are required: `merchantAccount` identifies the merchant account, and `deviceId` identifies the payment device. The device ID must equal `MessageHeader.POIID` in the Terminal API request. For payment terminals, the reference calls for a model–serial terminal ID; for a Mobile solution, it calls for the SDK installation ID.
- The body is a JSON object containing a Terminal API request. This page delegates its structure to the Terminal API request types and says the response returns a Terminal API response; it does not enumerate request properties or response fields here.
- The documented `200 Success` says the request succeeded. This transport-level description alone does not establish payment authorization, capture, settlement, or device eligibility; inspect the applicable Terminal API response for operation-specific results.

### Detail locators · 2026-11-07

- Purpose, body and response routing: [[raw/adyen/api-explorer/cloud-device-api/latest/post/merchants/(merchantAccount)/devices/(deviceId)/sync/2026-11-07#L5|raw lines 5–11]].
- Required credential role and test/live regional v1 servers: [[raw/adyen/api-explorer/cloud-device-api/latest/post/merchants/(merchantAccount)/devices/(deviceId)/sync/2026-11-07#L13|raw lines 13–32]].
- Required path identifiers and `POIID` match: [[raw/adyen/api-explorer/cloud-device-api/latest/post/merchants/(merchantAccount)/devices/(deviceId)/sync/2026-11-07#L34|raw lines 34–40]].
- HTTP response: [[raw/adyen/api-explorer/cloud-device-api/latest/post/merchants/(merchantAccount)/devices/(deviceId)/sync/2026-11-07#L42|raw lines 42–45]].

### Related · 2026-11-07

- [[adyen-terminal-api]] — Terminal API message semantics and Cloud Device transport boundary.
- [[source-adyen-api-explorer-cloud-device-api-latest-overview]] — separate Cloud device API v1 overview.

## Raw Sources

- [[raw/adyen/api-explorer/cloud-device-api/latest/post/merchants/(merchantAccount)/devices/(deviceId)/sync/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/cloud-device-api/latest/post/merchants/(merchantAccount)/devices/(deviceId)/sync/2026-11-07|Adyen synchronous Cloud Device API reference capture, 2026-11-07]]
