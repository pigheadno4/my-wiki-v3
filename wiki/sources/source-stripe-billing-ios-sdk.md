---
title: "Stripe — Manage Subscriptions on iOS (BillingSDK for iOS)"
type: source
date_ingested: 2026-05-13
date_updated: 2026-12-01
original_format: webpage
raw_files:
  - "stripe-billing-subscriptions-manage-ios-2026-11-07.md"
  - "stripe-billing-ios-sdk-2026.md"
tags: [stripe, ios, swift, billing, subscriptions, entitlements, buy-button, customer-portal, customer-sessions]
---

## Summary

The original summary, requirements and examples below reflect the May 13, 2026 capture. See [[#November 2026 BillingSDK for iOS guidance]] for the separate November evidence and its account-availability boundary.

Integration guide for the BillingSDK for iOS (`github.com/stripe-samples/billing-ios-sdk`) — a higher-level private preview SDK wrapping subscription purchase, entitlement checking, and customer portal into a unified iOS experience. Distinct from the lower-level `stripe-ios` SDK.

## Status

**Private preview** — requires Stripe account access to private preview.

The May 13, 2026 guide supplied this access prerequisite. The separate [[#November 2026 BillingSDK for iOS guidance|November capture]] leaves availability unspecified.

## Requirements

- iOS 15.0+ and macOS 12.0+
- Xcode 15.0+
- Backend server creating Customer Sessions
- SPM install via `https://github.com/stripe-samples/billing-ios-sdk`

## Architecture

```
iOS App ←→ BillingSDK ←→ Customer Session endpoint (your backend) ←→ Stripe
```

Backend creates a Customer Session with these components enabled: `buy_button`, `active_entitlements`, `customer_portal`. Returns `{clientSecret, expiresAt, customer}` to the SDK. HTTP 401 → SDK enters unauthenticated state.

Backend API version used in example: `2025-07-30.basil`.

## SDK initialization

```swift
let config = BillingSDK.Configuration(
    publishableKey: "pk_test_...",
    maximumStaleEntitlementsDuration: TimeInterval(60 * 5) // 5 min cache TTL
)
let billing = BillingSDK(configuration: config)
billing.setCustomerSessionProvider { await fetchCustomerSession() }
billing.onEntitlementsChanged { updatedEntitlements in ... }
```

Thread-safe — all methods can be called from any thread.

## Authentication

`setCustomerSessionProvider` — async callback the SDK calls whenever it needs to authenticate. Returns `UBCustomerSessionDetails?`:
- Returns `nil` → unauthenticated state (e.g. HTTP 401 from backend)
- `billing.reset()` on sign-out to clear session + caches

## Buy buttons

```swift
let button = try await billing.getBuyButton(id: "buy_btn_xxx")
button.view()  // SwiftUI view; or access raw data for custom UI
```

- Linked to a specific Stripe product/price via Dashboard
- **Works unauthenticated** — creates a new Customer during purchase if needed
- Products should have Entitlements attached if entitlement checking is used

## Entitlements

```swift
// Boolean check
let has = try await billing.hasEntitlement(lookupKey: "premium_tier")

// Full list (forceRefresh bypasses cache)
let all = try await billing.getActiveEntitlements(forceRefresh: true)

// Change listener
billing.onEntitlementsChanged { updatedEntitlements in ... }
```

- Returns empty array when unauthenticated
- Cache TTL controlled by `maximumStaleEntitlementsDuration`

## Customer portal

```swift
let portal = try await billing.getCustomerPortal()
portal.presentCustomerPortal(from: viewController) // in-app (recommended)
// or
portal.redirectToCustomerPortal() // opens in browser
```

- **Requires authenticated session** — throws `.unauthenticated` if no session
- Lets users manage subscriptions, payment methods, billing info

## Key behavioral differences from stripe-ios SDK

| Feature | BillingSDK (this) | stripe-ios |
|---|---|---|
| Buy buttons | Built-in, Dashboard-configured | Not built-in |
| Entitlements | Built-in (`hasEntitlement`) | Not built-in |
| Customer portal | Built-in (`getCustomerPortal`) | Separate integration |
| Auth model | Customer Sessions | STPAPIClient + publishable key |
| Status | Private preview | GA |

The BillingSDK availability stated in this comparison applies to the May 13, 2026 guide. See [[#November 2026 BillingSDK for iOS guidance|the November capture]] for the later requirements and unresolved availability.

## November 2026 BillingSDK for iOS guidance

The [November 7, 2026 guide](https://docs.stripe.com/billing/subscriptions/manage-ios) covers a BillingSDK for iOS integration with Buy Buttons, active Entitlements and subscription management in the customer portal. It requires a Customer Sessions backend, Stripe API version **`2026-08-26.dahlia` or later**, iOS 15+, macOS 12+ and Xcode 15+. For Swift Package Manager, the capture links `github.com/stripe/billing-ios-sdk` and directs adding the `BillingSDK` product. This is a separate library from [[stripe-ios-sdk]] and a different flow from [[source-stripe-build-subscriptions#November 2026 iOS Mobile Payment Element|native PaymentSheet subscription confirmation]] (November raw lines 5–31 and 103–114).

The May 13 [`manage-subscriptions-ios` capture](https://docs.stripe.com/billing/subscriptions/manage-subscriptions-ios) named private-preview access as a prerequisite, used `github.com/stripe-samples/billing-ios-sdk` for the package, and showed `2025-07-30.basil` in the backend example. The November `manage-ios` capture gives the new minimum and package link and omits the private-preview prerequisite. These dated guide differences leave account rollout, current eligibility, package release, redirects and repository migration unverified (May raw lines 1–17, 52–55 and 106–114; November raw lines 1–18 and 103–114).

### Customer Session boundary

The backend verifies the signed-in user, creates or retrieves that user’s Stripe Customer, enables `buy_button`, `active_entitlements` and `customer_portal`, and returns `clientSecret`, `expiresAt` as Unix seconds and `customer` as the Customer ID. The client uses its publishable key and an asynchronous `setCustomerSessionProvider`. The SDK calls the provider when it needs to authenticate. The example maps HTTP 401 to a `nil` provider response and unauthenticated SDK state. Call `billing.reset()` on sign-out to clear session data and caches. The example server handles `/authenticate`, while the app calls `/customer-session`. The integration needs matching routes (November raw lines 33–101, 116–216 and 399–415).

- [[source-stripe-api-customer-sessions-create#August 2026 Dahlia Customer Session portal and entitlements components]] — 2026-08-26.dahlia reference. Dated Customer Session component inputs, readback and Payment Element boundary.

### Buy Buttons, Entitlements and portal

A Dashboard-configured Buy Button is linked to a Product and Price. It works without an authenticated session, and the SDK creates a Customer during purchase if needed. For feature checks, the guide shows `hasEntitlement(lookupKey:)`, `getActiveEntitlements(forceRefresh: true)` and `onEntitlementsChanged`. Configure acceptable cache staleness with `maximumStaleEntitlementsDuration`. By contrast with the Buy Button behavior, without a session `getActiveEntitlements()` returns an empty array, and `getCustomerPortal()` throws `.unauthenticated`. With an active authenticated session the guide shows in-app presentation or browser redirection. Its purchase, access and sign-out scenarios are instructions for sandbox testing (November raw lines 130–147 and 218–432).

## Related pages

- [[stripe-billing-ios-sdk]] — concept page
- [[stripe-ios-sdk]] — lower-level stripe-ios SDK
- [[stripe-entitlements]] — entitlements concept
- [[stripe]] — company page

## Raw Sources

- [[raw/stripe-billing-subscriptions-manage-ios-2026-11-07|November 2026 BillingSDK for iOS guidance (438 lines)]]
- [[stripe-billing-ios-sdk-2026]] — verbatim Stripe docs webpage
