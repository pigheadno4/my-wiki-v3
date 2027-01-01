---
title: "Adyen POS cloud WebSocket connection checks"
type: source
date_ingested: 2026-10-13
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/diagnostics/check-cloud-connection"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/diagnostics/check-cloud-connection/2026-12-27.md"
  - "adyen/docs/point-of-sale/diagnostics/check-cloud-connection/2026-09-15.md"
tags: [adyen, point-of-sale, terminal-api, cloud-device-api, websocket, terminal-diagnostics]
---

## Overview

For Terminal API cloud communications, Adyen must enable WebSockets for the terminals. Wi-Fi connectivity alone does not establish a live WebSocket connection. Operators can check enablement in Customer Area and verify connectivity remotely by API or on the terminal. These checks establish no payment outcome (2026-12-27, lines 19–38).

## Key takeaways

In Customer Area under Devices > Device list, reveal the WebSocket column through settings if hidden. A minus sign means disabled. Ask Adyen Support to enable WebSockets if needed (lines 28–38).

Adyen recommends Cloud device API. Both GET requests require an API key with the Cloud device API role. For an individual device or IPP Mobile app installation, check status for ONLINE or OFFLINE. The example request and response show different device IDs (lines 42–80). The merchant account’s connectedDevices list optionally filters by store and excludes offline devices (lines 82–121).

Legacy POST /connectedTerminals uses the environment-specific Terminal API host and Terminal API key. An empty uniqueTerminalIds array can indicate no connected terminals or disabled WebSockets (lines 125–147, 177–198).

On the terminal, check the cloud icon and all three Terminal API diagnostic checks. If disconnected, verify enablement, check whether the terminal was off during a remote check and restart it if powered on (lines 200–218).

> [!warning] Contradiction
> Conflict between the dated enablement instructions. On 2026-09-15, Adyen directed operators to enable WebSockets in Customer Area under Devices > Device settings > Integrations, including during recovery (lines 19, 227–234). On 2026-12-27, Adyen says it must enable WebSockets and directs operators to ask Support if disabled (lines 21, 28–38, 211–218). The earlier wiki’s self-service instruction reflects September guidance and should no longer be followed from this guide. September described a delayed Customer Area status list and a manually refreshed individual connection check (lines 30–54). December uses Customer Area to check enablement and lists API and terminal checks for live connectivity (lines 21–38). This omission does not establish that the earlier controls were removed. The 2026-10-13 wiki summary overstated the individual response evidence by presenting deviceId as a guaranteed return field. Both captures instruct readers to inspect status and only illustrate deviceId, with different IDs in the request and response examples (2026-09-15, lines 78–96, 2026-12-27, lines 62–80). The Cloud device API recommendation, legacy alternative, terminal diagnostics and power checks remain substantively unchanged (2026-09-15, lines 56–76, 98–137, 141–224, 232–234, 2026-12-27, lines 40–60, 82–121, 125–207, 216–218).

## Related

- [[adyen]] · [[adyen-terminal-api]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen Docs page explains how to inspect whether a payment terminal has a live WebSocket connection for Terminal API cloud communications: in Customer Area, through Cloud device API, through an older Terminal API endpoint, or on the physical terminal. See [[adyen]] and [[adyen-terminal-api]]. A terminal's Wi-Fi/network connection alone does not establish WebSocket connectivity; a connection check at a particular time is also not a payment request/result, local POS-to-terminal connectivity test, or proof of authorization, capture, or settlement.

### Key takeaways · 2026-09-15

- For cloud Terminal API, enable WebSockets under **Devices > Device settings > Integrations** in Customer Area. In **Devices > Device list > Terminals**, the WebSocket column shows status but can lag actual state. An individual terminal's **Cloud connection > Check connection** performs a check; its icon does not refresh automatically, so run it again for current state. A missing Cloud connection field indicates WebSockets are not enabled for that terminal.
- Adyen recommends Cloud device API for API checks. Its individual `GET /merchants/{merchantAccount}/devices/{deviceId}/status` uses an API key with the **Cloud device API role** and returns `deviceId` plus `status` (`ONLINE` or `OFFLINE`) for cloud connection. Here `deviceId` is a device-model/serial identifier for a payment device, or an app installation ID in an IPP Mobile solution; do not substitute a merchant/store ID for it. The shown host is a test-environment example and linked API Explorer uses `latest`, not a fixed API version guarantee.
- `GET /merchants/{merchantAccount}/connectedDevices` returns IDs with active cloud connections under that merchant account, optionally filtered by store; offline devices are excluded. A device's absence from this list should be read in the context of merchant/store selection and the moment checked, rather than as a permanent hardware failure or payment result.
- The older `POST /connectedTerminals` path is still described but explicitly discouraged in favor of Cloud device API. It has separate test and live Terminal API hosts, uses the Terminal API request API key, and accepts `merchantAccount` with optional `store` or terminal `uniqueTerminalId` (`POIID`). Its `uniqueTerminalIds` list includes connected terminals; an empty list can mean no live cloud connection **or** WebSockets not enabled. Keep this legacy endpoint distinct from the newer Cloud device API's `deviceId`, `status`, and `uniqueDeviceIds` fields.
- On a physical terminal, the linked Terminal API connection test asks for a cloud icon and green checks for **API enabled**, **WebSocket enabled**, and **WebSocket connection**. If a check shows no cloud connection, the page directs checking WebSockets, whether the terminal was off when checked, and restarting a powered-on terminal. These are diagnostics/recovery steps for connectivity, not evidence that a payment reached the terminal or was completed.

### Detail locators · 2026-09-15

- Cloud WebSocket requirement versus ordinary network attachment: `# Check the cloud connection`, raw lines 15–28.
- Customer Area list lag, missing setting, individual check and manual refresh: `## Check in the Customer Area`, raw lines 30–54.
- Recommended Cloud device API, individual status route and credential/ID requirements: `## Check using an API request` through `### Check the cloud connection status of an individual device`, raw lines 56–96. Connected-device list and optional store filter: lines 98–137.
- Older Terminal API `/connectedTerminals` route, environment hosts, key, request properties and ambiguous empty response: `### Old API request to check cloud connection`, raw lines 141–214.
- Terminal-side test and restore checks: `## Check on the terminal` and `## Restore the cloud connection`, raw lines 216–234.

### Related · 2026-09-15

- [[adyen]] — provider context.
- [[adyen-terminal-api]] — cloud Terminal API architecture, separately from local communications and versioned GitHub examples.

### Related raw API references · 2026-09-15

- The raw page links to Cloud device API Explorer (`latest`), Terminal API connection tests, and a separate diagnosis request. Those targets are navigation until independently read; see raw lines 58–71 and 216–240.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/diagnostics/check-cloud-connection/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/diagnostics/check-cloud-connection/2026-09-15|Adyen Docs: Check the cloud connection (2026-09-15 snapshot)]]
