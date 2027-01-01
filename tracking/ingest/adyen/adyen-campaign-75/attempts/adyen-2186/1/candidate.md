---
title: "Choose an integration architecture | Adyen Docs"
type: source
date_ingested: 2026-10-13
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/design-your-integration/choose-your-architecture"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/design-your-integration/choose-your-architecture/2026-12-27.md"
  - "adyen/docs/point-of-sale/design-your-integration/choose-your-architecture/2026-09-15.md"
tags: [adyen, point-of-sale, terminal-api, local-communications, cloud-communications]
---

## Overview

Adyen’s 2026-12-27 guide helps merchants choose how their POS sends Terminal API payment requests to Adyen terminals. Local requests go directly over the local network. Cloud requests go through the Adyen payments platform over the internet. The shopper completes the transaction at the terminal (lines 23–38, 53).

## Key takeaways

Local payments return synchronous results. For direct IP requests, the terminal accepts POST on /nexo at port 8443. An Android POS app installed on the terminal can use localhost or 127.0.0.1. To protect local communications, add Adyen’s certificate to the POS app and encrypt messages (lines 38–49).

Cloud results can be synchronous or asynchronous. The /sync and /async URLs shown cover tests in all locations. Include merchantAccount and deviceId in the path and match deviceId to MessageHeader.POIID. Adyen strongly recommends that existing terminal-api endpoint users migrate to device-api (lines 53–70).

Adyen recommends local communication for offline processing, unattended use or a POS without cloud support. Cloud communication cannot process offline EMV or Store-and-forward transactions. For standalone fallback, configure standalone use on individual integrated terminals and enable offline payments on those terminals (lines 87–97, 134–142).

For a cloud POS without offline needs, Adyen recommends cloud communication for continuously powered terminals and advises seeking an assessment for portable use. The merchant’s network team or provider must handle on-site configuration and troubleshooting (lines 99–132, 144–158).

> [!info] Documentation changes
> On 2026-09-15, line 91 suggested adding standalone terminals or setting up a secondary local integration on some terminals. On 2026-12-27, line 91 instead describes configuring standalone use on individual integrated terminals and enabling offline payments on them. The omission of the secondary local option does not establish its withdrawal. Both captures retain cellular failover as a backup and distinguish local offline support from the cloud integration’s inability to process offline EMV or Store-and-forward transactions (lines 89–95 in each). The 2026-09-15 wiki summary at line 22 overstated the scope of the portable-terminal assessment. Both captures place that advice under a cloud-based POS with no offline requirement (2026-09-15 and 2026-12-27, lines 99–128). Both already strongly recommend migration from old terminal-api cloud endpoints to device-api and link to the same deprecated-endpoints fragment. Neither line 70 explicitly declares an operation deprecated or dates a deprecation.

## Related

- [[adyen]] · [[adyen-terminal-api]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen Docs architecture guide helps a merchant choose local or cloud communication for a point-of-sale system integrated with Adyen payment terminals through Terminal API. The choice determines whether the POS sends Terminal API requests directly to a terminal on the local network or through the Adyen payments platform over the internet. It also points to standalone terminals for merchants that do not need a full API integration. See [[adyen]] and [[adyen-terminal-api]].

### Key takeaways · 2026-09-15

- In local communication, the POS sends a request to the terminal's IP address over the local network and receives the payment result synchronously. For direct requests, the terminal listens for POST on `/nexo` at port 8443; an Android POS app installed on the terminal can use localhost or 127.0.0.1. Adyen advises a DHCP reservation or static terminal IP and requires the POS app to add Adyen's certificate and encrypt local messages.
- In cloud communication, the POS sends Terminal API requests to an Adyen platform endpoint that forwards them to the terminal. The integration can choose synchronous or asynchronous results. The listed `device-api-test.adyen.com` `/sync` and `/async` URLs are **test** endpoints; they use `merchantAccount` and `deviceId` path parameters, and `deviceId` must match the message header's `POIID`. This snapshot does not supply a live endpoint.
- The guide strongly recommends migrating existing legacy `terminal-api` cloud endpoints to `device-api` endpoints. Its linked migration page is navigation, not reviewed evidence for migration procedure or endpoint availability. This website snapshot does not establish a GitHub client or SDK version.
- The decision tree says local integration supports offline EMV and Store-and-forward processing, while cloud integration does not; loss of internet prevents transactions through that cloud integration. Adyen suggests standalone terminals, a secondary local integration, or cellular failover as possible fallbacks. Offline capability and successful payment execution in a particular deployment are not demonstrated by this page.
- Architecture selection depends on POS cloud support, terminal use and power, offline needs, network quality, and local network expertise. The tree recommends local communication for unattended terminals, and advises contacting Adyen to assess cloud use with portable or battery-powered terminals. The location's network team or provider must be able to configure and troubleshoot its network; Adyen says it cannot support network issues at the physical location.

### Detail locators · 2026-09-15

- `Choose an integration architecture`, lines 19–26: standalone alternative, Terminal API architecture choice, local versus cloud path.
- `Local communications`, lines 36–49: synchronous local flow; POST `/nexo` port 8443; Android on-terminal localhost option; stable IP and certificate/encryption guidance.
- `Cloud communications` and `Test endpoints`, lines 51–70: platform forwarding; result mode; test URL table; `deviceId`/`POIID` condition; legacy endpoint migration recommendation.
- `Choosing between cloud and local` / `Decision tree`, lines 72–142: selection criteria, offline distinction, fallback suggestions, cloud POS and terminal-use branches, unattended recommendation.
- `Technical know-how`, lines 144–158: local versus cloud IP guidance, DHCP lease suggestion, and on-site network support boundary.
- `Next steps`, lines 160–168: links to the separate local and cloud implementation guides; those targets were not read for this entry.

### Related · 2026-09-15

- [[adyen]] — provider page.
- [[adyen-terminal-api]] — provider concept for the Terminal API message surface and source routes.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/design-your-integration/choose-your-architecture/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/design-your-integration/choose-your-architecture/2026-09-15|Adyen architecture choice guide (2026-09-15 snapshot)]]
