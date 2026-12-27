---
title: "Stripe Terminal: Deployment Checklist"
type: source
date_ingested: 2026-05-01
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/references/checklist"
raw_files:
  - "stripe-terminal-references-checklist-2026-11-07.md"
  - "stripe-terminal-deployment-checklist-2025.md"
tags: [stripe, stripe-terminal, deployment, checklist, integration]
date_updated: 2026-12-26
---

## November 2026 · terminal/references/checklist

The November 7, 2026 Terminal deployment checklist covered SDK and server-driven integrations, including reader setup, network prerequisites, payment testing and recovery, webhook handling, fleet maintenance and connectivity interruptions.

- **Connection Tokens.** For SDK integrations, the checklist required an authenticated backend endpoint that used the Stripe secret API key to create tokens. It warned against exposing, embedding or hardcoding the secret key in the client. Passing `location` restricted smart reader access to that Location. Mobile and Tap to Pay readers were associated with a Location at connection time (L17–L22).
- **Smart reader networks.** Wi-Fi required password protection with WPA/WPA2/WPA3-Personal or WPA2/WPA3 EAP-PEAP Enterprise. Networks needed IPv4, with dual-stack supported, and outbound firewall access to all required Stripe endpoints. SDK integrations required the reader and POS device to share a local network and DHCP to preserve the reader’s IP address for at least a workday. The guide suggested Ethernet for unreliable Wi-Fi and built-in diagnostics for DNS, Stripe connectivity and signal strength (L24–L34).
- **Testing.** The guide called for sandbox testing with the simulated reader first, including successful payments, declines and interrupted connections. It then described physical test cards with a real reader as the next testing step. It separately called for verifying receipt delivery with a live-mode payment (L36–L37, L52–L55).
- **Capture and recovery.** With `capture_method` set to `manual`, a processed PaymentIntent returned by the SDK represented authorization only. The app had to notify its backend to capture the funds. The guide called for clear operator errors, retries without presenting the card again when possible, and handling failed capture after authorization. After a mid-payment network interruption, retrieve the same PaymentIntent by ID and check its status before deciding whether to retry or resume (L39–L50).
- **Receipts and reconciliation.** Offer paper or email receipts. Save custom receipt copies as dispute evidence. Stripe automatically retained prebuilt receipts in the Dashboard. Reconcile payments against internal orders on the server at day’s end to catch abandoned checkouts and failed capture notifications (L52–L61).
- **Webhooks.** The checklist highlighted `payment_intent.succeeded`, `payment_intent.payment_failed` and `charge.refunded` for all integrations. Server-driven integrations required webhooks for asynchronous reader action results through `terminal.reader.action_succeeded` and `terminal.reader.action_failed` (L63–L71).
- **Reader updates.** Internet-connected S700/S710 and WisePOS E readers updated automatically and could restart. The guide recommended scheduling updates outside business hours. For M2 and WisePad 3, updates occurred through the SDK on connection. Apps had to show progress, block navigation and avoid interrupting installation. Optional updates eventually became required, and missing a required update could prevent payments (L73–L79).
- **Registration and Locations.** Register smart readers before connecting. The Dashboard suited smaller deployments. Applications offering field registration had to call the registration API through their backend. For Connect direct charges, use `Stripe-Account` to register to the connected account. For destination charges, register to the platform. Create a Location for each physical operating site and assign every reader for regional configuration, during registration for smart readers and connection for mobile readers (L81–L93).
- **SDK discovery.** Provide an updating reader list and LAN verification instructions for local smart reader connections. The November guide described Bluetooth scan for M2 and WisePad 3 on iOS, Android and React Native, with serial numbers and cancelable discovery. It suggested USB for Bluetooth interference. The earlier Chipper 2X BT update and Bluetooth Proximity instructions remain historical guidance. The November checklist did not establish their removal (L73–L79, L95–L99, L119).
- **Maintenance.** The guide recommended promptly updating Android, iOS, JavaScript and React Native SDKs and replacing the smart reader’s default admin passcode `07139` with a custom five-digit code (L101–L110).
- **Connectivity interruptions.** Where connectivity was unreliable, the guide suggested assessing offline payment risks and limitations before enabling offline mode for SDK integrations with S700/S710, WisePOS E, M2 or WisePad 3. Without offline mode, display a connectivity warning and prevent payment attempts until service returns. SDK apps should handle disconnect events and show reconnection status. Mobile and Tap to Pay readers supported automatic reconnection by default after disconnection (L112–L117).

> [!warning] Contradiction
> The Terminal concept’s Android-only USB summary was too broad. The November checklist described USB as generally available on the Android SDK and directed iOS SDK users to contact Stripe for access (L99). The checklist also used “live testing” for physical test cards (L37), while the Terminal concept restricted those cards to the sandbox. The wording did not establish live-mode test-card support. The separate receipt check explicitly called for a live-mode payment (L53).

See [[stripe-terminal]].

- [[stripe]]

## Summary

10-item checklist for ensuring a complete and correct Stripe Terminal deployment.

## Checklist Items

1. **ConnectionToken endpoint**: authenticated backend endpoint; never hard-code; use Locations for smart reader access control
2. **Capture PaymentIntents**: for `manual` capture, notify backend to capture when SDK returns processed PaymentIntent
3. **Provide receipts**: prebuilt or custom; save custom receipt copies as dispute evidence
4. **Reconcile payments daily**: catch uncaptured PaymentIntents (abandoned checkouts, failed capture notifications)
5. **Chipper 2X BT updates**: doesn't auto-update; app must support manual updates with progress UI and block navigation
6. **Reader registration**: server-side API; for Connect direct charges use `Stripe-Account` header; destination charges register to platform
7. **Use Locations**: one per physical site; required for proper regional configuration
8. **Discover multiple readers with helpful UI**: Bluetooth Proximity for multiple BT readers; LAN verification for smart readers
9. **Stay on latest SDK**: Android, iOS, JS, React Native
10. **Custom admin passcode**: change default `07139`

## Raw Sources

- [[raw/stripe-terminal-references-checklist-2026-11-07|terminal/references/checklist · 2026-11-07]]

- [[stripe-terminal-deployment-checklist-2025]] — verbatim webpage content
