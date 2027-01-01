---
title: "Stripe — Test offline payments"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/features/operate-offline/test-offline"
raw_files:
  - "stripe-terminal-features-operate-offline-test-offline-2026-12-29.md"
  - "stripe-terminal-features-operate-offline-test-offline-2026-11-07.md"
tags: [stripe, terminal]
---

## December 29, 2026 · Test offline payments

Stripe Terminal lets you simulate network failures in a sandbox without disconnecting from the internet. The December 29, 2026 guide revises the Swift example for receiving network status updates.

- Start with a working offline payments integration and a reader in a sandbox. Live mode is excluded. Setting a non-default `simulatedOfflineModeConfiguration` while connected to a live mode reader throws a `TerminalException` (L9–18).
- Configure `sdkOfflineMode` and `readerOfflineMode` independently for SDK calls and independently connected smart reader calls. Mobile readers ignore the reader setting because their calls go through the SDK. Choose real network conditions, immediate failure, failure after 15 seconds or random failure of approximately 50% of requests (L24–34).
- Query `OfflineStatus` directly or receive updates through `OfflineDelegate` on iOS or `OfflineListener` on Android and Java (L48–70).

> [!warning] Contradiction
> The earlier Stripe Terminal payment input table excluded offline mode for all Tap to Pay devices. The December guide says Tap to Pay on iPhone offline mode requires a physical iPhone. Neither the simulated Tap to Pay reader nor `simulatedOfflineModeConfiguration` can simulate offline mode for Tap to Pay on iPhone (L20). The guide does not establish live eligibility or Android offline support.
>
> **SDK-specific exception to verify:** [[source-github-stripe-terminal-ios#Offline testing and forwarding]] records that StripeTerminal 6.1.0 explicitly added offline operation with simulated Tap to Pay readers on iOS 16.7+. That disagrees with the reader restriction above. The release does not identify the exact simulation setting or extend private-preview access. Keep the dated guide and check the pinned SDK in a sandbox.

On November 7, 2026, the Swift example declared `CustomOfflineDelegate` with `OfflineDelegate` alone and used `terminal(_:didChangeOfflineStatus:)` (L63–64). On December 29, 2026, it subclasses `NSObject`, conforms to `OfflineDelegate` and uses `terminal(_:didChange:)` (L63–64). Both captures read `offlineStatus.sdk.networkStatus` and assign the delegate the same way (L65–70). The example revision establishes no SDK version requirement or runtime change.

Evidence — [[raw/stripe-terminal-features-operate-offline-test-offline-2026-12-29|Test offline payments, December 29]] · Check reader network status, L48–71, especially the Swift delegate declaration and callback at L63–65.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Terminal SDK guide described how to simulate network failures in a sandbox without disconnecting from the internet, configure SDK and smart reader failures independently, and monitor network status.

## Key takeaways and detail locators

- Testing required a working offline payments integration and a reader in a sandbox. The guide excluded live mode and said that setting a non-default `simulatedOfflineModeConfiguration` while connected to a live mode reader threw a `TerminalException` (L9–18).
- Tap to Pay on iPhone required a physical iPhone for offline mode. The simulated Tap to Pay reader supported online test taps only, and `simulatedOfflineModeConfiguration` could not simulate offline mode for Tap to Pay on iPhone (L20).
- `sdkOfflineMode` controlled failures for SDK calls. `readerOfflineMode` controlled calls from independently connected smart readers such as WisePOS E and S700. Mobile readers ignored the latter setting because their network calls went through the SDK (L24–27).
- `DISABLED` was the default and used real network conditions. `OFFLINE_IMMEDIATE` failed requests instantly with a network error. `OFFLINE_TIMEOUT` delayed failure for 15 seconds. `OFFLINE_INTERMITTENT` randomly failed approximately 50% of requests (L29–34).
- The iOS Swift example enabled simulation with `SimulatedOfflineModeConfiguration.fullOffline` and restored normal network behavior with `.default` (L36–46).
- `OfflineStatus` exposed network status for the SDK and connected reader. The iOS examples read `sdk.networkStatus` directly and through `OfflineDelegate`. The guide named `OfflineListener` for Android and Java status updates (L48–71).

> [!warning] Contradiction
> The Terminal concept’s payment input table marks offline mode as unsupported for Tap to Pay across both platforms. The November guide explicitly describes a physical iPhone requirement for Tap to Pay offline mode (L20). It does not establish live eligibility or Android offline support.

## Related

- [[stripe]]
- [[stripe-terminal]]

## Raw Sources

- [[raw/stripe-terminal-features-operate-offline-test-offline-2026-12-29|December 29, 2026 · Test offline payments]]

- [[raw/stripe-terminal-features-operate-offline-test-offline-2026-11-07|terminal/features/operate-offline/test-offline · 2026-11-07]]
