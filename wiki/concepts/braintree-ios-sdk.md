---
title: "Braintree iOS SDK"
type: concept
category: technology
tags: [braintree, ios, mobile, swift, paypal, venmo, apple-pay, cards, 3d-secure]
---

## Braintree iOS SDK

Braintree iOS is a modular native SDK for accepting cards and alternative payment methods in iOS applications. Payment-specific clients use a Braintree client token or tokenization key, perform any required native, browser, or app-switch flow, and return a Braintree payment-method nonce for merchant-server processing.

## Current Baseline

For the latest retained release, see `7.14.0` below: iOS 15+, a dedicated Pay Later checkout button and no CocoaPods support. The earlier requirements are version-specific.

The first retained baseline is `braintree-ios@7.9.0` at exact SHA `4e987ca19f03b65a0d303b4c3ec95e0c723be971`. It requires iOS 16+, Xcode 16.2+, and Swift 5.10+.

The package exposes separate modules for Core, Card, Apple Pay, PayPal, Venmo, Local Payment, SEPA Direct Debit, 3D Secure, Data Collector, Shopper Insights, American Express, PayPal Messaging, and UIComponents. Source availability does not establish merchant configuration, buyer eligibility, or regional availability.

## Authorization and Nonce Boundary

Feature clients initialize directly from a client token or tokenization key. Successful card, wallet, and alternative-payment flows return typed subclasses of `BTPaymentMethodNonce`; the merchant sends the nonce to a Braintree server integration to create the transaction.

Some capabilities require stronger authorization context. For example, 3D Secure lookup requires a client token, and client-side Venmo vaulting requires a client token generated with a customer ID.

## PayPal and Venmo

PayPal and Venmo are independent Braintree modules, not funding-source variants of one native client:

- PayPal supports checkout, vault, checkout-with-vault billing agreement consent, recurring-billing metadata, Pay Later or Credit offers, and an optional PayPal app-switch path. The v7 app-switch API is beta and its source comments limit it to production.
- Venmo uses a merchant HTTPS universal link, opens the Venmo app when installed, and otherwise falls back to the buyer's default browser. Requests distinguish `.singleUse` from `.multiUse`.
- Client-side Venmo vaulting requires `paymentMethodUsage: .multiUse`, `vault: true`, and a customer-scoped client token. A multi-use nonce may instead be vaulted by the merchant server; a single-use request cannot be vaulted.

The removed PayPal Native Checkout module is not the replacement path. The v7 migration guide directs merchants to Braintree's PayPal web flow.

## Apple Pay and Recurring Boundary

`BTApplePayClient` checks merchant and device support, creates a partially configured `PKPaymentRequest`, and tokenizes an authorized `PKPayment` into a Braintree Apple Pay nonce. The merchant still supplies summary items and presents the Apple Pay sheet.

The demo attaches a `PKRecurringPaymentRequest`, but the retained SDK source does not implement a subscription scheduler or a complete merchant-initiated stored-token lifecycle. Treat the recurring sheet as buyer-facing Apple Pay request metadata, not proof that subsequent charges are configured.

## Cards, 3D Secure, and UI

Card tokenization selects GraphQL when the remote Braintree configuration enables it and otherwise uses the REST card endpoint. UIComponents supplies a SwiftUI `CardFields` form with validation and merchant-controlled submission, plus branded PayPal and Venmo buttons that invoke the corresponding tokenize flows.

The 3D Secure module performs a v2 lookup and optional Cardinal challenge around a card nonce. It requires the merchant configuration JWT and a request delegate; 3D Secure v1 is explicitly unsupported.

## `7.10.0` Campaign Context and Venmo Identity

Compared with `7.9.0`, `braintree-ios@7.10.0` adds optional campaign-ID objects to the PayPal Checkout initializer (`campaigns: [BTPayPalCampaign]?`) and beta Shopper Insights session initializer (`payPalCampaigns: [ShopperInsightsCampaign]?`). Nonempty arrays encode as `paypal_campaigns` for checkout and `paypalCampaigns` in GraphQL session/recommendation inputs; nil or empty arrays are omitted. Passing campaign IDs does not establish campaign eligibility or create a campaign.

