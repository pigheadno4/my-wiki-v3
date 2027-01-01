---
title: "Stripe Terminal: How It Works"
type: source
date_ingested: 2026-04-23
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/overview"
raw_files:
  - "stripe-terminal-overview-2026-12-29.md"
  - "stripe-terminal-overview-2026-11-07.md"
  - "stripe-terminal-how-it-works-2025.md"
tags: [stripe, terminal, in-person, point-of-sale, card-reader, tap-to-pay, encryption, p2pe, e2ee, connect, sdks, fleet-management]
---

## December 29, 2026 · How Terminal works

Choose how to accept in-person payments with Stripe Terminal and manage them alongside online payments in one Stripe account. The December 29 guide lists both standalone reader mode and the Stripe Terminal mobile app in public preview.

- A typical setup includes a Stripe account, a fixed payment location or corporate address for mobile operations, a supported reader or Tap to Pay device, a way to start payments and Dashboard tools for reader management. Register readers to locations so Stripe can apply regional and payment method settings. Payment method support depends on country, reader and integration type (L15–23, L31–35).
- Choose a ready-made app, a custom POS integration using Terminal SDKs or Stripe APIs, contactless Tap to Pay on compatible iPhone or Android devices, or a supported partner integration. Connect platforms and marketplaces can use readers for each connected account (L41–47).
- Terminal encrypts in-person payment data by default. The guide identifies P2PE as an option for some businesses and directs readers to the separate Encryption guide for comparison (L37, L51).

> [!warning] Contradiction
> The earlier wiki description made an application, backend, reader and SDK mandatory for every deployment. That architecture describes a custom SDK integration. The December guide also documents no-code options. Its reference to supported partner hardware integrations does not settle whether third-party payment readers are supported (L23, L41–46).

On November 7, 2026, the Stripe Terminal app on supported iPhone or Android devices was listed in private preview. On December 29, 2026, it was listed in public preview. Standalone reader mode remained in public preview (both captures L41–43). The November 7 overview explained default E2EE, optional paid P2PE and implementation guidance (L51–57). The December 29 overview retains default encryption and the qualification that some businesses can use P2PE, and directs readers to the Encryption guide for comparison (L37, L51, L58). This change in coverage does not establish a change in encryption behavior or pricing.

Evidence — [[raw/stripe-terminal-overview-2026-12-29|How Terminal works, December 29]] · Terminal setup L15–23, Core concepts L31–37, Ways to use Terminal L41–47, Security and encryption L51.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 · terminal/overview

The November 7, 2026 guide described how businesses could manage in-person and online payments in one Stripe account. It covered Terminal setup options, reader management, regional payment method support, Connect and encryption.

- A typical setup included a Stripe account, a fixed payment location or a corporate address for mobile operations, a supported reader or Tap to Pay device, a way to initiate payments and Dashboard tools for managing readers. The setup depended on the payment flow (L15–23).
- The Dashboard supported ordering, registering, configuring and monitoring readers. Registering readers to locations let Stripe apply regional and payment method settings. Support for cards, wallets and selected local payment methods depended on the country, reader and integration type (L31–35).
- Ready-made options included standalone reader mode in public preview and the Stripe Terminal app in private preview on supported iPhone or Android devices. Tap to Pay supported contactless payments on compatible iPhone or Android devices (L41–45).
- Custom POS, mobile and web applications could use Terminal SDKs or Stripe APIs. The guide also described supported partner POS, hardware and gateway integrations, and Connect platforms or marketplaces with readers for each connected account (L44–47).

> [!warning] Contradiction
> The earlier source described an application, backend, reader and SDK as mandatory for every deployment. The November guide documented no-code options alongside custom integrations (L15–23, L41–44). The four-component description applies to a custom SDK deployment. The earlier hardware restriction concerned third-party payment readers specifically. The November guide mentioned supported partner hardware integrations but left third-party payment reader compatibility unresolved (L46).

