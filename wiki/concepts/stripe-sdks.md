---
title: "Stripe SDKs and versioning"
type: concept
category: technology
tags: [stripe, sdks, api-versions]
---

## Overview

Stripe provides libraries for integrating with its APIs. The November 7, 2026 guides distinguish the version of an SDK release from the API version used for a request.

## Sources

- [[source-stripe-api-versioning#November 2026 · upgrades]] — November 2026 API upgrade guide covering target version selection, snapshot destination replacement, staged webhook migration and rollback.

- [[source-stripe-sdks]] — Cross-platform SDK directory and overview of how breaking API changes affect SDK major versions.
- [[source-stripe-sdks-community]] — Community SDK directory by language or framework, with Stripe’s support and review disclaimer.
- [[source-stripe-sdks-mobile-sdk-versioning]] — Mobile SDK policy covering iOS, Android and React Native release numbering, update support and backend API compatibility.
- [[source-stripe-sdks-server-side]] — Server-side SDK guide covering cross-language request handling, StripeClient introduction releases and preview SDK conventions.
- [[source-stripe-api-versioning#November 2026 · sdks/set-version]] — November 2026 API version selection guide covering server-side SDK defaults, overrides and type compatibility.
- [[source-stripe-sdks-stripejs-esmodule]] — Introductory web SDK guide covering manual Stripe.js script loading and ES module initialization with npm.
- [[source-stripe-sdks-stripejs-versioning]] — Stripe.js versioning and support guide covering runtime and TypeScript backports, named-version API compatibility, and v3 migration including previews.
- [[source-stripe-sdks-versioning]] — SDK versioning and support guide covering major release maintenance, language runtime retirement schedules, last compatible SDKs and preview packages.

> [!warning] Contradiction
> The November 7, 2026 SDK guide gives conflicting .NET 9 dates. Its example specifies May 2026 end of life and September 2026 support removal, while its table specifies November 2026 and March 2027. See [[source-stripe-sdks-versioning]].

## Related

- [[stripe-node-sdk]]
- [[stripe-ios-sdk]]
- [[stripe-android-sdk]]
- [[stripe-react-native-sdk]]
- [[stripe]]

## December 2026 documentation

- [[source-stripe-sdks-versioning#December 29, 2026 · How SDK versioning works|How SDK versioning works]] — Stripe SDK versioning and runtime support guide covering .NET 9 retirement, PHP compatibility and `2026-12-16.preview` package selection.
