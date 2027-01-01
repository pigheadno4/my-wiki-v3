---
title: "Network configuration | Adyen Docs"
type: source
date_ingested: 2026-10-13
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/design-your-integration/network-and-connectivity/network-configuration"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/design-your-integration/network-and-connectivity/network-configuration/2026-12-27.md"
  - "adyen/docs/point-of-sale/design-your-integration/network-and-connectivity/network-configuration/2026-09-15.md"
tags: [adyen, point-of-sale, terminal-api, network, local-communications, cloud-communications]
---

## Overview

The 2026-12-27 Adyen guide covers network configuration for Terminal API integrations using local or cloud communications between the merchant’s POS app, payment terminal and Adyen (lines 21–29).

## Key takeaways

Open TCP 443 to the internet and TCP 8443 on the LAN. If allowlisting is needed, permit outgoing HTTPS from POS apps and terminals to *.adyen.com and *.adyenpayments.com by DNS name. Check for IP changes at least every 60 seconds and avoid hard-coded Adyen IPs. Local communications require a shared LAN and protected POS-to-terminal traffic (lines 79–104).

Local TLS 1.0 or 1.1 prevents transaction processing on terminal software 1.81 and later. Cloud endpoints reject TLS below 1.2 (lines 49–57).

Online authorization requires a valid terminal IP. Keep terminal, DNS and router addresses all dynamic or all static. Adyen recommends unreserved DHCP for cloud and DHCP reservation or static addressing for local communications. Local integrations unable to use a DHCP server with reservation must disable DHCP and configure a static terminal IP using a subnet mask or prefix length (lines 108–128, 151–172).

For optional local IP-change webhooks, provide Support with the endpoint URL and credentials. The configured terminal sends uniqueTerminalId and new_ip when back online (lines 130–149).

Enterprise Wi-Fi requires a remote profile. Adyen recommends disabling wireless isolation for local communications (lines 198–217).

Network-related declines return UnreachableHost. Cellular failover can cover primary internet outages. Enabled offline payments are limited to local integrations, with merchants fully liable for related failed captures, chargebacks and disputes. Adyen-supplied terminals must bypass proxies (lines 219–235).

> [!info] Documentation changes
> The 2026-09-15 guide listed a subnet mask for manual static addressing (lines 149–170, especially 166). The 2026-12-27 guide lists a subnet mask or prefix length (lines 151–172, especially 168). Both require local integrations unable to use a DHCP server with reservation to disable DHCP and configure a static terminal IP (2026-09-15 lines 120–126 and 151, 2026-12-27 lines 122–128 and 153). The additional wording does not establish when terminals first supported prefix entry. The wiki summary ingested on 2026-10-13 overstated the 2026-09-15 guide by presenting firewall allowlisting and disabling wireless isolation for local communications as unconditional requirements. Both captures make allowlisting conditional on needing it (2026-09-15 lines 81–91, 2026-12-27 lines 83–93). Both recommend disabling wireless isolation for local communications and require a remote Wi-Fi profile for Enterprise encryption (2026-09-15 lines 203–211, 2026-12-27 lines 205–213). The 2026-09-15 capture already documented the September 2022 deprecation of TLS 1.0 and 1.1 with terminal software 1.81 (lines 51–55). The 2026-12-27 capture repeats the same local processing restriction and cloud TLS minimum (lines 53–57). Offline payments remain limited to local integrations, with full merchant liability for associated failed captures, chargebacks and disputes (2026-09-15 lines 225–229, 2026-12-27 lines 227–231).

## Related

