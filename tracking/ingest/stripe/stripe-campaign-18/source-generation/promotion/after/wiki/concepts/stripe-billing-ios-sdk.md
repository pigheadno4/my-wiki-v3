---
title: "Stripe BillingSDK for iOS"
type: concept
category: framework
tags: [stripe, ios, swift, billing, subscriptions, entitlements, buy-button, customer-portal, customer-sessions, preview]
---

## Overview

The May 2026 BillingSDK for iOS guide describes a higher-level SDK for managing the subscription lifecycle on iOS. It packages Customer Sessions, buy buttons, entitlement checks and the customer portal, and describes `stripe-ios` separately.

The private-preview access and `stripe-samples/billing-ios-sdk` package guidance reflect the May 2026 guide. The November capture directs Swift Package Manager to `stripe/billing-ios-sdk` and requires Stripe API version `2026-08-26.dahlia` or later. The omission of preview access leaves availability open. See [[source-stripe-billing-ios-sdk#November 2026 BillingSDK for iOS guidance]].

## Requirements

- iOS 15.0+, macOS 12.0+, Xcode 15.0+
- The May guide requires Stripe account access to the private preview.
- Backend server to create Customer Sessions

- [[source-stripe-billing-ios-sdk#November 2026 BillingSDK for iOS guidance]] — November guide with its API version floor and Swift package repository.

## Installation

The May guide points to this repository in Xcode’s Swift Package Manager.
```
https://github.com/stripe-samples/billing-ios-sdk
```

- [[source-stripe-billing-ios-sdk#November 2026 BillingSDK for iOS guidance]] — November guide with its API version floor and Swift package repository.

## Architecture

The SDK authenticates via Customer Sessions created by your backend. The backend must create a session with the required components enabled and return `{clientSecret, expiresAt, customer}`. HTTP 401 puts the SDK in unauthenticated state.

Required Customer Session components:
```js
components: {
  buy_button: { enabled: true },
  active_entitlements: { enabled: true },
  customer_portal: { enabled: true }
}
```

## SDK initialization

```swift
let config = BillingSDK.Configuration(
    publishableKey: "pk_test_...",
    maximumStaleEntitlementsDuration: TimeInterval(60 * 5)
)
let billing = BillingSDK(configuration: config)
billing.setCustomerSessionProvider { await fetchCustomerSession() }
billing.onEntitlementsChanged { entitlements in ... }
```

Thread-safe — all methods callable from any thread.

## Authentication management

- `setCustomerSessionProvider` — async callback called by SDK when authentication is needed. Return `nil` → unauthenticated state.
- `billing.reset()` — call on sign-out to clear session data and caches.
- SDK auto-refreshes sessions before expiry.

## Buy buttons

```swift
let button = try await billing.getBuyButton(id: "buy_btn_xxx")
button.view() // SwiftUI view
```

- Button ID comes from Stripe Dashboard
- **Works without authentication** — creates a new Customer if needed during purchase
- Products should have Entitlements attached for entitlement gating to work

## Entitlements

```swift
// Check one feature
let has = try await billing.hasEntitlement(lookupKey: "premium_tier")

// Get all
let all = try await billing.getActiveEntitlements(forceRefresh: true)

// React to changes
billing.onEntitlementsChanged { updated in ... }
```

- Returns empty array when unauthenticated
- `forceRefresh: true` bypasses the stale entitlement cache
- Cache TTL: `maximumStaleEntitlementsDuration` in Configuration

## Customer portal

```swift
let portal = try await billing.getCustomerPortal()
portal.presentCustomerPortal(from: vc)   // in-app (recommended)
portal.redirectToCustomerPortal()         // opens browser
```

- **Requires active authenticated session** — throws `.unauthenticated` if not logged in
- Handles subscription changes, payment methods, billing info

## vs stripe-ios SDK

| | BillingSDK (this) | stripe-ios |
|---|---|---|
| Buy buttons | Built-in | Not included |
| Entitlement checking | Built-in | Not included |
| Customer portal | Built-in | Separate integration |
| Auth model | Customer Sessions | STPAPIClient direct |
| Status in the May guide | Private preview | GA (v25+) |

## Sources

- [[source-stripe-billing-ios-sdk]] — May BillingSDK for iOS guide lists private preview. See the [[source-stripe-billing-ios-sdk#November 2026 BillingSDK for iOS guidance|November usage guide]] for the dated November guidance.

- [[source-stripe-billing-ios-sdk#November 2026 BillingSDK for iOS guidance]] — November prerequisites and the distinction among unauthenticated Buy Buttons, an empty active-entitlements result without a session, and an authenticated-only portal.
