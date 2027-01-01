---
title: "Stripe Terminal: Design a Custom POS Integration"
type: source
date_ingested: 2026-04-24
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/designing-integration"
raw_files:
  - "stripe-terminal-designing-integration-2026-11-07.md"
  - "stripe-terminal-design-custom-pos-2025.md"
tags: [stripe, terminal, in-person, integration, architecture, pos, locations, sdks, simulated-reader]
date_updated: 2026-12-22
---

## November 2026 · terminal/designing-integration

The November 7, 2026 guide described how to choose a custom Terminal integration by country, reader and platform. It covered SDK and server-driven architectures, reader deployment constraints, regional previews and the progression from simulated testing to physical devices and launch.

> [!warning] Contradiction
> The November 7, 2026 [[source-stripe-terminal-setup-v660p#November 2026 · terminal/payments/setup-reader/v660p|V660p setup guide]] listed the V660p as generally available in the US (L11). The [[source-stripe-terminal-setup-verifone#November 2026 · terminal/payments/setup-reader/verifone|Verifone comparison]] (L11) and custom POS design guide (L903) listed it in US public preview. These captures leave US availability unresolved.

- The guide described a POS application, backend, Terminal SDK or server-driven integration, and supported reader or Tap to Pay device. The reader collected payment details, and the integration used SDK or API flows to complete the payment. JavaScript was limited to web-based POS applications with smart readers (L9–34).
- Both SDK and server-driven integrations included a simulated reader. Every reader, including a simulated one, required a Location created through the Dashboard or API before connection and specified when connecting. The guide also described physical test cards, reader registration and a launch checklist (L25–30, L73–89, L871–889).
- For M2 and WisePad 3, the Android and React Native sections listed Bluetooth or USB, while the iOS sections listed Bluetooth. All three SDK sections described online or offline operation. M2 listed contactless, chip and swipe payments. WisePad 3 listed contactless and chip payments (L49–60, L108–119, L167–178, L332–343, L391–402, L450–461).
- The server-driven paths for WisePOS E, Verifone, T600, S700 and S710 excluded mobile readers and offline payment collection. The POS connected to the merchant’s server, which called the Stripe API. Stripe updated the reader and returned the result (L849–866, L1531–1548, L1837–1852, L2144–2161, L2458–2475).
- Verifone also had Android, React Native, iOS and browser-based JavaScript SDK paths over WiFi or Ethernet. The JavaScript section linked to the network requirements. Among the Verifone models, the guide listed standalone mode only for V660p (L993–1009, L1130–1142, L1261–1273, L1392–1408).
- The Verifone notice listed P630 and UX700 as generally available in the United States. V660p and M425 were in public preview in the United States and Canada. V660p, P630 and UX700 were also in public preview in Belgium, Canada, Italy, the Netherlands, New Zealand, Norway, Poland, Spain and Sweden (L903).
- Private preview covered V660p, UX700 and P630 in Ireland, the United Kingdom, France and Australia. Singapore’s private preview covered V660p and P630 only. Ordering a Verifone reader or joining a preview required [contacting Sales](https://stripe.com/contact/sales) (L903–905).

> [!warning] Contradiction
> The earlier Terminal reader table classified US P630 and UX700 support as public preview and listed fewer preview markets. The November design guide explicitly classified both models as generally available in the United States and gave a broader country list (L903–905). These are dated descriptions and do not establish present account eligibility.

- The Android-based T600 could run a custom app and accept contactless, chip and swipe payments. It required continuous USB-C power, had no battery or dock, and supported countertop or pole mounting with a removable base and 75 × 75 mm VESA footprint. Its optional Reader Hub added wired Ethernet and two USB-A peripheral ports. The guide covered Android, React Native, iOS, JavaScript and server-driven integrations (L1584–1597, L1654–1662, L1713–1721, L1772–1784, L1837–1852).
- S700 and S710 supported custom applications or standalone mode, with optional docks. The guide identified S710 as cellular-enabled and described WiFi or Ethernet for SDK connections (L1898–1914, L2207–2224).
- Tap to Pay covered contactless payments only on compatible Android devices and iPhones over WiFi or cellular. The Android path called for checking device requirements before physical testing. React Native covered both platforms even though its [reader connection link](https://docs.stripe.com/terminal/payments/connect-reader.md?terminal-sdk-platform=ios&reader-type=tap-to-pay) selected iOS (L2512–2528, L2537–2546, L2556–2572, L2615–2629, L2641).
- On iOS, including React Native on iOS, developers had to obtain Apple’s development entitlement before simulated testing. The physical-device workflow included meeting Apple’s requirements, accepting Apple’s terms, testing with physical cards and requesting a separate publishing entitlement requiring Apple review. The native iOS instructions specified publishing after approval (L2581–2593, L2636–2645).
- The U200 notice identified a private preview and said the account shown in the capture lacked access. It offered an [access request](mailto:U200-field-test-feedback@stripe.com) or selection of another reader (L2656).

## Stripe Terminal: Design a Custom POS Integration

Architecture guide for all Terminal reader × SDK combinations. Covers integration patterns, architecture diagrams, and development workflow.

## Key Takeaways

### Architecture types by reader category

| Reader type | Integration model | Connection |
| --- | --- | --- |
| Mobile readers (M2, WisePad 3) | Terminal SDK on POS device; SDK bridges to reader | Bluetooth or USB |
| Smart readers (WisePOS E, S700, S710) | SDK on POS device talks to smart reader over LAN; reader talks to Stripe directly | WiFi or Ethernet (LAN) |
| Server-driven (S700, S710, WisePOS E, Verifone) | POS uses REST API; reader receives commands and handles payment UI independently | Internet |
| Tap to Pay (iPhone, Android) | Phone IS the reader; Terminal SDK on the phone | None (NFC) |

### Locations: required for all readers

Every Terminal reader — **including the simulated reader** — requires a Location object to be associated with it. Create one or more Locations (via Dashboard or API) before connecting any reader.

Locations represent physical places where readers operate. For mobile businesses, use a primary place of business address.

### Development workflow

1. **Simulated reader**: start with a simulated reader and simulated cards — no hardware required. Full integration verification without physical devices.
2. **Physical reader**: order reader + physical test cards → connect → test with physical test cards.
3. **Production**: deploy, ensure all real-world cases handled.

### SDK constraints by reader type

| SDK | Mobile readers (M2, WisePad 3) | Smart readers (WisePOS E, S700/S710) | Tap to Pay |
| --- | --- | --- | --- |
| iOS SDK | ✓ (M2: Bluetooth only) | ✓ | ✓ (iPhone) |
| Android SDK | ✓ (M2: BT or USB) | ✓ | ✓ (Android) |
| React Native SDK | ✓ | ✓ | ✓ |
| JavaScript SDK | – | ✓ (requires LAN/same-network) | – |
| Server-driven | – | ✓ | – |

### JavaScript SDK note

When using the JavaScript SDK with smart readers, the reader and POS app must be on the same local network. Network requirements apply.

### Tap to Pay iOS publishing

Requires Apple Publishing Entitlement + Apple app review before publishing. Market using the Tap to Pay on iPhone Marketing Guide and Toolkit.

## Relevant Wiki Pages

- [[stripe]] — Stripe company overview
- [[stripe-terminal]] — Stripe Terminal concept page

## Raw Sources

- [[raw/stripe-terminal-designing-integration-2026-11-07|terminal/designing-integration · 2026-11-07]]

- [[stripe-terminal-design-custom-pos-2025]] — verbatim custom POS design guide (all readers × all SDKs)