Recommendation results expose optional ISO-8601 `expiresAt` as a string, not an SDK-enforced timer. Vaulted Venmo nonce parsing now fills `externalID` from `details.commonId`; absent data can still yield nil. The non-vaulted payment-context parser continues to use `payerInfo.externalId`. See [[source-github-braintree-ios]] and [[changelog-github-braintree-ios]].

## `7.11.0` Risk Framework Packaging

`braintree-ios@7.11.0` replaces locally bundled PPRiskMagnes with the `paypal-risk-ios` 5.6.0 package/PayPalRisk product (SPM), PayPalRisk 5.6.0 pod (CocoaPods), and hosted PayPalRisk binary manifest (Carthage). Release notes describe a revoked-signing-certificate fix and a static-to-dynamic framework transition. Carthage consumers must update XCFrameworks and embed PPRiskMagnes; source import remains `PPRiskMagnes`. The snapshot establishes declarations and migration guidance, not binary signature/build/runtime proof. See [[source-github-braintree-ios]].

## `7.12.0` Compatibility and Messaging Dependency

`braintree-ios@7.12.0` release notes announce Xcode 27/iOS 27 support; SPM and CocoaPods still declare an iOS 16 minimum in this snapshot. PayPalMessages moves from 1.0.0 to 2.0.0 across SPM, CocoaPods and Carthage. This dependency update alone does not establish new messaging eligibility or binary behavior. Card request-model and campaign-model paths move without content changes; CocoaPods expands its Card source glob recursively. The Amex demo becomes SwiftUI, tokenizes a card, requests rewards balance and passes the tokenized nonce to the completion callback on its non-error response path. See [[source-github-braintree-ios]]; not build/payment proof.

## `7.13.0` iOS 15 and PayPal Return Handling

`braintree-ios@7.13.0` lowers the declared minimum from iOS 16 to iOS 15 in SPM, CocoaPods, README and migration guidance; Xcode 16.2 and Swift 5.10 remain the documented floor. Older iOS 16 declarations above describe their retained versions, not the new release.

PayPal return tokenization now runs on MainActor and wraps its account POST in a finite UIKit background task. Expiry cancels the request task and ends background execution; cleanup also ends it on completion. CancellationError or URLError.cancelled maps to `BTPayPalError.returnBackgroundTaskExpired` (code 15), without an independent expiry-cause check. Do not treat this error alone as proof of OS expiry or promise unlimited background completion. Other request errors retain their identity.

Locale, card-brand regex and CVV-delay implementations adopt iOS 15-compatible APIs. The Apple Pay demo wraps the native PKPaymentButton, and its recurringPaymentRequest remains explicitly gated to iOS 16+. A lower SDK floor does not enable that recurring metadata on iOS 15. See [[source-github-braintree-ios]] and [[changelog-github-braintree-ios]]; not build or payment proof.

## Unreleased `default-branch@9cfa623`: GraphQL Response Formats

The exact-SHA ref `9cfa6232f165285ee7cfbdb644329c7e7a97c180` (commit 2026-10-29; ingested 2026-10-30) changes the shared GraphQL `Braintree-Version` header from `2018-03-06` to `2024-08-23`. This is unreleased evidence after `braintree-ios@7.13.0`, not a new package version or a retroactive change to that release. REST API version, package declarations and SDK version string remain unchanged.

Its unreleased notes announce uppercase `YES`/`NO`/`UNKNOWN` for six `BTBinData` flags, two-letter `countryOfIssuance`, and two-letter Venmo address `countryCodeAlpha2`. These are upstream-described response changes, not locally executed gateway results. Card tokenization still selects GraphQL only when configured; do not generalize the header change to all REST responses.

