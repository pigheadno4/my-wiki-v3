---
title: "Stripe — Test offline payments"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/features/operate-offline/test-offline"
raw_files:
  - "stripe-terminal-features-operate-offline-test-offline-2026-11-07.md"
tags: [stripe, terminal]
---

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

- [[raw/stripe-terminal-features-operate-offline-test-offline-2026-11-07|terminal/features/operate-offline/test-offline · 2026-11-07]]
