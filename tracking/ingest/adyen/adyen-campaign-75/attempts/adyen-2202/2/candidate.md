---
title: "Adyen Wi-Fi Profiles for Payment Terminals"
type: source
date_ingested: 2026-10-13
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/design-your-integration/network-and-connectivity/wi-fi-profiles"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/design-your-integration/network-and-connectivity/wi-fi-profiles/2026-12-27.md"
  - "adyen/docs/point-of-sale/design-your-integration/network-and-connectivity/wi-fi-profiles/2026-09-15.md"
tags: [adyen, point-of-sale, payment-terminals, wifi, terminal-management, management-api]
---

## Overview

Adyen’s 2026-12-27 guide covers Wi-Fi-capable payment terminals in Terminal API and standalone solutions. Merchants can configure WPA/WPA2 Personal PSK locally or remotely. WPA/WPA2 Enterprise requires a remote EAP-PEAP or EAP-TLS profile managed through the Customer Area or Management API (lines 19–35, 50–94).

## Key takeaways

Both Enterprise types need the RADIUS server’s CA root. PEAP uses server-side certificates and matching MS-CHAP credentials. TLS adds a terminal client certificate and key. Merchants planning Customer Area TLS setup should contact Adyen Support and ask their account manager to expose the hidden option. Android terminals require Hidden SSID. Enterprise Customer Area setup requires an FQDN matching the RADIUS certificate’s common name on Android 11 or later (lines 37–48, 86–90, 104–146, 167–220, 270).

API credentials require Management API—Terminal Advanced settings read and write. Merchants can optionally GET existing settings and PATCH /terminalSettings at company, merchant, store or terminal level to create or update profiles. Check inheritance before removal (lines 291–336).

For first use with a configured remote profile, the operator provides temporary internet access and boards the terminal. The terminal retrieves its configuration, including the profile, and reconnects using those settings. Check the network’s Added field to verify profile origin. Update timing and manual instructions are referenced separately (lines 3387–3419).

Merchants can stage replacement certificates under the same SSID and enable expiry reminders. Expired certificates or unsuitable security protocols can block Enterprise Wi-Fi authentication through the affected configuration (lines 3421–3465).

> [!warning] Contradiction
> Conflict identified by the wiki within both captures concerns certificate scope. The general expiry paragraphs describe certificates for server validation and client authentication across Enterprise profiles. The profile-specific instructions specify server-side certificates alone for PEAP and both server-side and client-side certificates for TLS (2026-09-15 lines 84–88, 303–313, 1887 and 2026-12-27 lines 86–90, 305–315, 3443).
>
> The 2026-10-13 wiki summary overstated two points. Its blanket claim that expired Enterprise certificates prevent Wi-Fi connection overlooked alternative configurations. Expiry blocks authentication through the affected configuration, but another configured node for the same SSID may work. Its statement that the terminal reuses the last successful node also implied too much certainty. The terminal starts with that node on its next connection attempt and tries available nodes in turn if it fails. Successful reuse is not guaranteed (2026-09-15 lines 1874–1889 and 2026-12-27 lines 3430–3445).
>
> The 2026-09-15 guide explicitly described regular automatic maintenance and manual Admin menu Config > Update for boarded terminals (lines 1846–1850). The 2026-12-27 guide refers readers to separate configuration guidance for application timing and manual initiation (lines 3401–3406). This establishes neither removal of automatic maintenance nor continued availability of that exact menu path. Both captures retain temporary internet access for first use with a configured remote profile, retrieval during boarding and on-terminal verification (2026-09-15 lines 1834–1844, 1852–1863 and 2026-12-27 lines 3389–3399, 3408–3419).
>
> December separates the three profile types’ TEST examples into latest and earlier SDK versions while retaining the store-level Management API v3 PATCH examples (2026-09-15 lines 364–377, 891–904, 1452–1465 and 2026-12-27 lines 366–381, 909–922, 1436–1451, 2027–2040, 2588–2603, 3007–3020). The Wi-Fi connection timeout remains an integer measured in seconds with a minimum of zero. Neither capture specifies a default, an explicit Cancel action or a payment outcome for that setting (2026-09-15 lines 326–332 and 2026-12-27 lines 328–334).