> [!warning] Contradiction
> The new upstream notes announce uppercase BIN values, but unchanged `BTBinData` comments still list `Yes`/`No`/`Unknown`, and absent values still fall back to `"Unknown"`. Response strings pass through without local normalization; country parsing likewise does not convert three-letter codes. Audit case-sensitive comparisons and country-code expectations without assuming every value is uppercase or present. See the reciprocal warning in [[source-github-braintree-ios]] and the exact-ref entry in [[changelog-github-braintree-ios]].

## `7.13.1` Released GraphQL Response Formats

`braintree-ios@7.13.1` ships the header correction previously seen at `9cfa623`. For apps moving from 7.13.0, review case-sensitive checks on the six BIN flags and mappings for card issuance and Venmo billing or shipping countries. The release describes uppercase flags and two-letter country codes, not changes to Venmo authorization, vaulting or nonce creation. See [[source-github-braintree-ios]] and [[changelog-github-braintree-ios]].

> [!warning] Contradiction
> The 7.13.1 notes use `UNKNOWN`, but `BTBinData` still supplies `"Unknown"` when a flag is missing. Accept both when reading mixed-version data. Keep an absent country distinct from a valid two-letter value. The SDK passes through supplied country strings and does not convert legacy data.

## `7.14.0` Pay Later Button and Package Migration

`braintree-ios@7.14.0` adds a branded SwiftUI `PayPalPayLaterButton` in `BraintreeUIComponents`. The checkout request already supported Pay Later in 7.13.1. The new button launches checkout; `BTPayPalMessagingView` displays promotional messaging. Showing either does not establish buyer eligibility.

Use two `BTPayPalCheckoutRequest` instances for two buttons on the same cart. The Pay Later initializer sets `offerPayLater = true` on the supplied object before a tap. An ordinary `PayPalButton` holding that same object would then send the flag too. Separate objects do not mean two orders. Tokenize only the buyer's chosen flow, then submit the resulting nonce to the merchant server once. A loading indicator clearing on foreground return is not a payment result.

The Pay Later button takes a checkout request, not a standalone `BTPayPalVaultRequest`. It does not set `offerCredit` or request a billing agreement. Keep those decisions separate; no financing approval, vault creation or subsequent charge follows from rendering the button. See [[source-github-braintree-ios]] and [[changelog-github-braintree-ios]].

> [!warning] Contradiction
> The 7.14.0 README still lists CocoaPods and shows pod commands. Its specific migration notice identifies 7.13.1 as the final supported release, and the 7.14.0 tag removes the podspec. Use Swift Package Manager (preferred), Carthage or manual XCFramework integration for 7.14.0. Earlier pod instructions describe older versions.

## Prebuilt iOS Drop-in

**Migration dates.** Braintree stopped updating iOS Drop-in v9 on October 1, 2026. Payment processing remains supported for one year. On October 1, 2027, assistance ends and Braintree may suspend processing at any time. Migrate to the modular Braintree iOS SDK before then. The README change at `default-branch@42749c1` is documentation only; it does not upgrade `BraintreeDropIn@9.14.0` or add modular v7 compatibility. [[source-github-braintree-ios-drop-in]]

### Historical schedule

The additive `default-branch@ae66bc6` documentation delta (ingested 2026-10-27) preserves the `9.14.0` implementation baseline. Its README schedules deprecation/no updates from September 1, 2026 and unsupported status from September 1, 2027, after which processing can be suspended; it directs migration to the independently versioned modular Braintree iOS SDK. No retained payment source or dependency changed. [[source-github-braintree-ios-drop-in]] [[changelog-github-braintree-ios-drop-in]]

> [!warning] Contradiction
> **Dates reconciled 2026-12-28.** The September dates and Inactive label belong to `ae66bc6`. The notice and v9 table at `42749c1` now agree with the [[source-braintree-drop-in-setup-and-integration-ios-v7|setup guide]] on October and mark v9 Deprecated. The README's Feedback section still says active development; that conflicts with the dated notice and does not promise updates. [[source-github-braintree-ios-drop-in]]

### Release baseline