- All Terminal payments used end-to-end encryption (E2EE) by default. Stripe described PCI-audited point-to-point encryption (P2PE) as an optional paid feature for businesses in certain industries, including healthcare and education. It directed interested businesses to [contact sales](https://stripe.com/contact/sales) to discuss suitability (L51–53).
- Under PCI Council P2PE standards, hardware security modules performed an additional decryption step before Stripe sent payment data to card networks. Stripe described its solution as third-party validated against PCI P2PE standards, reducing PCI audit scope and costs and requiring no additional integration to get started. Businesses that had enabled P2PE were directed to the [P2PE Instruction Manual](https://docs.stripecdn.com/Stripe_PCI-P2PE-PIM_v2.4.pdf) for implementation guidance (L55–57).

## Stripe Terminal: How It Works

Detailed technical overview of Stripe Terminal's architecture, features, encryption options, and integration scope. Complements the Terminal landing page with deeper coverage of how the SDK, readers, and Stripe API interact.

Source URL: <https://docs.stripe.com/terminal>

## Key Takeaways

### Architecture — four components

Every Terminal deployment consists of:

1. **Your application** — web-based, mobile, or desktop POS
2. **Your backend** — server-side logic communicating with the Stripe API
3. **A Stripe Terminal reader** — pre-certified hardware that encrypts card data
4. **The Stripe Terminal SDK** — bridges the POS app, reader firmware, and Stripe API

The SDK enables in-person payments to be accepted using the same PaymentIntents flow as online payments.

### How readers work

- Readers accept EMV (chip), contactless, and swiped payment details
- Readers encrypt sensitive card data on-device and return a token via the SDK — raw card data never touches your application
- Terminal works **only** with Stripe pre-certified readers and Tap to Pay on iPhone/Android — no third-party reader hardware

### Connection types

Readers connect via:
- **Bluetooth** — mobile readers
- **USB** — Android with mobile readers only
- **Internet** — all readers in network-enabled environments

### Fleet management

- Order pre-certified readers and accessories from the Stripe Dashboard
- Choose shipping destination; as a Connect platform, enable connected accounts to receive readers at their own business location
- Monitor fleet of readers from the Dashboard

### Encryption tiers

| Tier | Description | Cost | Best for |
|---|---|---|---|
| **E2EE** (end-to-end encryption) | Default for all Terminal payments | Included | All businesses |
| **P2PE** (point-to-point encryption) | PCI-audited; adds HSM decryption step before card networks; validated by third party; no additional integration required | Paid (optional) | Healthcare, education, regulated industries |

P2PE simplifies PCI compliance, reduces PCI audit scope and cost. Consult the P2PE Instruction Manual (PIM) if enabled.

### Key features summary

- **Online compatibility** — unified online and in-person payments in one system
- **Flexible SDKs** — JavaScript, iOS, Android, React Native + server-driven API
- **Reader choices** — multiple reader hardware options
- **Connection types** — Bluetooth, USB (Android only), internet
- **Dashboard fleet management** — ordering, shipping, monitoring

### Use cases

- Extend online business to physical locations
- Enable in-person payments for Connect platforms (readers per connected account)
- Capture cards in-person for recurring online billing via Stripe Billing
- Build or integrate a custom POS

### Integration scope (4 steps)

1. Sample integration (quickstart)
2. Design your integration
3. Integrate the SDK (use simulated reader during development)
4. Order a physical reader and test card

## Relevant Wiki Pages

- [[stripe]] — Stripe company overview
- [[stripe-terminal]] — Stripe Terminal concept page

## Raw Sources

- [[raw/stripe-terminal-overview-2026-12-29|December 29, 2026 · How Terminal works]]

- [[raw/stripe-terminal-overview-2026-11-07|terminal/overview · 2026-11-07]]

- [[stripe-terminal-how-it-works-2025]] — verbatim "Accept in-person payments with Terminal" page
