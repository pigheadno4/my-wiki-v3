<!-- Source URL: https://docs.stripe.com/terminal/payments/setup-reader/verifone -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Set up Verifone readers

Learn how to set up Verifone readers compatible with Terminal SDKs and the Stripe API.

> #### Verifone reader support
> 
> Verifone P630 and UX700 are **generally available** in the United States. Verifone V660p and M425 are in **public preview** for the United States and Canada, with V660p, P630, and UX700 also in **public preview** for Belgium, Canada, Italy, the Netherlands, New Zealand, Norway, Poland, Spain, and Sweden. V660p, UX700, and P630 are in **private preview** for Ireland and the United Kingdom, France, Singapore (V660p, P630), and Australia.
> 
> To order a Verifone reader or join a preview, you must [contact the Sales team](https://stripe.com/contact/sales).

Stripe supports four Verifone readers. Each device has its strengths, and the choice between them depends on specific business needs, such as display size requirements, battery life needs, processing power, and compatibility with existing systems. Not all Verifone readers are available in every country. See [Global availability](https://docs.stripe.com/terminal/payments/setup-reader.md#availability) for details.

To learn how to set up each reader, see:

- [V660p](https://docs.stripe.com/terminal/payments/setup-reader/v660p.md)
- [UX700](https://docs.stripe.com/terminal/payments/setup-reader/ux700.md)
- [P630](https://docs.stripe.com/terminal/payments/setup-reader/p630.md)
- [M425](https://docs.stripe.com/terminal/payments/setup-reader/m425.md)

Compare the readers using the tables below:

|  | V660p | UX700 | P630 | M425 |
| --- | --- | --- | --- | --- |
| Display | 5.5" HD IPS LCD touchscreen, 1280 × 720, 580 nit | 5.5" HD IPS LCD touchscreen, 1280 × 720, 450 nit | 3.5" IPS LCD touchscreen, 320 x 480, 350 nit | 3.5" IPS LCD touchscreen, 320 x 480, 350 native |
| Processor | Quad-core Cortex A53 | Quad-core Cortex A53 | Quad-core Cortex A53 | Quad-core Cortex A53 |
| Battery | - Rechargeable Li-Polymer, 7.3V, 5,000mAh - Battery life: 3 hours time to charge, 72 hours (standby), 12 hours (active use) | - | – | – |
| Operating system (OS) | Android 13 | Android 13 | Android 13 | Android 13 |
| Dimensions | 205 mm x 84 mm x 64 mm / 8.07 in x 3.31 in x 2.52 in | 70 mm × 107 mm × 146 mm / 2.76 in × 4.21 in × 5.75 in | 170mm x 80mm x 33mm / 6.69 in x 3.15 in x 1.30 in | 179 mm x 170 mm x 29 mm / 7.05 in x 6.69 in x 1.14 in |
| Weight | 456g / 16.08oz | 575g / 20.28oz | 305g / 10.76oz | 470g/ 16.58oz |
| Memory | 2GB RAM | 2GB RAM | 2GB RAM | 2GB RAM |
| Storage | 32GB | 32GB | 32GB | 32GB |
| Charging connection | USB-C port, Accessory dock | 4 PIN plug | Verifone Custom | USB-C port |
| Communication interface | WiFi, Ethernet with optional dock | WiFi, Ethernet | WiFi, Ethernet (with dongle) | WiFi, Ethernet (with dongle) |
| Camera | Front and rear present but not supported | Front and facial scanners present but not supported | Downward barcode scanner present but not supported | Front present but not supported |
| Audio jack | Supported | Supported | – | Supported |
| Microphone | – | Present but not supported | – | Present but not supported |
| Security | End-to-end encryption, P2PE capable [PCI listing](https://listings.pcisecuritystandards.org/popups/pts_device.php?appnum=4-30568) | End-to-end encryption, P2PE capable [PCI listing](https://listings.pcisecuritystandards.org/popups/pts_device.php?appnum=4-80102) | End-to-end encryption, P2PE capable [PCI listing](https://listings.pcisecuritystandards.org/popups/pts_device.php?appnum=4-80103) | End-to-end encryption, P2PE capable [PCI listing](https://listings.pcisecuritystandards.org/popups/pts_device.php?appnum=4-30522) |

### Reader software changelog

#### 2026-11-16 (version 2.47.4.0)

- UI Fix: Long payment amounts now shrink to fit the screen instead of wrapping across lines.
- UI Fix: Updated the progress bar to correctly reflect completion progress during the transition from `Verifying updates` to `Applying updates`.
- Fix: Addressed a splash-screen loading error that could crash the Reader app.
- New: Added support for magstripe passthrough.
- General bug fixes and improvements.

#### 2026-10-28 (version 2.46.4.0)

- General bug fixes and improvements.

#### 2026-10-01 (version 2.45.10.0)

- Bug fix: Fixed a bug to prevent crashes in the updater app.

#### 2026-09-08 (version 2.45.6.0)

- Bug fix: Fixes tip selection screens on the reader so long translated text displays properly without being cut off.
- Bug fix: Fixed a bug where the reader app occasionally experienced auto-disconnects when in countertop mode.
- General bug fixes and improvements.

#### 2026-08-04 (version 2.44.1.0)

- General bug fixes and improvements.
- Fixed a bug to make sure the reboot scheduler performs a single nightly reboot.

#### 2026-06-29 (version 2.43.3.0)

- General bug fixes and improvements.

#### 2026-05-26 (version 2.42.5.0)

- General bug fixes and improvements.

#### 2026-04-20 (version 2.41.3.0)

- General bug fixes and improvements.
- Fixed a bug to correctly display amounts during Dynamic Currency Conversion transactions.
