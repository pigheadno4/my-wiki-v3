---
title: "Braintree iOS SDK v6-to-v7 migration"
type: source
date_ingested: 2026-10-02
date_updated: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/client-sdk/migration/ios/v7"
raw_files:
  - "braintree/docs/guides/client-sdk/migration/ios/v7-2026-12-26.md"
  - "braintree/docs/guides/client-sdk/migration/ios/v7-2026-09-16.md"
tags: [braintree, ios, sdk, migration, swift]
---

## Overview

The December 26 Braintree iOS SDK v6-to-v7 migration guide requires Xcode 16.2+, Swift 5.10+ and an iOS 16.0 minimum deployment target. Apps containing Objective-C must enable modules. September 16 listed Swift Package Manager, CocoaPods and Carthage. December lists Swift Package Manager and Carthage. The omission alone does not establish that CocoaPods support ended. Carthage upgrades require v0.38.0+ and `carthage update --use-xcframeworks` (lines 32–56).

V7 creates `BTAPIClient` internally and moves flow parameters into initializers. Remove Venmo’s `fallbackToWeb` and supply a universal link for app switching and browser fallback. PayPal App Switch requires the `paypal` query scheme in `Info.plist`. Remove unsupported PayPal Native Checkout. The website calls its replacement the PayPal integration (website lines 22–27, 67–77 and 131–147).

> [!warning] Contradiction in the December 26 iOS v7 guides
> The messaging guide creates `BTAPIClient` and passes it to `BTPayPalMessagingView(apiClient:)` (lines 71 and 145–151). The migration guide says the SDK creates the client internally and shows `BTPayPalMessagingView(authorization:)` (lines 25–26 and 181–185). Neither page establishes that both forms work in 7.14.0. Compare [[source-braintree-docs-guides-paypal-messaging-ios-v7]].

December 26, 2026 · [[braintree-ios-sdk]] · [[raw/braintree/docs/guides/client-sdk/migration/ios/v7-2026-12-26|Current guide]]

## September 16, 2026 snapshot

This collected [[braintree]] webpage is a version-specific migration guide for moving a native integration from Braintree iOS SDK v6 to v7. It characterizes v7 as a major release with breaking changes, then routes implementers through the minimum toolchain and deployment target, installation paths, initializer changes, renamed methods, Venmo return handling, and removal of PayPal Native Checkout. It is client-migration guidance rather than a full payment-flow or server-processing specification; use [[braintree-ios-sdk]] for the broader authorization, nonce and merchant-server boundary.

> [!warning] Snapshot and version boundary
> This is a 2026-09-16 snapshot of the iOS v7 migration route. It preserves the requirements and changes stated on that page but does not establish current package support, current account or payment-method eligibility, successful app switching, or successful payment processing.

### Key takeaways

- The guide says v7 internalizes creation of `BTAPIClient`, moves necessary flow parameters into initializers, and updates for newer iOS and Xcode versions. Its stated minimums are Xcode 16.2+, Swift 5.10+, and iOS 16.0; Objective-C applications must enable modules.
- The snapshot lists Swift Package Manager, CocoaPods and Carthage as installation routes. Its Carthage-specific requirement is v0.38.0+ with `carthage update --use-xcframeworks`; these are version-specific migration details, not proof of current installer support.
- The required-code-change sections move request properties to initializers across Card, Venmo, SEPA Direct Debit, Local Payments, 3D Secure and PayPal. They also show feature-client initializers accepting client authorization. This page does not specify how the authorization is generated or how a returned payment method is processed on the merchant server.
- For Venmo, the guide removes the `fallbackToWeb` request parameter: buyers with the Venmo app are sent to it, while buyers without it fall back to their default browser. It also requires a universal link when initializing `BTVenmoClient` for return from either path.
- The guide renames the Local Payment and 3D Secure `startPaymentFlow(with:completion)` methods to `start(with:completion)`. These and the many initializer examples are retained as raw locators rather than reconstructed API specifications.
- For PayPal app switch, the guide requires a simplified `paypal` URL query scheme in `Info.plist`. It separately says PayPal Native Checkout is no longer supported and instructs merchants to remove it and use the PayPal integration. The separately retained exact-SHA repository migration guide names and links that replacement as `PayPal (web)`; this website snapshot's generic rendered wording does not negate that authority or, by itself, specify a transport or app-switch mode.

### Detail locators

- v7 rationale, internalized `BTAPIClient`, initializer pattern and changelog route: raw lines 17-29.
- Minimum Xcode, Swift and iOS requirements plus Objective-C module setting: raw lines 32-36.
- Supported installation routes and Carthage v0.38.0+ command: raw lines 39-55.
- Card initializer-only properties and client initializer example: raw lines 58-64.
- Venmo initializer-only properties, browser fallback behavior and required universal link: raw lines 67-77.
- SEPA Direct Debit request and client initializer changes: raw lines 79-91.
- Local Payment request/client changes and renamed start method: raw lines 93-109.
- 3D Secure request/client changes and renamed start method: raw lines 111-129.
- PayPal request/client changes, app-switch query scheme and PayPal Native Checkout removal: raw lines 131-147.
- American Express, Apple Pay, Data Collector, Shopper Insights and PayPal Messaging client initializer examples: raw lines 149-185.

## Related

- [[braintree-ios-sdk]] - native iOS SDK architecture, exact-version evidence boundaries and independently versioned Drop-in distinction.
- [[source-braintree-client-sdk-deprecation-policy-ios-v7]] - separate historical platform and lifecycle policy snapshot; not current v7 support evidence.
- [[source-github-braintree-ios]] - separate cumulative exact-SHA implementation evidence; this website migration snapshot does not replace it.

## Raw Sources

- [[raw/braintree/docs/guides/client-sdk/migration/ios/v7-2026-12-26|December 26, 2026 snapshot]]
- [[raw/braintree/docs/guides/client-sdk/migration/ios/v7-2026-09-16|Braintree iOS SDK v6-to-v7 migration snapshot (2026-09-16)]]
