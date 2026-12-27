---
title: "Stripe Terminal: Set Up Verifone UX700"
type: source
date_ingested: 2026-04-24
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/payments/setup-reader/ux700"
raw_files:
  - "stripe-terminal-payments-setup-reader-ux700-2026-11-07.md"
  - "stripe-terminal-setup-ux700-2025.md"
tags: [stripe, terminal, in-person, card-reader, verifone, ux700, hardware, setup, ethernet, preview]
date_updated: 2026-12-22
---

## November 2026 · terminal/payments/setup-reader/ux700

The November 7, 2026 Verifone UX700 setup guide documented US general availability, expanded regional previews, integration and network requirements, unattended payments, and hardware limitations.

- The guide listed general availability in the US and public preview in Austria, Belgium, Canada, Czech Republic, Denmark, Finland, Italy, Luxembourg, the Netherlands, New Zealand, Norway, Poland, Portugal, Spain, Sweden, and Switzerland. Private preview covered France, Ireland, the United Kingdom, and Australia. Joining either preview required contacting Sales (L9–13).

> [!warning] Contradiction
> The April 24, 2026 guide listed the US and Canada in public preview and Ireland and the United Kingdom in private preview. The earlier source and Terminal hardware table retain that narrower coverage. The November guide listed the US as generally available and expanded both preview lists (L9–13). Neither guide explicitly excluded Singapore, so its omission does not establish eligibility or a change in status.

- The guide listed JavaScript, iOS, Android and React Native SDKs, with internet, LAN or handoff connections. Stripe recommended the server-driven integration, which uses the Stripe API instead of a Terminal SDK (L15–23).
- The 4-pin power cable connected to the rear 6-pin port. Using an adapter other than the one supplied by Verifone could invalidate the warranty. Settings provided access to WiFi configuration and registration pairing codes (L25–34).
- The reader communicated directly with Stripe over WiFi or Ethernet. A LAN-based SDK connection required the reader and POS application to share a local network. The server-driven POS connection used the internet. Attempting to join a new WiFi network disconnected the existing wireless connection (L45–53).
- The built-in 10/100 Ethernet port used DHCP. Connecting the cable prompted an attempt to communicate with Stripe. Ethernet took priority, and unplugging the cable restored WiFi only if configured (L55–69, L79–81).
- The guide supported unattended payments without onsite staff and linked to separate configuration guidance (L114–116, L142).
- The specifications listed Android 13, a 5.5-inch touchscreen, WiFi and Ethernet. The front and facial scanners and microphone were present but unsupported. The audio jack was supported. The security entry listed end-to-end encryption and P2PE capability, with a [PCI listing](https://listings.pcisecuritystandards.org/popups/pts_device.php?appnum=4-80102) (L118–136).

## Stripe Terminal: Set Up Verifone UX700

Setup guide for the Verifone UX700 — mains-powered Android sPOS with built-in Ethernet, in preview.

## Key Takeaways

### Availability

Public preview US/CA; private preview GB/IE only (not SG — UX700 is excluded from Singapore private preview). Contact Sales to order.

### Integration support

All 5 integrations (JS, iOS, Android, React Native, server-driven). Server-driven recommended.

### Power

- 4-pin cable into 6-pin port on back of reader
- No battery — always mains-powered; Verifone adapter required (third-party may invalidate warranty)
- No screen timeout section (battery conservation not applicable)

### Settings access

Swipe right from left edge → **Settings** → admin PIN `07139` (same as all other smart Terminal readers).

### Ethernet

Built-in 10/100 Ethernet port (no optional accessory needed — unlike V660p's Full Feature Base). Network priority: Ethernet → WiFi. DHCP.

### Default UI theme

Light. Configurable via Appearance settings.

### Language

Configurable in settings; may require device restart.

## Relevant Wiki Pages

- [[stripe]] — Stripe company overview
- [[stripe-terminal]] — Stripe Terminal concept page

## Raw Sources

- [[raw/stripe-terminal-payments-setup-reader-ux700-2026-11-07|terminal/payments/setup-reader/ux700 · 2026-11-07]]

- [[stripe-terminal-setup-ux700-2025]] — verbatim Verifone UX700 setup guide
