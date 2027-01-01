---
title: "Adyen payment-terminal connection tests"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/pos-troubleshooting/connection-tests"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/pos-troubleshooting/connection-tests/2026-12-27.md"
  - "adyen/docs/point-of-sale/pos-troubleshooting/connection-tests/2026-09-15.md"
tags: [adyen, point-of-sale, payment-terminals, diagnostics, terminal-api, connectivity]
---

## Overview

Adyen’s 2026-12-27 guide covers on-device connection tests for non-legacy standalone and POS-integrated Terminal API payment terminals. The tests check connectivity at test time and do not establish payment authorization or settlement (lines 19–39).

## Key takeaways

Check the Wi-Fi icon when using Wi-Fi and the cloud icon for cloud Terminal API integrations. Run PSP connection, Terminal API and Endpoints under Settings > Diagnostics. Non-Android terminals using the old menu use Admin > Network > Diagnostics. A failed step also marks subsequent steps failed (lines 43–62, 70, 86, 119).

For PSP negotiation failure, wait if a gateway is inspecting TLS. Adyen recommends bypassing inspection of its domains. For another cause, contact Adyen immediately. Ignore a PSP Receiving data cross only on first connection with an overall No Error result. Otherwise contact your network or IT team (lines 74–80).

For API enabled failure, enable Terminal API in Customer Area under Devices > Device settings > Integrations. For cloud WebSocket enabled failure, ask Adyen Support to enable WebSockets. Local integrations can ignore WebSocket results. POS-to-terminal TLS details apply only to local integrations (lines 84–104).

Endpoints checks four URLs and displays MTU. A Negotiating failure may indicate updated certificates or compromise. Contact Adyen immediately (lines 108–129).

> [!warning] Contradiction
> Conflict. For a failed cloud WebSocket enabled check, the 2026-09-15 guide directed the operator to enable WebSockets in Customer Area under Devices > Device settings > Integrations (lines 84–91). The 2026-12-27 guide directs the operator to ask Adyen Support to enable them (lines 84–91). Both WebSocket links point to the test Customer Area. Neither capture establishes a production permissions change or its effective date. Both retain the separate Terminal API enablement route, distinguish WebSocket connection failure from enablement failure and allow local integrations to ignore WebSocket results (2026-09-15 lines 84–92 and 2026-12-27 lines 84–92). The 2026-10-14 wiki summary overstated the ability to diagnose the first failing step from the display (wiki line 18). Both captures say a failed test can show every step as failed, while the individual test sections say later steps also receive failure marks. The marks alone may therefore conceal the original failure (2026-09-15 lines 61–62, 70, 86, 119 and 2026-12-27 lines 61–62, 70, 86, 119).

## Related

- [[adyen]] · [[adyen-payment-terminals]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's terminal-run connection-test guide, captured 2026-09-15, explains **PSP connection**, **Terminal API**, local-communications TLS information and four-URL **Endpoints** diagnostics for non-legacy physical payment terminals. Its stated scope includes standalone terminals and Terminal API integrations with a POS system; some checks apply only to local or cloud communications. This routes through [[adyen-payment-terminals]] with [[adyen-terminal-api]] for the integrated transport boundary. A successful test shows the checked connection at that time, not payment authorization, settlement or continued availability.

### Key takeaways · 2026-09-15

- On the terminal, check the Wi-Fi icon when Wi-Fi is used and the cloud icon for cloud Terminal API integrations, then open **Settings > Diagnostics** for PSP connection, Terminal API and Endpoints. Non-Android terminals on the **old menu structure** instead use **Admin > Network > Diagnostics**. Android terminals show **Successful** or **Failed**; old-menu non-Android terminals use green checks/red crosses. A failed step also marks all subsequent steps failed, so diagnose the first failing step rather than interpreting every later cross as a separate cause.
- **PSP connection** tests the terminal's path to Adyen's payments platform: DNS lookup, network connection, TLS negotiation, outbound writing and inbound receiving. Lookup failure points to DNS; connection or data failures point to network/router/firewall issues for the merchant network team. A TLS negotiation failure may involve inspection by a security gateway or another issue; the guide says to wait for inspection, recommends bypassing inspection of Adyen domains, and says to contact Adyen immediately for the other problem. The special first-connection case allows a red **Receiving data** cross to be ignored only when the **overall PSP result is No Error**.
- **Terminal API** checks whether the API is enabled and, for cloud, whether WebSockets are enabled and connected. The guide gives Customer Area device-setting routes for enabling Terminal API and WebSockets. For integrated terminals using **local** communications, ignore WebSocket test results. The TLS version, cipher and POS-to-terminal URL fields in this diagnostic are **local-communications TLS information**; they do not apply to cloud-integrated or standalone terminals.
- **Endpoints** tests the terminal's Sync URL (refunds/cancellations), Config URL (configuration), PAL URL (requests) and Firmware URL (software), and shows the terminal's MTU. Failures in lookup, connection, writing or receiving are network checks. For an Endpoints **Negotiating** failure, the guide names changed certificates or possible compromise and directs immediate Adyen contact; do not treat it as a routine safe retry. These tests describe terminal connectivity, not a payment result.

### Detail locators · 2026-09-15

- Raw `# Run connection tests from the terminal` and `## Requirements` (lines 15–39): tested links, standalone versus Terminal API scope, non-legacy hardware and local/cloud limits. This snapshot does not identify a specific model or current installed software version.
- Raw `## Run diagnostic connection tests from a terminal` (lines 41–64): menu paths, status presentation and failed-step cascade. The menu variation is qualified by Android versus non-Android **old menu structure**, not all non-Android terminals.
- Raw `## PSP connection test` (lines 66–80): five network/TLS stages, escalation, and first-connection **No Error** exception for Receiving data.
- Raw `## Terminal API test` and `## Local communications TLS test` (lines 82–104): cloud WebSocket versus local distinction, configuration route and local-only TLS fields.
- Raw `## Endpoints test` (lines 106–129): four URL purposes, MTU, per-URL checks and urgent Negotiating warning. `## See also` (lines 131–135) provides navigation to separate diagnosis, network and certificate pages; these links alone do not establish their details.

### Related · 2026-09-15

- [[adyen-payment-terminals]] — physical-terminal operations and model manuals.
- [[adyen-terminal-api]] — local/cloud POS messaging and outcome boundary.
- [[adyen-terminal-management]] — Customer Area device settings and fleet administration.
- [[adyen]] — provider context.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/pos-troubleshooting/connection-tests/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/pos-troubleshooting/connection-tests/2026-09-15|Terminal connection tests, fetched 2026-09-15]]