- [[adyen]] · [[adyen-terminal-api]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen Docs network-configuration guide applies to a Terminal API point-of-sale integration with payment terminals. It describes network access and terminal addressing needed for the merchant POS app, terminal, and Adyen platform to communicate, with separate local/cloud considerations. It is a captured website recommendation and configuration guide, not proof that a specific store network or payment path works. See [[adyen]] and [[adyen-terminal-api]].

### Key takeaways · 2026-09-15

- The guide directs the merchant to allow **outgoing HTTPS** from POS-app and terminal IP addresses to `*.adyen.com` and `*.adyenpayments.com`, using DNS-name allowlisting that checks changing IP addresses at least every 60 seconds; Adyen says not to hard-code its IPs. It lists **tcp/443 to the internet** and **tcp/8443 on the LAN**. These are directions and scopes in the page; it does not instruct a public inbound 8443 opening. Local POS app and terminal must share a local network and protect that communication.
- Adyen says it uses TLS 1.2 for secure internet transmission. For **local** communications, terminals on software v1.81 or later cannot process transactions if the integration still uses TLS 1.0 or 1.1. The page says cloud endpoints already reject TLS below 1.2. It lists TLS 1.2 cipher choices and a local TLS-test route for qualifying non-Android terminal/software combinations; check the raw before applying a cipher or test procedure.
- A terminal needs a valid IP address for online authorization. Dynamic DHCP, DHCP reservation, and manually configured static IP are described, but the terminal IP and its DNS-server/router IP settings cannot mix dynamic and static modes; Customer Area cannot configure the terminal IP. The page **recommends** dynamic IP without reservation for cloud and DHCP reservation or static IP for local communications, with a DHCP lease of at least 24 hours if configurable.
- For local communication, a changing terminal IP risks losing the POS connection. An optional Support-enabled notification can send the new IP and `uniqueTerminalId` to a merchant endpoint so the POS can reestablish communication. The merchant supplies that endpoint URL and credentials; this is not an automatic property of every terminal installation.
- The page recommends a segmented POS network, local DNS resolving Adyen domains while honoring Adyen TTL (including 60 seconds for disaster recovery), current IDS/IPS signatures, UPS, cellular backup, and correct MTU. Its Wi-Fi guidance calls for supported WPA/WPA2 and 2.4/5 GHz access points; Enterprise encryption requires a remote Wi-Fi profile, and local communication requires disabling wireless/client isolation. A Wi-Fi association alone does not establish internet access; supported channels are region/terminal dependent.
- When connectivity causes a decline, the page names `UnreachableHost`. Cellular failover and configured offline transactions are listed as possible continuations, but **offline payments are only available for local-communication integrations** in this page and the merchant is fully liable for related failed-capture, chargeback, and dispute risk. Adyen-supplied terminals do not support proxy connections and must bypass a network proxy to reach Adyen directly.

### Detail locators · 2026-09-15

- `Network configuration` / `Requirements`, lines 15–30: Terminal API scope, local TLS version and offline limitations, optional IP-change notification setup.
- `Network communications flow`, lines 32–45: local/cloud flow headings and diagrams; diagrams give navigation/context, not a separate protocol contract.
- `Communications security`, lines 47–75: TLS 1.2 statement, v1.81 local deprecation, cloud minimum, OS/test links, and cipher list.
- `Configuring your network`, lines 77–104: outbound domain allowlist, DNS polling, ports, same-LAN and protected-local requirements, legacy serial flow control.
- `Configuring the terminal IP address` / `Recommendations`, lines 106–126: valid IP for online authorization, assignment methods, all-dynamic/all-static constraint, Customer Area limitation, local/cloud IP advice.
- `Get notified about IP address changes` / `Defining a static IP address`, lines 128–170: optional Support-mediated webhook and terminal-admin static-IP steps.
- `General networking recommendations` / `Wi-Fi recommendations`, lines 172–215: network, DNS/TTL, IDS/IPS, UPS, failover, MTU, Wi-Fi encryption/profile/isolation, and regional-channel navigation.
- `Handling loss of internet connectivity` / `Using a proxy`, lines 217–233: `UnreachableHost`, failover/offline paths, merchant offline liability, Adyen-terminal proxy limit.

### Related · 2026-09-15

- [[adyen]] — provider page.
- [[adyen-terminal-api]] — provider concept for the Terminal API POS/terminal route.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/design-your-integration/network-and-connectivity/network-configuration/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/design-your-integration/network-and-connectivity/network-configuration/2026-09-15|Network configuration (2026-09-15 snapshot)]]