## Related

- [[adyen]] · [[adyen-terminal-api]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen Docs guide explains how a Wi-Fi-capable Adyen payment terminal obtains network settings from a local or remote Wi-Fi profile. It covers Terminal API and standalone POS solutions, remote setup in the Customer Area or through Management API terminal settings, terminal loading and verification, and certificate/network maintenance. This is a 2026-09-15 webpage snapshot with a 2020-10-28 `last_modified` field; its API code snippets name separate, older language-library versions and use TEST endpoints or clients. They are examples of this guide, not current GitHub SDK contracts or evidence of deployed connectivity.

### Key takeaways · 2026-09-15

- Local profiles are managed on the terminal and support WPA/WPA2 Personal; Enterprise EAP-PEAP and EAP-TLS require a centrally managed remote profile. Remote profiles also support Personal PSK. Match the profile and company, merchant, store or terminal setting level to the actual network and account structure.
- For Customer Area setup, the guide covers Personal PSK and Enterprise EAP-PEAP/EAP-TLS. Enterprise profiles require the relevant RADIUS CA certificate; EAP-TLS also needs a terminal client certificate and key, and its Customer Area creation option is available on demand through the Adyen account manager. Android terminal fields have model/OS qualifications: `Hidden SSID` is mandatory for Android terminals in the guide, while `Domain Suffix` applies to Android 11 or higher for Enterprise profiles.
- API automation uses the **Management API**, with the `Management API—Terminal Advanced settings read and write` role, to GET or PATCH `/terminalSettings` at company, merchant, store or terminal level. These are sensitive settings because they affect Terminal API communication. Before removing settings, inspect what the next higher level will supply through inheritance. The guide says an outdated profile can be removed, but does not spell out a deletion request; do not infer deletion semantics from its create/update PATCH examples.
- A terminal needs temporary internet access before first boarding to retrieve its remote profile; boarded terminals receive changes through automatic maintenance or a manual **Config > Update**. The on-terminal **Network > Wi-Fi > Added** field distinguishes `via CA` from `local on device`. Profile nodes with different credentials or certificates can share an SSID; the terminal tries them in turn and reuses the last successful node on its next connection.
- Expired Enterprise certificates prevent Wi-Fi connection. The guide offers Customer Area expiry lookup and optional email reminders, and warns that unsuitable cryptographic protocols can block EAP-PEAP/EAP-TLS terminals from connecting to process transactions. Treat its listed cryptographic parameters as source-specific guidance to verify before applying; do not silently rewrite the raw's RSA key-size wording.

### Detail locators · 2026-09-15

- `## Requirements` and `## Wi-Fi network and profile types` — integration/hardware prerequisites, Personal versus Enterprise support, local/remote distinction, profile types and account/store scope.
- `## Set up Wi-Fi profiles in the Customer Area` — tab-specific Personal PSK, EAP-PEAP and EAP-TLS setup; certificate formats, Android fields, preferred band, Create then Save.
- `## Set up Wi-Fi profiles using API calls` — Management API role, inheritance warning, four `/terminalSettings` levels, `wifiProfiles` settings/profile tables, Base64 certificate objects and TEST code examples. The examples list Java 25.0.0, PHP 17.4.0, .NET 14.3.0, Node 16.2.0, Go 9.2.0, Python 12.2.0 and Ruby 9.2.0; use their exact tab before copying a snippet.
- `## Load profiles on the terminal` — temporary first-use connection, boarding, maintenance/manual update and on-device verification.
- `## Manage changes using multiple-node Wi-Fi profiles`, `## Know when certificates expire`, `## Security recommendations` — staged same-SSID changes, expiry reminders and connection-blocking security conditions.

### Related · 2026-09-15

- Company: [[adyen]]
- POS message/API boundary: [[adyen-terminal-api]] — Terminal API carries POS messages; this guide's remote Wi-Fi administration uses Management API.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/design-your-integration/network-and-connectivity/wi-fi-profiles/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/design-your-integration/network-and-connectivity/wi-fi-profiles/2026-09-15|2026-09-15 Adyen Wi-Fi profiles guide snapshot]]