`BraintreeDropIn@9.14.0` is an independently versioned UIKit payment-selection package, not part of the `braintree-ios@7.9.0` release. It supports iOS 12+, Xcode 15+, and Swift 5.9 and requires the older `braintree_ios` 5.27 dependency line. Do not apply modular v7 behavior to this Drop-in baseline without a compatible release.

Drop-in can present cards, PayPal, Venmo, Apple Pay, saved methods, vault management, and card 3D Secure. Most selections return a nonce for merchant-server processing. Apple Pay is an exception: selection returns only the method type, after which the merchant presents the Apple Pay sheet and tokenizes the payment separately. Venmo is listed only when remote configuration enables it and the Venmo app is available for app switch; the default generated Venmo request sets `vault = true`.

The repository includes SwiftUI wrapper examples but does not officially support SwiftUI. A future cross-platform mobile Drop-in comparison should combine this source with the independently ingested Android Drop-in evidence.

## Version Boundary

The v7 migration moves request properties into initializers, changes feature clients to direct authorization initializers, renames Local Payment and 3D Secure start methods, requires universal-link handling for Venmo, and removes PayPal Native Checkout. Exact release `7.9.0` only aligns the BraintreeUIComponents minimum deployment target with iOS 16; broader v7 behavior comes from the cumulative exact-SHA baseline.

## Related

The December 26 [[source-braintree-docs-guides-drop-in-overview-ios-v7|overview]] and [[source-braintree-docs-start-hello-client-ios-v7|client guide]] agree with the [[source-github-braintree-ios-drop-in|corrected README]] at `42749c1`. Unsupported status is a risk of suspension, not a scheduled payment shutdown.

- [[source-braintree-docs-guides-drop-in-overview-ios-v7]] - 2026-12-26 · Drop-in overview for iOS v7 excludes v7 support, directs Drop-in users to the v5 guide and calls for migration to the Braintree iOS SDK before Drop-in support ends October 1, 2027
- [[source-braintree-docs-guides-hosted-fields-overview-ios-v7]] - 2026-12-26 · iOS v7 Hosted Fields overview limits Hosted Fields to JavaScript, directs iOS developers to Card Fields and requires merchants to present their privacy notice to buyers at or before collection
- [[source-braintree-docs-start-hello-client-ios-v7]] - 2026-12-26 · Braintree iOS v7 client setup guide excluding Drop-In UI, pointing to iOS v5 setup documentation and directing Drop-in SDK users to migrate to the Braintree iOS SDK

- [[source-braintree-docs-guides-hosted-fields-examples-ios-v7]] - 2026-09-16 iOS v7-routed Hosted Fields examples snapshot whose entire substantive body says Hosted Fields is available only for JavaScript; route and availability navigation only, not a native iOS example, setup, current-support, exact-SDK behavior, runtime or payment-execution proof

- [[source-braintree-docs-guides-hosted-fields-events-ios-v7]] - 2026-09-16 iOS v7-routed Hosted Fields Events snapshot whose only substantive body says Hosted Fields is available only for JavaScript; route and availability navigation only, not native iOS event behavior, current support, exact-SDK/GitHub behavior or payment-execution proof

- [[source-braintree-docs-guides-hosted-fields-setup-and-integration-ios-v7]] - 2026-09-16 iOS v7-routed website snapshot titled Setup and Integration whose captured body only says Hosted Fields is available for JavaScript; route and platform-availability navigation only, not an iOS setup procedure, native API, current-support, exact-SDK or GitHub behavior, merchant eligibility, runtime, or payment-execution proof

- [[source-braintree-docs-guides-hosted-fields-faq-ios-v7]] - 2026-09-16 iOS v7-routed Hosted Fields FAQ snapshot whose complete body says Hosted Fields is available only for JavaScript; route and platform-scope navigation only, not iOS troubleshooting, native API, current-support, exact-SDK/GitHub-behavior or payment-execution proof

- [[source-braintree-docs-guides-paypal-paypal-credit-ios-v7]] - 2026-09-16 Braintree website iOS v7-routed availability snapshot whose only substantive body says PayPal Credit is unavailable in the captured `iOS v5v6v7 SDK` wording and directs readers to an unread Pay Later offers guide; navigation and availability-notice evidence only, not a discrete-version claim, current-support statement, exact-package or GitHub behavior, account eligibility, financing approval, server processing, or payment-execution proof

