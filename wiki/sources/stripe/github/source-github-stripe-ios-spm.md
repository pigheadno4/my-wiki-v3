---
title: "GitHub: stripe/stripe-ios-spm"
type: source
date_ingested: 2026-11-30
original_format: github-repo
raw_files:
  - "github/stripe/stripe-ios-spm/snapshots/2026-11-30-c04f16d/manifest.json"
tags: [stripe, ios, swift-package-manager, packaging, github-repository]
---

## Overview

`stripe/stripe-ios-spm` is the tagged Swift Package Manager distribution mirror for the native [[stripe-ios-sdk]]. The first wiki baseline is `stripe-ios-spm@26.16.1` at `c04f16dcf52a4853ebf84baee4b17ed2af2fc323`, ingested 2026-11-30. The tagged `VERSION` file agrees with the release identity. Track stable tags on demand rather than using the default branch for packaging changes.

## Build and Integration Contract

- `Package.swift` declares Swift tools **6.1**, Swift **5 language mode**, and an **iOS 15** deployment minimum. The tools version is a manifest/toolchain requirement, not a requirement to move application source to Swift 6 language mode.
- The package declares 12 library products, including `StripePaymentSheet`, `StripePayments`, `StripePaymentsUI`, `StripeApplePay`, `StripeConnect` and `StripeIdentity`. It uses source targets, not SwiftPM `binaryTarget` declarations. Manual XCFramework installation is a separate distribution path.
- `StripePaymentSheet` depends on `StripeFinancialConnectionsLite`; SwiftPM declares that dependency in the target graph, while the migration guide calls out manual linking and Carthage. `Stripe3DS2` declares a dependency on `StripeCore`. The `StripeIdentity` target gates its `MediaPipeSPM` product dependency on the `Identity` trait; the package dependency is pinned to `identity-ios-mediapipe` `1.0.0`. That declaration does not establish SDK runtime behavior or whether an unselected dependency is downloaded during resolution.
- In Xcode, add `https://github.com/stripe/stripe-ios-spm` under **File > Add Packages**, select the intended tag, and add the required package products to the app target. The retained migration file links to the main repo's CocoaPods migration guide rather than reproducing it. See [[stripe-ios-sdk]] for the `26.15.0` CocoaPods cutoff and the version-qualified migration context.

## Evidence Boundary

The mirror's `Package.swift` is byte-identical to the [main Stripe iOS 26.16.1 manifest](../../../../raw/github/stripe/stripe-ios/snapshots/2026-11-24-4de377e/files/Package.swift) at `4de377e6c82b17d2e3aca819bc7155c67c3373e6`. This verifies manifest parity, not parity of every source file. The five-file capsule retains packaging and migration evidence only. The mirror's release notes announce a PaymentSheet heading change, but [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]] own version-specific SDK implementation findings. No package resolution, build, simulator/device run, or payment test was performed.

## Grounding Excerpts

From the exact [SwiftPM manifest](../../../../raw/github/stripe/stripe-ios-spm/snapshots/2026-11-30-c04f16d/files/Package.swift):

> `// swift-tools-version:6.1` (line 1)

> `.iOS(.v15)` (line 8)

> `condition: .when(traits: ["Identity"])` (line 125)

> `swiftLanguageModes: [.v5]` (line 225)

## Related

- Company: [[stripe]]
- Native SDK concept and evidence: [[stripe-ios-sdk]], [[source-github-stripe-ios]]
- Mirror package history: [[changelog-github-stripe-ios-spm]]

## Raw Sources

- [Snapshot manifest](../../../../raw/github/stripe/stripe-ios-spm/snapshots/2026-11-30-c04f16d/manifest.json)
- [Package.swift](../../../../raw/github/stripe/stripe-ios-spm/snapshots/2026-11-30-c04f16d/files/Package.swift), [VERSION](../../../../raw/github/stripe/stripe-ios-spm/snapshots/2026-11-30-c04f16d/files/VERSION), [README](../../../../raw/github/stripe/stripe-ios-spm/snapshots/2026-11-30-c04f16d/files/README.md), [migration guide](../../../../raw/github/stripe/stripe-ios-spm/snapshots/2026-11-30-c04f16d/files/MIGRATING.md), and [license](../../../../raw/github/stripe/stripe-ios-spm/snapshots/2026-11-30-c04f16d/files/LICENSE)
- [Release identity](../../../../raw/github/stripe/stripe-ios-spm/releases/stripe-ios-spm/26.16.1/2026-11-30/manifest.json) and [release notes](../../../../raw/github/stripe/stripe-ios-spm/releases/stripe-ios-spm/26.16.1/2026-11-30/release-notes.md)
