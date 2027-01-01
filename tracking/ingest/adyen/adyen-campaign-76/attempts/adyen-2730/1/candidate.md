---
title: "Adyen Cloud device API v1 overview"
type: source
date_ingested: 2026-11-02
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/cloud-device-api/latest/overview"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/cloud-device-api/latest/overview/2026-12-27.md"
  - "adyen/api-explorer/cloud-device-api/latest/overview/2026-09-15.md"
tags: [adyen, cloud-device-api, terminal-api, point-of-sale, api-explorer]
---

## Overview

The 2026-12-27 Cloud device API v1 overview describes cloud communication when a POS cannot send Terminal API requests directly to a terminal over the local network. The POS sends requests over the internet to Adyen, which forwards them to the payment device. The API also checks cloud connections for payment terminals and devices used in Mobile solutions for in-person payments (lines 5–11, 22–24).

## Key takeaways

Every request requires an API key with the Cloud Device API role in X-API-Key. Generate the test key in the test Customer Area. For live access, generate a new key with that role in the live Customer Area and select the geographically closest data center and live endpoint. The listed live regions are Australia, Europe, Northeast Asia and the United States (2026-12-27, lines 13–20, 37–80).

Under /v1/merchants/{merchantAccount}/devices/{deviceId}, use POST /sync if the POS keeps the connection open awaiting a response. Use POST /async if it closes the connection to initiate another request. The Terminal API response then arrives by event-notification webhook at an endpoint you configure. GET /merchants/{merchantAccount}/connectedDevices lists connected devices. GET /merchants/{merchantAccount}/devices/{deviceId}/status checks one device’s connection. Neither check establishes payment success (2026-12-27, lines 26–35, 65–90).

> [!info] Documentation changes
> The 2026-09-15 overview listed East Asia at device-api-live-apse.adyen.com (lines 51–53, 73–74). The 2026-12-27 overview instead lists Northeast Asia at device-api-live-nea.adyen.com (lines 55–57, 76–77). Both server lists append /v1. Europe moved earlier in the list with its host unchanged (2026-09-15, lines 55–57, 76–77 and 2026-12-27, lines 51–53, 73–74). The closest-location rule, other hosts, authentication, response routing and four methods remain unchanged (both dates, lines 13–49, 59–71, 79–90). The wiki’s 2026-11-02 summary overgeneralized the path by describing both merchantAccount and deviceId as v1 targeting parameters. On both 2026-09-15 and 2026-12-27, line 87 lists connectedDevices under the merchant account alone. Only the three device-specific routes include deviceId (lines 88–90 on both dates). The revised regional listing establishes neither retirement of the earlier host nor an effective migration date.

## Related

- [[adyen]] · [[adyen-terminal-api]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 API Explorer page describes **Cloud device API v1** as a cloud transport for sending Terminal API requests to payment devices when direct local-network communication is unsuitable, plus connection checks for payment terminals or Mobile-solution devices. A POS system sends a Terminal API request to Adyen, which forwards it to the payment device. This API's cloud transport and connection status are separate from Terminal API message semantics and payment outcomes. [[adyen]] [[adyen-terminal-api]]

### Key takeaways · 2026-09-15

- Every request needs an API key with the **Cloud Device API** role in `X-API-Key`. Test and live keys come from their respective Customer Areas. For live use, the page requires choosing the geographically closest data center and live endpoint; it lists Australia, East Asia, Europe and United States base URLs.
- The v1 path uses `{merchantAccount}` and `{deviceId}` to target a merchant and payment device. A POS designed to keep its connection open while waiting for a response uses the test `POST .../sync` route. A POS designed to close its connection so it can initiate a new request uses test `POST .../async`; the Terminal API response then arrives through an event-notification webhook to a configured endpoint.
- The overview also lists `GET .../connectedDevices` and `GET .../devices/{deviceId}/status` as connection lookup routes. A connected status or transport response does not prove a Terminal API transaction succeeded, was authorized/captured, or reached reconciliation, settlement or bank receipt.
- The page supplies operation names and routing, but no request/response body schema, HTTP acceptance contract, timeout duration, retry rule, correlation field, error condition, payment reversal rule, or device-session lifecycle. Read each operation reference for its own contract.

### Detail locators · 2026-09-15

- Purpose, authentication, POS-to-Adyen-to-device flow: [[raw/adyen/api-explorer/cloud-device-api/latest/overview/2026-09-15#L5|raw lines 5–24]].
- Sync/async behavior, test URLs and event notification: [[raw/adyen/api-explorer/cloud-device-api/latest/overview/2026-09-15#L26|raw lines 26–35]].
- Live key, data center and regional servers: [[raw/adyen/api-explorer/cloud-device-api/latest/overview/2026-09-15#L37|raw lines 37–80]].
- Listed methods: [[raw/adyen/api-explorer/cloud-device-api/latest/overview/2026-09-15#L82|raw lines 82–90]].

### Related · 2026-09-15

- [[adyen-terminal-api]] — message architecture and cloud transport distinction.
- [[adyen]] — provider overview.

### Related raw API references · 2026-09-15

- The four operation paths listed in this overview are navigation only; their separate request/response references were not read for this source.

## Raw Sources

- [[raw/adyen/api-explorer/cloud-device-api/latest/overview/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/cloud-device-api/latest/overview/2026-09-15|Adyen Cloud device API v1 overview capture, 2026-09-15]]
