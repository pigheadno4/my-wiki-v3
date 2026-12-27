---
title: "Stripe Terminal: Set Up Verifone V660p"
type: source
date_ingested: 2026-04-24
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/payments/setup-reader/v660p"
raw_files:
  - "stripe-terminal-payments-setup-reader-v660p-2026-11-07.md"
  - "stripe-terminal-setup-v660p-2025.md"
tags: [stripe, terminal, in-person, card-reader, verifone, v660p, hardware, setup, ethernet, preview]
date_updated: 2026-12-22
---

## November 2026 · terminal/payments/setup-reader/v660p

The November 7, 2026 Verifone V660p setup guide listed general availability in the United States, public preview in 16 markets and private preview in five. It covered compatible integrations, charging, network switching and Android 13 hardware specifications.

> [!warning] Contradiction
> The November 7, 2026 V660p setup guide listed the V660p as generally available in the US (L11). The [[source-stripe-terminal-setup-verifone#November 2026 · terminal/payments/setup-reader/verifone|Verifone comparison]] (L11) and [[source-stripe-terminal-design-custom-pos#November 2026 · terminal/designing-integration|custom POS design guide]] (L903) listed it in US public preview. These captures leave US availability unresolved.

> [!warning] Contradiction
> The April 24, 2026 guide and the Terminal hardware summary listed the US in public preview. The November guide listed it as generally available and expanded both preview lists (L11–13). The November guide also gave different active-use estimates in its operating instructions and specifications (L36, L128–136).

- Public preview covered Austria, Belgium, Canada, the Czech Republic, Denmark, Finland, Italy, Luxembourg, the Netherlands, New Zealand, Norway, Poland, Portugal, Spain, Sweden and Switzerland. Private preview covered Australia, France, Ireland, Singapore and the United Kingdom. Stripe directed readers to [Sales](https://stripe.com/contact/sales) to order or join a preview (L11–13).
- The guide listed JavaScript, iOS, Android and React Native SDKs and recommended the [server-driven integration](https://docs.stripe.com/terminal/payments/setup-integration.md?terminal-sdk-platform=server-driven), which uses the Stripe API. Reader software communicated directly with Stripe. The POS used the internet for server-driven communication or shared the reader’s local network for SDK communication over LAN. The introduction also named internet and handoff modes for the SDK without explaining handoff implementation (L15–23, L57–59).
- The reader required 11 W. Stripe recommended Verifone adapters and cables because alternatives could cause inadequate charging or other failures and invalidate the warranty. The warning about permanent capacity loss applied to extended periods below 10% charge. Stripe advised leaving the reader powered on and plugged in when idle for automatic updates (L27–36).
- Initial charging instructions specified eight hours before first use. The specifications listed three hours to charge. The operating instructions estimated about 10 hours on a full charge, while the table estimated 12 hours of active use. Standby could last up to 72 hours. Battery life varied with settings and deployed features (L32–36, L128–136).
- Attempting to join another WiFi network disconnected the existing wireless connection. Wired 10/100 Ethernet required the separately sold Full Feature Base, which also provided two USB-A peripheral ports. The guide covered barrel-connector power, charging and Ethernet indicators, and DHCP address assignment (L63–82).
- Docking with an Ethernet cable connected switched the reader to Ethernet when possible. Undocking restored the configured WiFi connection. Docking without an Ethernet cable kept the reader on WiFi. WiFi management remained available while docked (L89–93).
- Settings and registration codes appear at L38–49, the one-hour default off-power screen timeout at L51–53, theme selection at L95–120 and language changes that might require a restart at L122–124.
- The hardware table listed Android 13, a 5.5-inch 720 × 1440 touchscreen, a 5,000 mAh battery, 2 GB RAM and 32 GB storage. Both cameras were present but unsupported. The security row specified end-to-end encryption and P2PE capability and linked the [PCI listing](https://listings.pcisecuritystandards.org/popups/pts_device.php?appnum=4-30568) (L128–145).

## Stripe Terminal: Set Up Verifone V660p

Setup guide for the Verifone V660p — Android sPOS with battery, in preview.

## Key Takeaways

### Availability

Public preview US/CA; private preview GB/IE/SG. Contact Sales to order.

### Integration support

All 5 integrations (JS, iOS, Android, React Native, server-driven). Server-driven recommended.

### Power and battery

- Requires **11W** (vs S700's 12W)
- **Charge 8 hours before initial use**
- **Do not let battery fall below 10%** — can permanently reduce capacity
- ~10h active use / 72h standby
- Leave plugged in when idle for automatic software updates

### Settings access

Swipe right from left edge → **Settings** → admin PIN `07139` (same as S700/WisePOS E).

### Default UI theme

Light (same as S700/S710).

### Ethernet

Via optional **Full Feature Base** (sold separately via Dashboard):
- 10/100 Ethernet + 2× USB-A for peripherals
- Barrel connector power (use included V660p adapter)
- Network priority: Ethernet → WiFi; DHCP

### Network architecture

Smart reader: firmware talks directly to Stripe. POS app connects via LAN (SDK) or internet (server-driven).

### Screen timeout

1 hour off charger (same as S700/WisePOS E). Configurable via Appearance settings.

### Language

Configurable in settings; may require device restart.

## Relevant Wiki Pages

- [[stripe]] — Stripe company overview
- [[stripe-terminal]] — Stripe Terminal concept page

## Raw Sources

- [[raw/stripe-terminal-payments-setup-reader-v660p-2026-11-07|terminal/payments/setup-reader/v660p · 2026-11-07]]

- [[stripe-terminal-setup-v660p-2025]] — verbatim Verifone V660p setup guide