- [[source-braintree-docs-guides-hosted-fields-upgrading-from-custom-ios-v7]] - 2026-09-16 iOS v7-routed website snapshot whose captured body says Hosted Fields is available only for JavaScript; route and availability navigation only, not iOS migration, native API, current-support, exact-SDK/GitHub-behavior or payment-execution proof

- [[source-braintree-docs-guides-paypal-commerce-ios-examples]] - historical, unversioned PayPal Commerce iOS examples snapshot illustrating a store purchase image sequence and routing to GitHub example directories for standalone, modal and parent-controlled tab-bar store presentation; distinct from modular `braintree-ios`, and not current repository-content, build, SDK-support, runtime or completed-payment proof

- [[source-braintree-docs-guides-paypal-commerce-ios-barcode-scanning]] - historical, unversioned PayPal Commerce iOS barcode-scanning snapshot for a UPC-search store's plist enablement, device-support check, scanner presentation, match-result navigation and captured QR URL examples; distinct from modular `braintree-ios`, and not current availability, exact-SDK, runtime-device support, inventory-result, purchase or payment-execution proof

- [[source-braintree-docs-guides-paypal-mobile-checkout-ios-v7]] - 2026-12-26 · PayPal Mobile Checkout eligibility for custom client integrations on Android v4.13+ and iOS v5.11+, regional web fallback and Drop-in UI and JavaScript exclusions

- [[source-braintree-docs-guides-paypal-commerce-ios-installation-without-cocoapods]] - historical, unversioned PayPal Commerce iOS manual-installation snapshot for copying the `PayPalCommerce` directory, installing its tested dependency versions and retaining acknowledgements attribution; distinct from modular `braintree-ios` and not current dependency, exact-package, build, runtime or payment-execution proof

- [[source-braintree-docs-guides-paypal-commerce-ios-url-specs]] - historical, unversioned PayPal Commerce iOS custom-URL formatting snapshot for product, variant, category and search deep links using an app-specific Commerce Panel scheme; distinct from modular `braintree-ios` and not current availability, exact-SDK, runtime-navigation or payment-execution proof

- [[source-braintree-docs-guides-paypal-commerce-ios-facebook-login]] - historical, unversioned PayPal Commerce iOS Facebook Login client-configuration snapshot for Commerce Panel App ID, plist URL/query schemes and captured transport exceptions; distinct from modular `braintree-ios` and not current SDK, Facebook-authentication, security, availability, runtime-login or payment-execution proof

- [[source-braintree-docs-guides-paypal-commerce-ios-paypal-commerce-delegate]] - historical, unversioned PayPal Commerce iOS delegate snapshot for modal dismissal callbacks and app-owned visibility handling in embedded or custom-button presentation; distinct from modular `braintree-ios` and separately versioned GitHub evidence, and not current availability, exact-SDK, runtime or payment-execution proof

- [[source-braintree-docs-guides-paypal-paypal-sdk-migration-guide-ios-v7]] - `/ios/v7` website route whose collected body is a sparse JavaScript v3 custom PayPal migration notice that explicitly excludes iOS; navigation and mismatch evidence only, not iOS v7 migration, current support, or exact-version GitHub implementation evidence

- [[source-braintree-docs-guides-paypal-commerce-ios-initial-theming-and-configuration]] - 2026-09-16 unversioned PayPal Commerce iOS snapshot for optional initial plist and asset theming that PayPal Commerce Panel settings can override; distinct from the modern modular `braintree-ios` package and not current SDK, runtime-theme, availability or payment-execution proof

- [[source-braintree-docs-guides-paypal-checkout-with-vault-ios-v7]] - 2026-09-16 Braintree website iOS v7 route for a PayPal checkout request that combines an immediate charge with Billing Agreement consent and future-use vaulting, distinct from Billing Without Purchase; preserves the optional recurring metadata and `amountBreakdown` exclusions, and is not exact-package, current eligibility/enablement, runtime or payment-execution proof


