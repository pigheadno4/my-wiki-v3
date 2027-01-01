---
title: "Stripe Terminal: Set Up Verifone Readers"
type: source
date_ingested: 2026-04-24
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/payments/setup-reader/verifone"
raw_files:
  - "stripe-terminal-payments-setup-reader-verifone-2026-12-29.md"
  - "stripe-terminal-payments-setup-reader-verifone-2026-11-07.md"
  - "stripe-terminal-setup-verifone-2025.md"
tags: [stripe, terminal, in-person, card-reader, verifone, hardware, setup, p2pe, preview]
---

## December 29, 2026 · Set up Verifone readers

Choose a Verifone reader for Stripe Terminal by country, preview status and hardware needs, then follow the model-specific setup guide. The December 29, 2026 capture adds reader software version `2.47.4.0`, which introduced magstripe passthrough support.

- The guide listed US general availability for the P630 and UX700 and public preview for the V660p and M425 in the US and Canada. Other preview markets vary by model. Ordering or joining a preview required contacting Sales (L11–15).
- Only the V660p listed a battery, with three hours to charge, 72 hours on standby and 12 hours of active use. All four listed WiFi. Ethernet used an optional dock for the V660p and a dongle for the P630 and M425. The UX700 listed Ethernet without an accessory (L26–30, L36–37).
- All four listed end-to-end encryption and P2PE capability. The M425 display entry still reads “350 native,” leaving the earlier wiki’s 350-nit claim unverified (L28, L41).

> [!warning] Contradiction
> The November 7, 2026 V660p setup guide listed US general availability (L11). The November 7 and December 29 Verifone comparisons both listed US public preview (L11). The December comparison alone does not resolve the discrepancy.

On November 7, 2026, the latest changelog entry was October 28 version `2.46.4.0`, with general fixes and improvements (L44–48). On December 29, 2026, the guide added November 16 version `2.47.4.0` with magstripe passthrough support, automatic resizing of long payment amounts, corrected update progress and a fix for a splash-screen error that could crash the Reader app (L43–55). Regional support, Sales requirements, setup links and hardware specifications were unchanged (November L11–42, December L11–41).

Evidence — [[raw/stripe-terminal-payments-setup-reader-verifone-2026-12-29|Set up Verifone readers, December 29]] · Verifone reader support, L9–15. Model setup links and comparison table, L17–41. Reader software changelog, November 16, 2026 version `2.47.4.0`, L43–51.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 · terminal/payments/setup-reader/verifone

The November 7, 2026 setup guide compared the V660p, UX700, P630 and M425 for Terminal SDK and Stripe API integrations. It documented availability by model and country, ordering requirements, hardware specifications and reader software changes through October 28, 2026.

> [!warning] Contradiction
> The November 7, 2026 [[source-stripe-terminal-setup-v660p#November 2026 · terminal/payments/setup-reader/v660p|V660p setup guide]] listed the V660p as generally available in the US (L11). The Verifone comparison (L11) and [[source-stripe-terminal-design-custom-pos#November 2026 · terminal/designing-integration|custom POS design guide]] (L903) listed it in US public preview. These captures leave US availability unresolved.

- **General availability** covered the P630 and UX700 in the United States (L11).
- **Public preview** covered the V660p and M425 in the United States and Canada. The V660p, P630 and UX700 were also listed for Belgium, Canada, Italy, the Netherlands, New Zealand, Norway, Poland, Spain and Sweden (L11).
- **Private preview** covered the V660p, UX700 and P630 in Ireland, the United Kingdom, France and Australia. Singapore was limited to the V660p and P630 (L11).
- Ordering a reader or joining a preview required [contacting Sales](https://stripe.com/contact/sales). The guide linked to global availability and separate setup instructions for each model (L13–22).
- **Hardware** specifications appear at L26–41. All four ran Android 13 and listed WiFi. Ethernet used an optional dock for the V660p and a dongle for the P630 and M425. The UX700 listed Ethernet without an accessory. Only the V660p listed a battery, with three hours to charge, 72 hours on standby and 12 hours of active use (L30–32, L37–38).
- **Security** listed end-to-end encryption and P2PE capability for each model. L42 links to separate PCI listings for the V660p (`4-30568`), UX700 (`4-80102`), P630 (`4-80103`) and M425 (`4-30522`).
- **Reader software** version `2.46.4.0` on October 28 listed general fixes and improvements. Version `2.45.10.0` addressed updater crashes and `2.45.6.0` addressed truncated translations on tip screens and occasional countertop-mode disconnections (L44–58). Version `2.44.1.0` corrected scheduling for a single nightly reboot and `2.41.3.0` corrected amount displays during Dynamic Currency Conversion transactions (L60–76).

> [!warning] Contradiction
> The earlier wiki classified all four readers as previews and estimated roughly 10 hours of active V660p use. The November guide listed US general availability for the P630 and UX700 (L11). Both the April comparison table and the November table (L30–31) gave 12 hours of active use. The November guide did not confirm whether the earlier eight-hour initial charge and 10% minimum battery guidance still applied. Both comparison tables described the M425 display as “350 native” (November L28), leaving the earlier wiki’s 350-nit claim unverified.

## Stripe Terminal: Set Up Verifone Readers

Overview and comparison of the four Verifone readers supported by Stripe Terminal (all in preview).

## Key Takeaways

### Preview status

| Countries | Models available |
| --- | --- |
| US, CA | Public preview — all 4 models (V660p, UX700, P630, M425) |
| GB, IE | Private preview — V660p, UX700, P630 only |
| SG | Private preview — V660p, P630 only |

Must contact Sales to order.

### Model comparison

All 4 models share: Android 13, quad-core Cortex A53, 2GB RAM, 32GB storage, E2EE + P2PE capable (individual PCI listings).

| | V660p | UX700 | P630 | M425 |
| --- | --- | --- | --- | --- |
| Display | 5.5" 1280×720, 580 nit | 5.5" 1280×720, 450 nit | 3.5" 320×480, 350 nit | 3.5" 320×480, 350 nit |
| Battery | Yes — ~10h active (72h standby, 3h charge); initial 8h charge required; don't go below 10% | No | No | No |
| Weight | 456g | 575g | 305g | 470g |
| Charging | USB-C + dock | 4-PIN plug | Verifone Custom | USB-C |
| Connectivity | WiFi, Ethernet (optional dock) | WiFi, Ethernet | WiFi, Ethernet (dongle) | WiFi, Ethernet (dongle) |
| Audio jack | Yes | Yes | No | Yes |
| Camera | Front + rear (not supported) | Front + facial scanner (not supported) | Downward barcode scanner (not supported) | Front (not supported) |

### Key differentiators

- **V660p**: only model with battery (mobile use); brightest display (580 nit)
- **UX700**: heaviest (575g); no battery but built-in Ethernet; 4-PIN proprietary charging
- **P630**: lightest at 305g; Verifone Custom charging; requires dongle for Ethernet; no audio jack
- **M425**: tablet form factor (179×170mm, 470g); USB-C; dongle for Ethernet

## Relevant Wiki Pages

- [[stripe]] — Stripe company overview
- [[stripe-terminal]] — Stripe Terminal concept page

## Raw Sources

- [[raw/stripe-terminal-payments-setup-reader-verifone-2026-12-29|December 29, 2026 · Set up Verifone readers]]

- [[raw/stripe-terminal-payments-setup-reader-verifone-2026-11-07|terminal/payments/setup-reader/verifone · 2026-11-07]]

- [[stripe-terminal-setup-verifone-2025]] — verbatim Verifone reader setup overview and comparison table
