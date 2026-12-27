---
title: "Stripe Terminal: Terminal Network Requirements"
type: source
date_ingested: 2026-04-24
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/network-requirements"
raw_files:
  - "stripe-terminal-network-requirements-2026-11-07.md"
  - "stripe-terminal-network-requirements-2025.md"
tags: [stripe, terminal, in-person, network, wifi, ethernet, ipv4, dns, troubleshooting, browser]
date_updated: 2026-12-22
---

## November 2026 · terminal/network-requirements

The November 7, 2026 guide described network requirements and troubleshooting for Terminal mobile and smart readers. It distinguished local SDK connections from server-driven integrations and documented browser permissions for the JavaScript SDK.

> [!warning] Contradiction
> The earlier guide and Terminal concept warned against simultaneous WiFi and Ethernet generally. The November guide limited the instability and intermittent downtime warning to SDK integrations where the POS connects locally to the reader. It explicitly allowed server-driven readers to use both connections because they communicate directly with Stripe over the internet. A WiFi reader could also use a dock with Ethernet disconnected (L43–45).

- The M2 and WisePad 3 relied on the POS device for internet access to Stripe and required an environment free of disruptive Bluetooth interference. The smart-reader list named the S700/S710 and WisePOS E, which connected directly to the network. The earlier P400 encryption restriction remains historical (L15–32, L46–47).
- Smart readers required IPv4 support and a private IP address. IPv6-only networks were unsupported. Some readers could use IPv6 through DHCP with an IPv4 address also assigned. IPv6 did not support changes to advanced settings such as static IP, router, subnet mask or DNS. Both reader and POS needed access to Stripe (L38–42).
- WiFi required password protection and WPA/WPA2/WPA3-Personal or WPA2/WPA3 EAP-PEAP Enterprise encryption. WiFi 6 was unsupported. Ethernet networks had to support 10/100 devices. Dynamic addressing had to preserve the reader’s IP for at least a full workday. Any session limits, including idle limits, had the same minimum duration (L46–50).
- For a Terminal SDK running on a separate POS device, the reader and POS had to share a local network and communicate directly. POS DNS had to resolve internet-routable hostnames to local addresses. The guide gave the DNS test, alternative resolvers, wired-to-wireless isolation check and ping test at L74–77 (requirements at L51–54).
- Network operation and troubleshooting remained the operator’s responsibility. Stripe offered basic network help and recommended experienced personnel on site when problems arose. Testing another network and internet connection helped distinguish local network problems from integration issues (L58–77). Built-in reader diagnostics are described at L34.
- For JavaScript SDK connections, Chrome 142 and later prompted for local network access per site. The guide described granting access and refreshing the page at L81–95. Firefox, macOS app permissions and extension checks appear at L121–136.
- Only if Chrome still failed after permission was granted did the guide identify a possible macOS bug and describe clearing the local network permissions database. The procedure mounted the Data volume in Recovery mode and deleted both `com.apple.networkextension.plist` and `com.apple.networkextension.uuidcache.plist` under `/Volumes/Data/Library/Preferences/`. After reboot and login, it called for confirming that **Privacy & Security > Local Network** had no entries before retrying the failed operation in Chrome (L97–119).

## Stripe Terminal: Terminal Network Requirements

Network requirements for mobile readers and smart readers, plus troubleshooting guide.

## Key Takeaways

### Mobile readers (M2, WisePad 3)

- POS device must have internet access to Stripe's infrastructure
- 2.4GHz Bluetooth interference (e.g., microwaves) can disrupt connection

### Smart reader network requirements

- **IPv4 required** — IPv6-only networks not supported; mixed IPv4/IPv6 works only if IPv4 address assigned
- Private IP address required (not public)
- **WiFi and Ethernet simultaneously = unstable** — use one or the other
- **WiFi 6 (802.11ax) not supported**
- WiFi encryption: WPA/WPA2/WPA3-Personal or WPA2/WPA3 EAP-PEAP Enterprise; must be password-protected
  - Verifone P400: only WPA-Personal or WPA2-Personal
- Ethernet: 10/100 only
- DHCP: readers must retain same IP for at least one full workday
- Session length: minimum one full workday (including idle sessions)

- [[source-stripe-ips]] — Dated Stripe domain and address reference for API DNS, additive Terminal allowlisting and webhook origin.

### SDK + smart reader (separate POS device) additional requirements

- Reader and POS device must be on the **same local network**
- Devices must be able to communicate **directly** (no WiFi-to-Ethernet client isolation)
- POS device DNS must resolve internet-routable hostnames to local IP addresses

### DNS troubleshooting test

Resolve `10-42-42-42.test.device.stripe-terminal-local-reader.net` — it should return `10.42.42.42`. If not, switch POS device DNS to:
- Cloudflare: `1.1.1.1` and `1.0.0.1`
- Google: `8.8.8.8` and `8.8.4.4`

### Browser local network access (JS SDK)

- Chrome 142+: explicit permission required per site → Site Settings → Local Network → Allow
- macOS Chrome bug: if permission granted but still blocked, delete `com.apple.networkextension.plist` in Recovery mode
- Firefox: similar LNA restrictions; see Firefox support docs
- macOS: confirm browser listed under System Settings → Privacy & Security → Local Network
- Extensions: test in incognito to rule out extension interference

### Troubleshooting methodology

1. Test on a different network (mobile hotspot) to isolate network vs. code issue
2. If network-specific: check firewall, try Ethernet vs WiFi, check WiFi signal strength, ping reader IP, check router WiFi↔Ethernet isolation setting

## Relevant Wiki Pages

- [[stripe]] — Stripe company overview
- [[stripe-terminal]] — Stripe Terminal concept page

## Raw Sources

- [[raw/stripe-terminal-network-requirements-2026-11-07|terminal/network-requirements · 2026-11-07]]

- [[stripe-terminal-network-requirements-2025]] — verbatim Terminal network requirements and troubleshooting guide