- [[source-braintree-docs-guides-paypal-commerce-ios-launch-checklist]] - 2026-12-26 · Unversioned PayPal Commerce iOS SDK launch checklist covering setup priorities, credential obfuscation and OAuth clients for multiple apps sharing one store

- [[source-braintree-docs-guides-paypal-commerce-ios-overview]] - historical, unversioned PayPal Commerce iOS SDK overview snapshot for its closed-beta mobile-store purpose, standalone/embedded/product-button use cases, ecommerce-platform operating boundary and iOS 8.0–10.0 requirements; distinct from modular `braintree-ios`, and not current eligibility, enablement, exact-package, runtime or payment-execution proof

- [[source-braintree-docs-guides-paypal-commerce-ios-product-cards]] - historical, unversioned PayPal Commerce iOS product-card snapshot for SDK-provided search-term or product-group views and app-owned `PPCProduct` purchase initiation; distinct from modular `braintree-ios`, and not current availability, exact-SDK, runtime or completed-purchase proof

- [[source-braintree-docs-guides-paypal-client-side-ios-v7]] - 2026-12-26 · Braintree iOS v7 PayPal client setup, SDK button authentication and nonce handling, CocoaPods migration and certificate warning

- [[source-braintree-docs-guides-shopper-insights-ios-v7]] - 2026-09-16 Braintree website iOS v7 route for beta Shopper Insights customer-session creation/update, PayPal or Venmo recommendations, qualified checkout presentment and display/selection analytics; preserves consent, client-token, SDK-availability and historical certificate conditions, and is not current availability, merchant eligibility, recommendation-result or payment-execution proof

- [[source-braintree-docs-guides-paypal-vault-ios-v7]] - 2026-09-16 Braintree website iOS v7 route for PayPal vault-request tokenization and nonce handoff, with required device data for non-recurring Vault transactions, separately qualified App Switch navigation, merchant-displayed amount/currency and a dated certificate warning; not current SDK support, enablement or payment-execution proof

- [[source-braintree-docs-guides-paypal-messaging-ios-v7]] - 2026-12-26 · Braintree iOS v7 guide to PayPal Pay Later messaging for eligible native SDK merchants, Drop-in exclusion and CocoaPods migration

> [!warning] Contradiction in the December 26 iOS v7 guides
> The messaging guide creates `BTAPIClient` and passes it to `BTPayPalMessagingView(apiClient:)` (lines 71 and 145–151). The migration guide says the SDK creates the client internally and shows `BTPayPalMessagingView(authorization:)` (lines 25–26 and 181–185). Neither page establishes that both forms work in 7.14.0. Compare [[source-braintree-docs-guides-paypal-messaging-ios-v7]] and [[source-braintree-client-sdk-migration-ios-v7]].


- [[source-braintree-docs-guides-paypal-app-switch-ios-v7]] - 2026-09-16 Braintree website iOS v7 route for beta PayPal App Switch setup and checkout/vault opt-in, including US/custom-integration eligibility, authentication-session fallback, Universal Link returns and specially conditioned Sandbox testing; preserves the website-versus-implementation environment conflict and does not establish current support, enablement or payment execution

- [[source-braintree-docs-guides-paypal-testing-go-live-ios-v7]] - 2026-09-16 Braintree website iOS v7 route for mocked versus linked PayPal sandbox testing, eligibility-qualified App Switch with `ASWebAuthenticationSession` fallback, and production credentials kept in server-side configuration with a dedicated Account Admin API-user warning and unchanged client-token configuration; preserves real-card/fee warnings and the unresolved website-versus-exact-SHA App Switch environment scope, and is not sibling-platform, current-availability, direct-PayPal, execution, settlement or funding proof

