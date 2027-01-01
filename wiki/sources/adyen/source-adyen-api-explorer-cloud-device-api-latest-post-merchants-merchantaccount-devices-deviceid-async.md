---
title: "Adyen Cloud Device API v1: send an asynchronous Terminal API request to a device"
type: source
date_ingested: 2026-11-07
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/cloud-device-api/latest/post/merchants/(merchantAccount)/devices/(deviceId)/async"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/cloud-device-api/latest/post/merchants/(merchantAccount)/devices/(deviceId)/async/2026-12-27.md"
  - "adyen/api-explorer/cloud-device-api/latest/post/merchants/(merchantAccount)/devices/(deviceId)/async/2026-11-07.md"
tags: [adyen, cloud-device-api, terminal-api, point-of-sale, asynchronous]
---

## Overview

The 2026-12-27 Cloud Device API v1 reference describes POST /merchants/{merchantAccount}/devices/{deviceId}/async. The caller submits a JSON object containing a Terminal API request for a payment device. The caller’s API credential must have the Cloud Device API role. The reference delegates the message structure to the Terminal API request types (lines 5–15).

## Key takeaways

Both path parameters are required strings. merchantAccount identifies the merchant account. deviceId must match MessageHeader.POIID in the Terminal API request. For payment terminals, use the terminal model followed by a hyphen and serial number. For a Mobile solution, use the SDK installation ID (lines 34–40).

Adyen returns HTTP 200 OK when the device is online and its backend has sent the request. The actual Terminal API response arrives separately through an event notification webhook. HTTP 200 alone cannot establish payment success. HTTP 308 indicates that the resource is in a different region (lines 11 and 42–49).

The reference lists a test server and live v1 servers for Australia, Europe, Northeast Asia and the United States (lines 17–32).

> [!info] Documentation changes
> The 2026-11-07 reference listed East Asia at device-api-live-apse.adyen.com/v1 (lines 25–26). The 2026-12-27 reference instead lists Northeast Asia at device-api-live-nea.adyen.com/v1 (lines 28–29). The November wiki’s East Asia entry accurately described its capture but does not establish the December destination. Europe moved within the list without a URL change. The test, Australia and United States entries also remain unchanged (both captures, lines 17–32). The November response section listed only 200 Success (lines 42–45). December retains that entry and adds 308 for a resource in another region (lines 42–49). Both captures describe the same operation, credential role, JSON request, device identification rules, example and asynchronous result channel (lines 5–15 and 34–40). The changes do not establish endpoint retirement, account migration, automatic redirection or when runtime behavior changed.

## Related

- [[adyen]] · [[adyen-terminal-api]]

## Historical snapshot · 2026-11-07

The following summary and its line numbers refer to the 2026-11-07 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-07

This captured Cloud Device API v1 reference describes `POST /merchants/{merchantAccount}/devices/{deviceId}/async`: it sends a JSON Terminal API request to a payment device and delivers the actual Terminal API response later as an event notification webhook. The caller's API credential needs the Cloud Device API role. [[adyen]] [[adyen-terminal-api]]

### Key takeaways · 2026-11-07

- The required path values identify the merchant account and destination device. `deviceId` must match the Terminal API request's `MessageHeader.POIID`: use a model–serial terminal ID for a payment terminal or the SDK installation ID for a Mobile solution.
- HTTP `200 OK` means the device is online and Adyen's backend has sent the request. It is not the Terminal API result or proof of a successful payment; that result is delivered to the event notification endpoint.
- The captured server list includes test and separate live regional v1 endpoints for Australia, East Asia, Europe and the United States.

### Detail locators · 2026-11-07

- Request purpose, JSON body shape, role and asynchronous result route: raw lines 5–15. The body schema is delegated to Terminal API request types; this page does not enumerate body properties.
- Test/live server URLs: raw lines 17–32. Required path parameters and device identity: raw lines 34–40. `200 Success` response section: raw lines 42–45; it lists no response fields.

### Related · 2026-11-07

- [[adyen-terminal-api]] — Terminal API message structure and cloud transport context.

## Raw Sources

- [[raw/adyen/api-explorer/cloud-device-api/latest/post/merchants/(merchantAccount)/devices/(deviceId)/async/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/cloud-device-api/latest/post/merchants/(merchantAccount)/devices/(deviceId)/async/2026-11-07|Cloud Device API asynchronous device request, captured 2026-11-07]]
