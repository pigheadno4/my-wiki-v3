---
title: "Stripe Terminal: Select Your Reader"
type: source
date_ingested: 2026-04-23
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/payments/setup-reader"
raw_files:
  - "stripe-terminal-payments-setup-reader-2026-11-07.md"
  - "stripe-terminal-select-reader-2025.md"
tags: [stripe, terminal, in-person, card-reader, point-of-sale, hardware, sdks, tap-to-pay, verifone, offline-payments]
date_updated: 2026-12-22
---

## November 2026 · terminal/payments/setup-reader

The November 7, 2026 reader selection guide compared Terminal hardware and Tap to Pay by checkout environment, integration platform, payment capabilities and country. It included the T600, distinguished custom and standalone reader apps, and documented offline preview and software update requirements. The country listings reflect the captured guide and do not establish live account or device eligibility.

> [!warning] Contradiction
> For Mexico, the November 7, 2026 [[source-stripe-terminal-global-availability#November 2026 · terminal/payments/collect-card-payment/supported-card-brands|global availability guide]] marked MX as Tap to Pay only (L49–55). The reader selection guide listed the S710 and WisePad 3 in public preview there (L192–193). Physical reader eligibility remains unresolved.

- The guide recommended the continuously powered, 8-inch T600 for countertop or pole-mounted checkout, the S710 for cellular connectivity and the weatherproof Verifone UX700 for unattended kiosks. It paired the M2 with US mobile use and WisePad 3 with mobile use outside the US. The catalogue called the M2 US only. The separate historical M2 setup reference explicitly included Puerto Rico (L38–41, L51–61, L83).
- Smart readers connected to Stripe over the internet. The guide described local-network SDK communication or server-driven control through the Stripe API without a client SDK. JavaScript and server-driven integrations were limited to smart readers. Mobile readers required the iOS, Android or React Native SDK and connected over Bluetooth or Android USB. React Native was in public preview. Tap to Pay used a compatible iPhone or Android device (L49–69, L232–236).
- Paid Apps on Devices used Android or React Native on T600, S700/S710 or Verifone V660p. Public-preview standalone mode used a preinstalled Stripe app without a separate POS on S700/S710 and V660p. T600 standalone support was listed as coming soon. The private-preview Stripe Terminal mobile app was listed only for Tap to Pay (L71–73, L90–96, L237).
- All comparison columns supported contactless payments and digital wallets. Tap to Pay excluded EMV chip and magstripe, and WisePad 3 excluded magstripe. The M2 supported receipt tipping only. Tap to Pay handled tipping and input collection in the app. The complete capability matrix is at L79–99.
- Offline payments required a Terminal mobile SDK. The table listed offline support for all physical reader columns and private preview for Tap to Pay on iPhone only (L92–99).
- The US row marked only Verifone M425 as public preview and listed P630, UX700 and V660p without a preview label. Canada marked all four as public preview. V660p, UX700 and P630 had public-preview labels in BE, IT, NL, NO, ES, SE, NZ, AT, CH, CZ, DK, FI, LU, PT and PL, and private-preview labels in AU, IE, GB and FR. Singapore marked only V660p and P630 as private preview (L103–178).
- Germany listed WisePOS E and S710/S700 as smart readers. Japan listed T600 and S710/S700 and marked Android Tap to Pay as public preview. Malaysia marked iPhone Tap to Pay as public preview. Mexico marked S710, WisePad 3 and both Tap to Pay platforms as public preview. Hong Kong marked S710, T600 and WisePad 3 as public preview and listed both Tap to Pay platforms without preview labels. Gibraltar listed only Android Tap to Pay. The grouped BG, HR, CY, EE, HU, LV, LI, LT, MT, RO, SK and SI row included WisePOS E, T600, S710, WisePad 3 and both Tap to Pay platforms (L179–212).
- Connect platforms could order centrally and assign readers or enable connected accounts to order directly. The guide also pointed to automated hardware ordering and simulated-reader development. Separate links covered compatible phones, platform setup and individual device specifications (L216–222, L232–237, L239–249).
- The guide warned that Stripe readers were not liquid-proof. After liquid ingress, users had to stop using the device and let it dry thoroughly before reuse or charging. A device that still failed to operate or charge properly required replacement (L224).
- SDK integrations required a reader connection before payment processing. A reader connected to one SDK instance at a time and had to be disconnected before switching devices. Server-driven integrations managed readers through the API without an SDK connection (L253–255).
- The guide described end-to-end encryption and PCI and EMV pre-certification for Terminal readers. Readers encrypted sensitive card information so the application never handled raw card data (L9, L257–259).
- Applications had to support automatic updates. Missing a required update could prevent payment acceptance. Smart readers updated automatically when powered on, sufficiently charged and idle. For mobile readers, the SDK installed required updates automatically during connection, while the application had to trigger optional updates (L263–266).

> [!warning] Contradiction
> The earlier comparison and Terminal concept marked Tap to Pay offline payments as unsupported. The November table documented an iPhone-only private preview requiring the Terminal mobile SDK (L92–99). The earlier broad availability and Verifone preview descriptions also differ from the November model-by-country listings, including physical readers in markets previously described as Tap to Pay only (L103–212). The earlier automatic-update summary omitted the application trigger required for optional mobile reader updates (L263–266).

## Stripe Terminal: Select Your Reader

Comprehensive comparison of all Stripe Terminal readers: device categories, SDK compatibility, payment input types, features, and physical specs.

## Key Takeaways

### Reader lineup

| Reader | Category | Availability |
| --- | --- | --- |
| Stripe Reader S700/S710 | sPOS (smart POS) | GA — all supported countries |
| BBPOS WisePOS E | sPOS | GA — all supported countries |
| Stripe Reader M2 | mPOS (mobile POS) | GA — **US only** |
| BBPOS WisePad 3 | mPOS | GA — all supported countries except US |
| Tap to Pay on iPhone/Android | Software (no hardware) | GA — all supported countries |
| Verifone (V660p, UX700, P630, M425) | sPOS | Public preview (US, CA); Private preview (GB, IE, SG) |

### SDK / integration compatibility

| SDK | S700/S710 | WisePOS E | M2 | WisePad 3 | Tap to Pay | Verifone |
| --- | --- | --- | --- | --- | --- | --- |
| iOS | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Android | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| React Native (Preview) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Server-driven | ✓ | ✓ | – | – | – | ✓ |
| JavaScript | ✓ | ✓ | – | – | – | ✓ |

### Payment input support

| Input type | S700/S710 | WisePOS E | M2 | WisePad 3 | Tap to Pay | Verifone |
| --- | --- | --- | --- | --- | --- | --- |
| Contactless (NFC) + digital wallets | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| EMV chip | ✓ | ✓ | ✓ | ✓ | – | ✓ |
| Magstripe | ✓ | ✓ | ✓ | – | – | ✓ |
| Offline mode | ✓ | ✓ | ✓ | ✓ | – | ✓ |

### Additional features

| Feature | S700/S710 | WisePOS E | M2 | WisePad 3 | Tap to Pay | Verifone |
| --- | --- | --- | --- | --- | --- | --- |
| Tipping | ✓ | ✓ | Receipt only | ✓ | App-implemented | ✓ |
| On-screen input collection | ✓ | ✓ | – | – | App-implemented | ✓ |
| Custom splash screen | ✓ | ✓ | – | ✓ | – | ✓ |
| Custom POS app | ✓ (paid) | – | – | – | App-implemented | ✓ (paid) |
| Cellular | S710 only | – | – | – | – | – |

### Key physical specs

| | S700 | S710 | WisePOS E | M2 | WisePad 3 |
| --- | --- | --- | --- | --- | --- |
| Display | 5.5" IPS LCD 1920×1080 | 5.5" IPS LCD 1920×1080 | 5" IPS capacitive touch | None | 2.4" color LCD 320×240 |
| Weight | 318g | 318g | 318g | 85g | 130g |
| RAM | 4GB | 4GB | 2GB | 128kb | 128kb |
| Storage | 64GB | 64GB | 16GB | 1MB | 1MB |
| OS | Android 10 | Android 10 | Android 9 | Proprietary | Proprietary |
| Charging | USB-C / dock | USB-C / dock | Micro-USB / dock | USB-C | USB-C / dock |
| Connectivity | WiFi, Ethernet (hub) | WiFi, Ethernet (hub) | WiFi, Ethernet (dock) | Bluetooth, USB | Bluetooth 4.2, USB |
| Battery standby | 140h | 140h | 250h | 42h | 20h |

### Operational rules

- **One reader per SDK instance**: each reader connects to one SDK instance at a time. Four mobile readers in a store needs four devices running the SDK.
- **Pre-certification**: all Terminal readers are PCI/EMV pre-certified. Readers encrypt card data and return a token — raw card data never reaches your app.
- **Automatic software updates**: smart readers (S700/S710, WisePOS E) update automatically when powered on, charged, and idle. Bluetooth readers (M2, WisePad 3) update automatically on SDK connection.
- **Simulated reader**: available for development without physical hardware — no setup required.

## Relevant Wiki Pages

- [[stripe]] — Stripe company overview
- [[stripe-terminal]] — Stripe Terminal concept page

## Raw Sources

- [[raw/stripe-terminal-payments-setup-reader-2026-11-07|terminal/payments/setup-reader · 2026-11-07]]

- [[stripe-terminal-select-reader-2025]] — verbatim "Select your reader" page with full comparison tables and device specs