- [[source-braintree-docs-guides-paypal-checkout-with-paypal-ios-v7]] - 2026-09-16 website iOS v7 route for PayPal one-time checkout request tokenization, optional customization and App Switch navigation, preserving the historical mobile-certificate warning and the linked iOS v6 App Switch boundary; not current exact-package behavior, direct PayPal authority or payment-execution proof

- [[source-braintree-docs-guides-venmo-client-side-ios-v7]] - 2026-12-26 · Braintree iOS v7 Venmo client guide covering button eligibility, Sandbox setup, tokenization, vaulting and CocoaPods migration

- [[source-braintree-docs-guides-paypal-commerce-ios-setup]] - historical, unversioned PayPal Commerce iOS SDK setup snapshot for CocoaPods, Commerce Panel OAuth configuration, URL/app-delegate callbacks, optional platform integrations and store presentation; distinct from modular `braintree-ios` and its GitHub evidence, and not current enablement or payment proof

- [[source-braintree-docs-deprecated-client-side-encryption-ios-library]] - deprecated legacy iOS payment-form and client-side-encryption snapshot with merchant-server/gateway and production-versus-sandbox key boundaries; not current SDK support, PCI-compliance, authorization, or payment proof
- [[source-braintree-local-payment-methods-configuration-ios-v7]] - website iOS v7-routed Local Payment Methods prerequisite checklist for linked PayPal account, client authorization, client/server/webhook responsibilities and environment-specific success, preserving the historical certificate deadline and exact-package/execution boundaries
- [[source-braintree-local-payment-methods-client-side-custom-ios-v7]] - 2026-12-26 · iOS v7 custom Local Payment Methods requests, Swift sample defect, webhook requirement and CocoaPods migration
- [[source-braintree-drop-in-customization-ios-v7]] - 2026-09-16 website snapshot from an iOS v7 Drop-in customization route, retained for lifecycle and SDK-routing notices; the route is not evidence of iOS v7 Drop-in support

- [[source-braintree-drop-in-setup-and-integration-ios-v7]] - captured iOS v7-routed Drop-in setup snapshot whose body says v7 is not supported through Drop-in, routes Drop-in users to v5, and carries dated 2026/2027 lifecycle and migration notices; not current support or payment-processing evidence
- [[source-braintree-credit-cards-client-side-ios-v7]] - website iOS v7 standard client-side guide to Card Fields setup, validity-driven merchant submission, nonce/error completion and server handoff
- [[source-braintree-authorization-tokenization-key-ios-v7]] - iOS v7 website guide to static, reduced-privilege tokenization-key authorization and its environment, lifecycle, capability, and historical certificate boundaries
- [[source-braintree-client-sdk-migration-ios-v7]] - 2026-12-26 · Braintree iOS SDK v6-to-v7 migration guide covering installation options, initializer changes, Venmo fallback and PayPal Native Checkout removal
- [[source-braintree-client-sdk-setup-ios-v7]] - collected iOS v7 client-SDK setup guide for platform requirements, installation routing, app-return setup and location-permission configuration, with dated certificate and security notices
- [[source-braintree-client-sdk-deprecation-policy-ios-v7]] - historical iOS-routed website policy for relative OS support, client-SDK lifecycle categories and version-status lookup routes; not current v7 support evidence
- [[source-braintree-paypal-messaging-javascript-v3]] - snapshot route whose retained body states Pay Later Messaging availability for merchants using the latest native iOS and Android SDKs, requires native-app integration eligibility and excludes Drop-in

- [[source-github-braintree-ios]] - cumulative exact-SHA implementation evidence
- [[changelog-github-braintree-ios]] - package-qualified release ledger
- [[source-github-braintree-ios-drop-in]] - independently versioned prebuilt iOS Drop-in baseline
- [[changelog-github-braintree-ios-drop-in]] - package-qualified iOS Drop-in release ledger
- [[braintree-android-sdk]] - independently versioned native Android SDK
- [[braintree-web-sdk]] - independently versioned browser SDK
- [[paypal-braintree-integration]] - Braintree PayPal processing boundary
- [[recurring-payments]] - consent, storage, and later-charge requirements
- [[braintree]] - company page
