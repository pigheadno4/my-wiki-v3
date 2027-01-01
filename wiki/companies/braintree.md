---
title: "Braintree"
type: company
tags: [braintree, payments, checkout, graphql, javascript-sdk, node-js-sdk, php-sdk, ruby-sdk, android-sdk, ios-sdk, popup-bridge, webview, card-brand-detection, input-formatting, uuid, secure-random, developer-tooling, github-actions]
source_count: 877
---

## Overview

Braintree is represented in this wiki by seventeen independently tracked repositories: the GraphQL API contract, Node.js, PHP, and Ruby server SDKs, modular Braintree Web SDK, prebuilt Braintree Web Drop-in UI, native Braintree Android and iOS SDKs, separately versioned Android and iOS Drop-in UIs, independent Android and iOS PopupBridge WebView transports, the standalone `credit-card-type` detector, the `restricted-input` formatter, the shared `@braintree/uuid` utility, mobile SDK review tooling, and web SDK release automation. Client SDKs produce payment-method nonces for server processing; the server SDKs perform gateway operations; PopupBridge only transports browser popup results; `credit-card-type` infers likely card brands; `restricted-input` formats browser input; `@braintree/uuid` generates internal identifiers; and SDK tooling concerns engineering operations. The GraphQL schema describes a separate API contract. Their commit or package identities and evidence histories remain separate.

## Website Documentation

860 independently reviewed website sources complement the seventeen repository
sources. Their collected documentation scope remains separate from exact-SHA
implementation evidence:

### December 2026 website guides and API references (B48)

- [[source-braintree-docs-guides-3d-secure-step-by-step-integration-javascript-v3]] - 2026-12-26 · JavaScript v3 3DS integration with Hosted Fields (SDK 3.92.0 or higher) and server-side GraphQL lookup requiring device data and potentially consuming the payment method
- [[source-braintree-docs-guides-ach-client-side-javascript-v3]] - 2026-12-26 · Braintree JavaScript v3 ACH Direct Debit guide for eligible merchants outside Drop-in UI, covering required checkout mandates, client tokenization and server-side vaulting and verification before charging
- [[source-braintree-docs-guides-apple-pay-client-side-javascript-v3]] - 2026-12-26 · Braintree Apple Pay web integration with JavaScript v3 (3.4.0+), merchant validation, server nonce handoff, required MPAN support for Visa recurring payments and Safari 16.5+ limits on recurring, automatic reload and deferred requests
- [[source-braintree-docs-guides-client-sdk-setup-javascript-v3]] - 2026-12-26 · JavaScript v3 client setup guide comparing Drop-in and custom Hosted Fields, with required client loading, optional payment components and guidance to update each component
- [[source-braintree-docs-guides-disputes-evidence-requirements-node]] - 2026-12-26 · Unversioned Node.js dispute evidence guide for merchants with Control Panel dispute access, covering reason codes, evidence categories and required finalization before the reply-by date
- [[source-braintree-docs-guides-drop-in-setup-and-integration-javascript-v3]] - 2026-12-26 · JavaScript v3 Web Drop-in setup, PayPal Vault and Checkout, wallet prerequisites, Venmo redirect risks and nonce submission to the server. Migrate to the Braintree JavaScript SDK before support ends and payment processing may be suspended starting October 1, 2027
- [[source-braintree-docs-guides-fxaas-overview]] - 2026-12-26 · FXaaS overview for eligible UK and EU merchants with Braintree approval and an FXaaS contract, covering access by request, expiring SDK or GraphQL quotes and SDK transaction submission
- [[source-braintree-docs-guides-fxaas-integration-node]] - 2026-12-26 · Node.js FXaaS server integration for eligible UK and EU merchants with a signed contract and activated account, covering quote reuse, settlement rate risk and sandbox limits
- [[source-braintree-docs-guides-fxaas-reference]] - 2026-12-26 · FXaaS presentment and settlement currencies, conversion rules, account and country restrictions, and required EUR use for all transactions involving Bulgaria
- [[source-braintree-docs-guides-google-pay-client-side-javascript-v3]] - 2026-12-26 · Braintree JavaScript v3 custom Google Pay web integration covering the SDK 3.40.0 minimum for Google Pay v2, HTTPS and merchant ID requirements, browser readiness and nonce handoff to the server
- [[source-braintree-docs-guides-hosted-fields-setup-and-integration-javascript-v3]] - 2026-12-26 · JavaScript v3 Hosted Fields setup and card tokenization guide covering nonce handoff to the server, tokenization errors and recommended verification when vaulting, with a 3.147.0 sample and 3.92.1 API references
- [[source-braintree-docs-guides-local-payment-methods-client-side-custom-javascript-v3]] - 2026-12-26 · Braintree JavaScript v3 custom local payment checkout, required webhooks and mobile app fallback, redirects from 3.111.0 and iframe redirects from 3.115.0 with domain registration in both sandbox and production
- [[source-braintree-docs-guides-paypal-client-side-javascript-v3]] - 2026-12-26 · Braintree JavaScript v3 guide to PayPal SDK v5 and v6 checkout, vaulting and billing agreements, with a required client token for v6 and transaction eligibility checks for Pay Later
- [[source-braintree-docs-guides-paypal-paypal-credit-javascript-v3]] - 2026-12-26 · Deprecated Braintree JavaScript v3 PayPal Credit guide for eligible merchants using Vault or Checkout, superseded by Pay Later Offers. SDK minimum 3.14.0, examples 3.90.0 or later
- [[source-braintree-docs-guides-paypal-vault-javascript-v3]] - 2026-12-26 · Braintree JavaScript v3 PayPal Vault guide with SDK 3.90.0+ examples, consent and nonce handling, and required device data collection for non-recurring transactions from Vault records
- [[source-braintree-docs-guides-unionpay-client-side-javascript-v3]] - 2026-12-26 · Braintree JavaScript v3 guide to the deprecated UnionPay integration, credit card processing through Discover, customer network choice and enrollment before tokenization with or without Hosted Fields
- [[source-braintree-docs-guides-venmo-client-side-javascript-v3]] - 2026-12-26 · Braintree Venmo JavaScript v3 custom checkout guide covering mobile return limitations, desktop flows from 3.88.4, multi-site profile selection, single-use vaulting restrictions and 3.96.1 requirements for address collection and purchase amounts, with `totalAmount` optional for vaulting alone
- [[source-braintree-docs-reference-request-dispute-add-file-evidence-node]] - 2026-12-26 · Unversioned Braintree Node.js request reference for merchants with Control Panel dispute access to attach an `EVIDENCE_DOCUMENT` upload to an open dispute, including compelling evidence categories and file size limits
- [[source-braintree-docs-reference-request-report-transaction-level-fees-node]] - 2026-12-26 · Unversioned Braintree Node.js Transaction Level Fees report request reference covering the required disbursement date and default merchant account when `merchantAccountId` is omitted
- [[source-braintree-docs-reference-request-transaction-update-details-node]] - 2026-12-26 · Unversioned Braintree Node.js transaction update request reference covering the required `transactionId`, eligibility limited to `submitted_for_settlement`, dynamic descriptor enablement and PayPal invoice number uniqueness
- [[source-braintree-docs-reference-response-add-on-node]] - 2026-12-26 · Node.js server-side Add On response reference for billing cycle increments on successful application and fields that are always null depending on subscription attachment
- [[source-braintree-docs-reference-response-address-node]] - 2026-12-26 · Unversioned Braintree Node.js server-side Address response reference for Create, Find and Update, including the 50-address limit per Vault customer and the `phoneNumber` deprecation notice recommending `international_phone` where the response map is named `internationalPhone`
- [[source-braintree-docs-reference-response-discount-node]] - 2026-12-26 · Node.js server-side `Discount` response reference for `Discount: All`, including how successful application increments `currentBillingCycle` and which fields are always null depending on subscription attachment
- [[source-braintree-docs-reference-response-document-upload-node]] - 2026-12-26 · Unversioned Braintree Node.js server-side Document Upload response reference for `Document Upload: Create`, including file deletion after the date in `expiresAt`
- [[source-braintree-docs-reference-response-paypal-account-node]] - 2026-12-26 · Unversioned Node.js PayPal Account response reference covering third-party payment details and when a declined PayPal transaction leaves `email` unpopulated for a payment method not previously vaulted
- [[source-braintree-docs-reference-response-plan-node]] - 2026-12-26 · Node.js server-side Plan response reference for All, Create, Find and Update, including billing intervals and API overrides of subscription plan details for trial duration unit and trial period
- [[source-braintree-docs-start-hello-client-javascript-v3]] - 2026-12-26 · JavaScript v3 client setup with Drop-in 1.48.0, server-generated client tokens and nonce submission. Migrate to the Braintree JavaScript SDK following Drop-in deprecation on October 1, 2026. Support ends October 1, 2027, when payment processing may be suspended at any time
- [[source-braintree-docs-start-tutorial-hosted-fields-node]] - 2026-12-26 · JavaScript 3.147.0 Hosted Fields and Node.js/Express sandbox tutorial for a $10 sale with submission for settlement, with an unspecified Node SDK version and outdated test data
- [[source-braintree-graphql-integration-guides-paypal-checkout-with-vault]] - 2026-12-26 · Braintree GraphQL PayPal checkout-with-vault guide for immediate payment and future reuse with `requestBillingAgreement: true`, including conflicting charge mutation and response examples
- [[source-braintree-graphql-integration-guides-paypal-features-app-switch]] - 2026-12-26 · Braintree GraphQL PayPal App Switch guide for native apps and mobile web, including US merchant web fallback, verified native links and approval checks before vaulting or charging
- [[source-braintree-graphql-integration-guides-paypal-one-time-payments]] - 2026-12-26 · Braintree GraphQL guide to PayPal one-time payments without vaulting, covering redirect and unversioned `braintree.paypalCheckout` button tokenization, distinct risk IDs and capture through `chargePaymentMethod`
- [[source-braintree-graphql-integration-guides-paypal-overview]] - 2026-12-26 · Braintree GraphQL APIs-only PayPal guide covering single-use tokens, one-time and recurring payments, vaulting with or without an immediate payment, and same-country sandbox linking
- [[source-braintree-graphql-integration-guides-paypal-recurring-payments]] - 2026-12-26 · Braintree GraphQL guide to PayPal recurring billing agreements, prior vaulting and payer approval, with a conflicting one-time payment example
- [[source-braintree-graphql-integration-guides-paypal-risk-fraud-management]] - 2026-12-26 · Braintree GraphQL guide to passing `clientMetadataId` for PayPal risk evaluation when saving or charging a payment method and supplying device data except for recurring transactions initiated from Vault records
- [[source-braintree-graphql-integration-guides-paypal-test-go-live]] - 2026-12-26 · Braintree GraphQL PayPal testing and go-live guide covering linked sandbox testing for end-to-end checks, mock incompatibility with JavaScript v3 PayPal Checkout, and real charges and applicable fees on settled production tests
- [[source-braintree-graphql-integration-guides-paypal-transaction-management]] - 2026-12-26 · Braintree GraphQL PayPal guide to immediate capture and settlement after a successful `chargePayPalAccount` call, authorization without immediate capture, partial captures for multiple shipments and conditional seller protection
- [[source-braintree-graphql-integration-guides-paypal-vaulted-payments]] - 2026-12-26 · Braintree GraphQL guide to payer-approved PayPal vaulting without an immediate charge and later server-side payments using the vaulted ID, with conflicting tokenization inputs in the instructions and example
- [[source-braintree-articles-risk-and-security-card-brand-monitoring-programs-frequently-asked-questions]] - 2026-12-26 · Braintree monitoring FAQ covering chargeback ratios, fines and exit after one compliant month for Visa VAMP or three consecutive months below applicable thresholds for Mastercard ECP or EFM
- [[source-braintree-articles-risk-and-security-card-brand-monitoring-programs-mastercard-programs-excessive-chargeback-program]] - 2026-12-26 · Mastercard Excessive Chargeback Program guide covering monthly merchant account count and ratio thresholds, fine extensions and the three consecutive months below ECM thresholds required for exit
- [[source-braintree-articles-risk-and-security-card-brand-monitoring-programs-mastercard-programs-excessive-fraud-merchant-program]] - 2026-12-26 · Mastercard Excessive Fraud Merchant Program global and Australian flagging criteria, fine extensions and three consecutive months below thresholds for exit
- [[source-braintree-articles-risk-and-security-card-brand-monitoring-programs-visa-programs-visa-dispute-monitoring-program]] - 2026-12-26 · Visa Acquirer Monitoring Program guide covering portfolio fines, merchant enumeration and differing VAMP ratios of 1.50% in the main list and 2.20% in the FAQ for an unflagged acquirer BID
- [[source-braintree-articles-risk-and-security-card-brand-monitoring-programs-visa-programs-visa-fraud-monitoring-programs]] - 2026-12-26 · Visa Secure Excessive Fraud Program guide covering both monthly 3DS thresholds, loss of liability shift protection at Standard and three consecutive months below Standard to exit
- [[source-braintree-docs-guides-3d-secure-3ri-android-v5]] - 2026-12-26 · Android v5 initial 3DS setup and merchant-initiated authentication via Java SDK 3.35+, .NET SDK 5.26.0+ or GraphQL, with recurring 3RI limited to Mastercard
- [[source-braintree-docs-guides-3d-secure-3ri-javascript-v3]] - 2026-12-26 · JavaScript v3 customer authentication and subsequent 3RI via Java SDK 3.35+, .NET SDK 5.26.0+ or GraphQL only, with MasterCard-only recurring 3RI and CAVV reuse restrictions
- [[source-braintree-docs-guides-3d-secure-applying-3ds-to-transactions-and-verifications-node]] - 2026-12-26 · Node.js 3DS sales, verifications and recurring payments, including the authentication ID required with a CVV-only nonce and bypass and skip statuses that do not trigger rejection when 3DS is required
- [[source-braintree-docs-guides-3d-secure-authentication-insight-android-v5]] - 2026-12-26 · Android v5 Authentication Insight guide for card tokenization and vaulted payment methods, including when `psd2` requires 3D Secure for the supplied nonce and merchant account
- [[source-braintree-docs-guides-3d-secure-authentication-insight-javascript-v3]] - 2026-12-26 · JavaScript v3 Authentication Insight guide for requesting SCA scope during Hosted Fields tokenization or server-side nonce creation for vaulted methods and identifying when `psd2` requires 3D Secure for the nonce and merchant account
- [[source-braintree-docs-guides-3d-secure-onboarding]] - 2026-12-26 · 3D Secure onboarding guide covering automatic sandbox enablement for all merchants, nonautomatic production enablement without regional qualification, eligibility checks and setup confirmation
- [[source-braintree-docs-guides-3d-secure-step-by-step-integration-android-v5]] - 2026-12-26 · Android v5 3DS integration guide covering client challenge handling and server GraphQL lookup that requires device data and may consume the payment method
- [[source-braintree-docs-guides-3d-secure-step-by-step-integration-ios-v7]] - 2026-12-26 · iOS v7 3DS integration with required `onLookupComplete` and `next()` to continue, mandatory server lookup device data and CocoaPods migration for updates beyond 7.13.1
- [[source-braintree-docs-guides-3d-secure-testing-node]] - 2026-12-26 · Node.js 3DS sandbox guide covering test cards by brand, lookup and challenge outcomes, soft decline simulation and the required `dataOnlyRequested` flag for Mastercard data-only success
- [[source-braintree-docs-guides-apple-pay-decrypted-server-side-node]] - 2026-12-26 · Node.js guide to decrypted Apple Pay transactions requiring ECI when present, with vaulting without tokenization limited to Python SDK `Customer.create` and `Customer.update`
- [[source-braintree-docs-guides-apple-pay-server-side-node]] - 2026-12-26 · Braintree Apple Pay Node.js server guide covering nonce-based transaction creation after user authorization, client device data and vaulting limited to supported use cases
- [[source-braintree-docs-guides-drop-in-overview-android-v5]] - 2026-12-26 · Drop-in overview on the Android v5 documentation path. Android SDK v5 excludes Drop-in UI. See the Hello Client guide for the v4 setup route and the migration warning.
- [[source-braintree-docs-guides-drop-in-overview-ios-v7]] - 2026-12-26 · Drop-in overview for iOS v7 excludes v7 support, directs Drop-in users to the v5 guide and calls for migration to the Braintree iOS SDK before Drop-in support ends October 1, 2027
- [[source-braintree-docs-guides-drop-in-overview-javascript-v3]] - 2026-12-26 · JavaScript v3 Drop-in overview covering checkout setup, nonce handoff, Finnish payment method ordering and migration to the Braintree JavaScript SDK before support ends October 1, 2027
- [[source-braintree-docs-guides-hosted-fields-overview-android-v5]] - 2026-12-26 · Android v5 Hosted Fields overview limits Hosted Fields to JavaScript, directs Android developers to Card Fields and requires the PayPal privacy disclosure at or before collection
- [[source-braintree-docs-guides-hosted-fields-overview-ios-v7]] - 2026-12-26 · iOS v7 Hosted Fields overview limits Hosted Fields to JavaScript, directs iOS developers to Card Fields and requires merchants to present their privacy notice to buyers at or before collection
- [[source-braintree-docs-guides-hosted-fields-overview-javascript-v3]] - 2026-12-26 · JavaScript v3 Hosted Fields overview covering iframe hosting for SAQ A eligibility, Drop-in comparison and the required PayPal privacy notice to buyers at or before collection
- [[source-braintree-docs-guides-paypal-features-app-switch-android-v5]] - 2026-12-26 · Braintree Android v5 PayPal App Switch guide for US merchants using Pay Now, covering buyer eligibility, web fallback, App Link return requirements and production enablement through PayPal support
- [[source-braintree-docs-guides-paypal-features-app-switch-ios-v7]] - 2026-12-26 · Braintree iOS v7 PayPal App Switch guide for US merchants covering one-time Pay Now, saved payments, saving with purchase and web fallback, excluding one-time Continue
- [[source-braintree-docs-guides-paypal-features-app-switch-javascript-v3]] - 2026-12-26 · Braintree PayPal App Switch availability guide for JavaScript v3, excluding web integrations and limiting support to native iOS and Android apps integrated with Braintree mobile SDKs
- [[source-braintree-docs-guides-paypal-overview-android-v5]] - 2026-12-26 · Braintree Android v5 PayPal overview comparing one-time, vaulted and recurring payments, with guidance to migrate from Drop-in to the Braintree Android SDK before support ends October 1, 2027 and processing may be suspended
- [[source-braintree-docs-guides-paypal-overview-ios-v7]] - 2026-12-26 · Braintree PayPal iOS v7 guide to one-time, vaulted and recurring payments, with Drop-in migration guidance before support ends and processing may be suspended from October 1, 2027
- [[source-braintree-docs-guides-paypal-overview-javascript-v3]] - 2026-12-26 · Braintree PayPal JavaScript v3 overview comparing one-time checkout without storage, vaulted purchases, upfront recurring billing authorization and automatic vaulting when the first payment is complete
- [[source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-additional-options-node]] - 2026-12-26 · Braintree Node.js reference for server-side PayPal Order payment method options, including the fixed tokenization currency and capture invoice numbers that must be unique within the PayPal business account
- [[source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-client-side-android-v5]] - 2026-12-26 · Braintree PayPal Order client guide for Android v5 covering nonce handoff to the merchant server for payment method association, country support and currency presentment, with no Android code or nonce creation steps
- [[source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-client-side-ios-v7]] - 2026-12-26 · Braintree PayPal Order client guide for the iOS v7 route, covering Swift `.order` intent and server-side nonce association, with v6 setup linked and Swift sample compatibility with v7 unverified
- [[source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-client-side-javascript-v3]] - 2026-12-26 · Braintree JavaScript v3 PayPal Order guide for select merchants, with SDK 3.90.0+ examples showing how to match order intent and currency and pass the nonce to the server
- [[source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-overview-android-v5]] - 2026-12-26 · Braintree PayPal Order overview for Android v5 covering limited access for select merchants, validation without a funds hold, separate authorization and settlement, and forfeiture of uncaptured funds after 90 days
- [[source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-overview-ios-v7]] - 2026-12-26 · Braintree iOS v7 PayPal Order overview for select merchants, covering validation without a funds hold, separate authorization and settlement, and forfeiture of uncaptured funds after 90 days
- [[source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-overview-javascript-v3]] - 2026-12-26 · Braintree PayPal Order overview for JavaScript v3 covering limited-release Checkout access for select merchants, the client-side Vault flow exclusion and separate server-side customer association, separate authorization and settlement, capture limits and forfeiture after 90 days
- [[source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-testing-go-live-node]] - 2026-12-26 · Braintree PayPal Order Node.js guide to linked sandbox testing, avoiding declines from using the merchant’s own PayPal business account as the test customer, choosing a designated API user for production and testing with real payment methods that incur debits and fees upon settlement
- [[source-braintree-docs-reference-general-proxy-servers-node]] - 2026-12-26 · Unversioned Braintree Node.js server SDK guide stating that proxy configuration is unavailable in the Node SDK
- [[source-braintree-docs-reference-general-validation-errors-overview-node]] - 2026-12-26 · Unversioned Braintree Node.js server SDK guide to validation error hierarchy, attribute and base errors, and zero-based add-on and discount error lookup by request order, with a Ruby link for error result objects
- [[source-braintree-docs-start-go-live-node]] - 2026-12-26 · Braintree Node.js go-live guide covering production server setup, a gateway example described in the capture as using the latest Node SDK without a numeric version, unchanged client configuration for server-issued client tokens and real debits and fees on settled production tests
- [[source-braintree-docs-start-hello-client-android-v5]] - 2026-12-26 · Android v5 client setup guide excluding Drop-In UI, directing developers to v4 setup documentation and covering certificate upgrades and Drop-in migration deadlines
- [[source-braintree-docs-start-hello-client-ios-v7]] - 2026-12-26 · Braintree iOS v7 client setup guide excluding Drop-In UI, pointing to iOS v5 setup documentation and directing Drop-in SDK users to migrate to the Braintree iOS SDK
- [[source-braintree-docs-start-hello-server-node]] - 2026-12-26 · Unversioned Braintree Node.js server setup guide covering client token generation, nonce-based sales with client device data and sandbox testing before live processing
- [[source-braintree-in-person-post-launch-activities-reader-management-system-rms-available-in-beta-only]] - 2026-12-26 · Braintree In-Person limited-beta Reader Management System guide covering the required Control Panel role permission, location management, reader pairing and firmware update initiation

### Remaining SDK routes, availability and response references (C46)

- [[source-braintree-docs-guides-elo-overview]] - Braintree Elo Overview
- [[source-braintree-docs-guides-pinless-debit-optimized-debit-routing-transaction-workflow]] - Braintree PINless Debit Optimized Routing Transaction Workflow
- [[source-braintree-docs-guides-samsung-pay-overview]] - Braintree Samsung Pay Overview
- [[source-braintree-docs-guides-hosted-fields-upgrading-from-custom-ios-v7]] - Braintree Hosted Fields Upgrade Availability (iOS v7 route)
- [[source-braintree-docs-guides-hosted-fields-upgrading-from-custom-android-v5]] - Braintree Hosted Fields Upgrade Availability (Android v5 route)
- [[source-braintree-docs-guides-elo-configuration]] - Braintree Elo Configuration
- [[source-braintree-docs-reference-request-credit-card-verification-create-node]] - Braintree Standalone Credit Card Verification Create (Node.js Route)
- [[source-braintree-docs-guides-ach-configuration]] - Braintree ACH Direct Debit Configuration
- [[source-braintree-docs-guides-payment-request-setup-and-integration-ios-v7]] - Braintree Payment Request Setup and Integration — iOS v7 Route
- [[source-braintree-docs-guides-payment-request-setup-and-integration-android-v5]] - Braintree Payment Request Setup and Integration — Android v5 Availability Route
- [[source-braintree-docs-reference-response-us-bank-account-verification-node]] - Braintree US Bank Account Verification Response (Node.js Route)
- [[source-braintree-docs-guides-elo-client-side-android-v5]] - Braintree Elo Client-Side Availability (Android v5 Route)
- [[source-braintree-docs-reference-response-dispute-node]] - Braintree Dispute Response Reference (Node.js)
- [[source-braintree-docs-guides-elo-client-side-ios-v7]] - Braintree Elo Client-Side Availability Notice (iOS v7 Route)
- [[source-braintree-docs-reference-response-google-pay-card-node]] - Braintree Google Pay Card Response Availability (Node.js)
- [[source-braintree-docs-guides-shopper-insights-javascript-v3]] - Braintree Shopper Insights (Beta) — JavaScript v3 Availability Notice
- [[source-braintree-docs-reference-response-venmo-account-node]] - Braintree Venmo Account Response Reference (Node.js Route)
- [[source-braintree-docs-guides-unionpay-client-side-ios-v7]] - Braintree UnionPay Client-Side iOS v7 Deprecation Notice
- [[source-braintree-docs-guides-venmo-one-touch]] - Braintree One Touch for Venmo Lifecycle Notice
- [[source-braintree-docs-guides-unionpay-configuration]] - Braintree UnionPay Configuration
- [[source-braintree-docs-reference-request-apple-pay-register-domain-node]] - Braintree Apple Pay Register Domain — Node Route Availability Notice
- [[source-braintree-docs-reference-response-apple-pay-options-node]] - Braintree Apple Pay Options Response Availability (Node.js)
- [[source-braintree-docs-guides-samsung-pay-testing-go-live]] - Braintree Samsung Pay Testing and Go Live Deprecation Notice
- [[source-braintree-docs-reference-response-transaction-level-fee-report-row-node]] - Braintree Transaction Level Fee Report Row Response Reference (Node.js)
- [[source-braintree-docs-reference-request-apple-pay-registered-domains-node]] - Braintree Apple Pay Registered Domains (Node.js Route)
- [[source-braintree-docs-reference-request-apple-pay-unregister-domain-node]] - Braintree Apple Pay Unregister Domain — Node Route Availability Notice
- [[source-braintree-docs-guides-apple-pay-provision-for-decrypted-node]] - Braintree Apple Pay Decrypted-Processing Provisioning (Node Route)
- [[source-braintree-articles-guides-payment-methods-samsung-pay]] - Braintree Samsung Pay Article Deprecation Notice
- [[source-braintree-docs-guides-paypal-paypal-credit-ios-v7]] - Braintree PayPal Credit — iOS v7 Availability Notice
- [[source-braintree-docs-guides-samsung-pay-client-side-ios-v7]] - Braintree Samsung Pay Client-Side iOS v7 Deprecation Notice
- [[source-braintree-docs-guides-samsung-pay-client-side-javascript-v3]] - Braintree Samsung Pay Client-Side Implementation — JavaScript v3 (Deprecated)
- [[source-braintree-docs-guides-samsung-pay-configuration]] - Braintree Samsung Pay Configuration Deprecation Notice
- [[source-braintree-docs-reference-response-transaction-line-item-node]] - Braintree Transaction Line Item Response Reference (Node.js)
- [[source-braintree-docs-reference-response-customer-node]] - Braintree Customer Response Reference (Node.js Route)
- [[source-braintree-docs-guides-apple-pay-configuration-android-v5]] - Braintree Apple Pay Configuration Availability (Android v5 Route)
- [[source-braintree-docs-guides-hosted-fields-faq-android-v5]] - Braintree Hosted Fields Troubleshooting and FAQ Availability (Android v5 route)
- [[source-braintree-docs-guides-hosted-fields-setup-and-integration-android-v5]] - Braintree Hosted Fields Setup and Integration — Android v5 Availability Route
- [[source-braintree-docs-guides-hosted-fields-events-android-v5]] - Braintree Hosted Fields Events Availability (Android v5 route)
- [[source-braintree-docs-guides-hosted-fields-faq-ios-v7]] - Braintree Hosted Fields FAQ Availability (iOS v7 route)
- [[source-braintree-docs-guides-hosted-fields-setup-and-integration-ios-v7]] - Braintree Hosted Fields Setup Availability (iOS v7 route)
- [[source-braintree-docs-guides-hosted-fields-events-ios-v7]] - Braintree Hosted Fields Events Availability (iOS v7 route)
- [[source-braintree-docs-guides-hosted-fields-examples-ios-v7]] - Braintree Hosted Fields Examples Availability (iOS v7 route)
- [[source-braintree-docs-guides-hosted-fields-styling-ios-v7]] - Braintree Hosted Fields Styling — iOS v7 Availability Notice
- [[source-braintree-docs-guides-hosted-fields-examples-android-v5]] - Braintree Hosted Fields Examples Availability (Android v5 route)
- [[source-braintree-docs-guides-hosted-fields-styling-android-v5]] - Braintree Hosted Fields Styling Availability (Android v5 route)

### Client references, migration and historical integration guides (C45)

- [[source-braintree-docs-deprecated-client-side-encryption-android-library]] - Braintree Deprecated Client-Side Encryption Android Library
- [[source-braintree-docs-deprecated-client-side-encryption-windows-phone]] - Braintree Deprecated Client-Side Encryption for Windows Phone
- [[source-braintree-docs-guides-masterpass-overview]] - Braintree Masterpass Overview
- [[source-braintree-docs-reference-overview]] - Braintree Reference Overview
- [[source-braintree-docs-guides-paypal-paypal-sdk-migration-guide-android-v5]] - Braintree PayPal SDK Migration Route - Android v5 (JavaScript v3-only notice)
- [[source-braintree-docs-guides-paypal-paypal-sdk-migration-guide-ios-v7]] - Braintree iOS v7 PayPal Migration Route with JavaScript v3 Body
- [[source-braintree-docs-guides-apple-pay-overview]] - Braintree Apple Pay Overview
- [[source-braintree-docs-guides-pinless-debit-optimized-debit-routing-overview]] - Braintree PINless Debit Optimized Debit Routing Overview
- [[source-braintree-docs-guides-unionpay-overview]] - Braintree UnionPay Overview
- [[source-braintree-docs-guides-functions-publishing]] - Braintree Functions Packaging and Publishing
- [[source-braintree-docs-guides-paypal-commerce-ios-facebook-login]] - Braintree PayPal Commerce iOS Facebook Login Configuration
- [[source-braintree-docs-guides-paypal-commerce-ios-paypal-commerce-delegate]] - Braintree PayPal Commerce iOS PayPalCommerceDelegate
- [[source-braintree-docs-guides-paypal-commerce-channel-api-handling-error-responses]] - Braintree PayPal Commerce Channel API — Handling Error Responses
- [[source-braintree-docs-guides-elo-server-side-node]] - Braintree Elo Server-Side Implementation (Node.js Route)
- [[source-braintree-docs-guides-paypal-paypal-credit-android-v5]] - Braintree PayPal Credit — Android v5 Route
- [[source-braintree-docs-guides-paypal-commerce-ios-url-specs]] - Braintree PayPal Commerce iOS URL Specs
- [[source-braintree-docs-guides-reports-settlement-batch-summaries-node]] - Braintree Settlement Batch Summaries Guide (Node.js)
- [[source-braintree-docs-reference-client-api-authorization]] - Braintree Client API Authorization Reference
- [[source-braintree-docs-guides-paypal-mobile-checkout-javascript-v3]] - Braintree PayPal Mobile Checkout - JavaScript v3 route
- [[source-braintree-docs-guides-paypal-commerce-channel-api-receiving-order-updates]] - Braintree PayPal Commerce Channel API — Receiving Order Updates
- [[source-braintree-docs-guides-sepa-direct-debit-configuration-ios-v7]] - Braintree SEPA Direct Debit Configuration (iOS v7 Route)
- [[source-braintree-docs-guides-sepa-direct-debit-configuration-javascript-v3]] - Braintree SEPA Direct Debit Configuration — JavaScript v3
- [[source-braintree-docs-guides-google-pay-testing-go-live-ios-v7]] - Braintree Google Pay Testing and Go Live — iOS v7 Availability Notice
- [[source-braintree-docs-guides-venmo-configuration]] - Braintree Venmo Configuration
- [[source-braintree-docs-guides-google-pay-configuration-ios-v7]] - Braintree Google Pay Configuration — iOS v7 Availability Notice
- [[source-braintree-in-person-get-started-1-integration-checklist]] - Braintree In-Person Integration Checklist
- [[source-braintree-docs-guides-ach-client-side-android-v5]] - Braintree ACH Direct Debit Client-Side Availability (Android v5 Route)
- [[source-braintree-docs-guides-ach-client-side-ios-v7]] - Braintree ACH Client-Side Implementation (iOS v7 Route)
- [[source-braintree-docs-guides-paypal-mobile-checkout-android-v5]] - Braintree PayPal Mobile Checkout — Android v5 Route
- [[source-braintree-docs-guides-functions-download-cli-tool]] - Braintree Functions CLI Tool Download
- [[source-braintree-docs-guides-paypal-commerce-ios-installation-without-cocoapods]] - Braintree PayPal Commerce iOS Installation without CocoaPods
- [[source-braintree-in-person-reference-emv-receipt-reference]] - Braintree In-Person EMV Receipt Reference
- [[source-braintree-docs-guides-google-pay-client-side-ios-v7]] - Braintree Google Pay Client-Side iOS v7 Availability Notice
- [[source-braintree-docs-guides-apple-pay-client-side-android-v5]] - Braintree Apple Pay Client-Side Availability (Android v5 Route)
- [[source-braintree-docs-guides-local-payment-methods-wechat-pay]] - Braintree WeChat Pay Local Payment Method
- [[source-braintree-docs-guides-masterpass-configuration]] - Braintree Masterpass Configuration
- [[source-braintree-docs-guides-pinless-debit-optimized-debit-routing-eligibility]] - Braintree PINless Debit Optimized Debit Routing Eligibility
- [[source-braintree-docs-guides-paypal-mobile-checkout-ios-v7]] - 2026-12-26 · PayPal Mobile Checkout eligibility for custom client integrations on Android v4.13+ and iOS v5.11+, regional web fallback and Drop-in UI and JavaScript exclusions
- [[source-braintree-docs-guides-pinless-debit-optimized-debit-routing-code-samples-sdk-node]] - Braintree PINless Debit Optimized Routing Node SDK Code Sample
- [[source-braintree-docs-guides-paypal-commerce-ios-barcode-scanning]] - Braintree PayPal Commerce iOS Barcode Scanning
- [[source-braintree-docs-reference-response-settlement-batch-summary-node]] - Braintree Settlement Batch Summary Response (Node.js)
- [[source-braintree-docs-guides-pinless-debit-optimized-debit-routing-code-samples-sdk-ruby]] - Braintree PINless Debit Optimized Routing Ruby SDK Code Samples
- [[source-braintree-docs-reference-client-api-jsonp]] - Braintree Client API JSONP Reference
- [[source-braintree-docs-guides-hipercard-and-hiper-testing]] - Braintree Hipercard and Hiper Testing
- [[source-braintree-docs-guides-paypal-commerce-ios-examples]] - Braintree PayPal Commerce iOS Examples
- [[source-braintree-docs-guides-masterpass-client-side-android-v5]] - Braintree Masterpass Client-Side Implementation (Android v5)
- [[source-braintree-docs-guides-masterpass-client-side-ios-v7]] - Braintree Masterpass Client-Side Availability Notice (iOS v7 Route)
- [[source-braintree-docs-guides-samsung-pay-server-side-node]] - Braintree Samsung Pay Server-Side Implementation (Node.js)
- [[source-braintree-in-person-reference-graphql-docs]] - Braintree In-Person GraphQL Docs
- [[source-braintree-in-person-reference-paypal-braintree-sub-processors]] - PayPal Braintree In-Person Custom Prompts Sub-processors

### Product orientation, configuration and response references (C44)

- [[source-braintree-docs-guides-network-tokens-overview]] - Braintree Network Tokens Overview
- [[source-braintree-docs-guides-sepa-direct-debit-vaulting-node]] - Braintree SEPA Direct Debit Vaulting (Node.js Route)
- [[source-braintree-docs-guides-fastlane-appendix]] - Braintree Fastlane Appendix
- [[source-braintree-docs-guides-reports-webhooks-node]] - Braintree Webhook Reports (Node.js)
- [[source-braintree-in-person-about-solution]] - Braintree In-Person Solution Architecture
- [[source-braintree-docs-guides-paypal-commerce-channel-api-keeping-track-of-retailers]] - Braintree PayPal Commerce Channel API — Keeping Track of Retailers
- [[source-braintree-docs-guides-paypal-commerce-channel-api-overview]] - Braintree PayPal Commerce Channel API Overview
- [[source-braintree-docs-reference-response-merchant-account-node]] - Braintree Merchant Account Result Response Reference (Node.js)
- [[source-braintree-docs-guides-paypal-commerce-ios-product-cards]] - Braintree PayPal Commerce iOS Product Cards
- [[source-braintree-docs-guides-pinless-debit-optimized-debit-routing-code-samples-graphql]] - Braintree PINless Debit Optimized Routing GraphQL Code Sample
- [[source-braintree-docs-guides-unionpay-testing]] - Braintree UnionPay Testing
- [[source-braintree-docs-guides-sepa-direct-debit-client-side-ios-v7]] - 2026-12-26 · Braintree SEPA Direct Debit iOS v7 client guide for eligible merchants using custom integrations (iOS v5.11+), mandate display, tokenization and CocoaPods migration
- [[source-braintree-in-person-about-solution-coverage]] - Braintree In-Person Solution Coverage
- [[source-braintree-docs-reference-general-association-filtering-node]] - Braintree Association Filtering (Node.js)
- [[source-braintree-docs-guides-network-tokens-getting-started]] - Braintree Getting Started with Network Tokens
- [[source-braintree-docs-guides-sepa-direct-debit-server-side-node]] - Braintree SEPA Direct Debit Server-Side Implementation (Node.js)
- [[source-braintree-docs-reference-client-api-overview]] - Braintree Client API Overview
- [[source-braintree-docs-guides-disputes-automating-node]] - Braintree Automating Dispute Management (Node.js)
- [[source-braintree-in-person-guides-api-authentication]] - Braintree In-Person API Authentication Options
- [[source-braintree-docs-guides-payment-request-overview]] - Braintree Payment Request Overview
- [[source-braintree-docs-guides-network-tokens-value-to-merchants]] - Braintree Network Tokens — Value to Merchants
- [[source-braintree-docs-guides-functions-advanced]] - Braintree Functions Advanced Topics
- [[source-braintree-docs-guides-paypal-commerce-channel-api-obtaining-an-access-token]] - Braintree PayPal Commerce Channel API — Obtaining an Access Token
- [[source-braintree-docs-reference-response-payment-method-node]] - Braintree Payment Method Response Reference (Node.js)
- [[source-braintree-docs-guides-google-pay-server-side-node]] - Braintree Google Pay Server-Side Implementation (Node.js)
- [[source-braintree-docs-reference-general-level-2-and-3-processing-overview]] - Braintree Level 2 and 3 Processing Overview
- [[source-braintree-docs-guides-amex-express-checkout-overview]] - Braintree Amex Express Checkout Overview
- [[source-braintree-docs-guides-functions-overview]] - Braintree Functions Overview
- [[source-braintree-docs-guides-google-pay-configuration-android-v5]] - Braintree Google Pay Configuration for Android v5
- [[source-braintree-docs-guides-package-tracking-client-side]] - Braintree Package Tracking Client-Side Configuration
- [[source-braintree-docs-guides-amex-express-checkout-server-side-node]] - Braintree Amex Express Checkout Server-Side Implementation (Node Route)
- [[source-braintree-docs-guides-apple-pay-testing-go-live]] - Braintree Apple Pay Testing and Go Live
- [[source-braintree-in-person-get-started-1-get-started]] - Braintree In-Person Request Dev Kit
- [[source-braintree-docs-reference-general-braintree-ip-addresses]] - Braintree IP Addresses and Firewall Allowlisting
- [[source-braintree-docs-reference-general-countries-node]] - Braintree Countries Reference (Node.js)
- [[source-braintree-docs-guides-google-pay-decrypted-server-side-node]] - Braintree Google Pay Decrypted Server-Side Implementation (Node.js)
- [[source-braintree-docs-guides-amex-express-checkout-testing-go-live]] - Braintree Amex Express Checkout Testing and Go Live
- [[source-braintree-docs-guides-venmo-testing-go-live]] - Braintree Venmo Testing and Go Live
- [[source-braintree-docs-guides-unionpay-server-side-node]] - Braintree UnionPay Server-Side Implementation (Node.js)
- [[source-braintree-docs-reference-general-network-tokenization-node]] - Braintree Network Tokenization Fields (Node.js)
- [[source-braintree-docs-guides-amex-express-checkout-configuration]] - Braintree Amex Express Checkout Configuration
- [[source-braintree-docs-reference-response-credit-card-verification-node]] - Braintree Credit Card Verification Response Reference (Node.js)
- [[source-braintree-docs-guides-masterpass-testing-go-live]] - Braintree Masterpass Testing and Go Live
- [[source-braintree-docs-guides-elo-client-side-javascript-v3]] - Braintree Elo Client-Side Implementation (JavaScript v3)
- [[source-braintree-docs-guides-fastlane-setup-integration]] - Braintree Fastlane Setup and Integration
- [[source-braintree-docs-guides-overview]] - Braintree Guides Overview
- [[source-braintree-docs-guides-reports-overview]] - Braintree Reports Overview
- [[source-braintree-docs-reference-general-webhooks-overview]] - Braintree Generic Webhook Reference Overview
- [[source-braintree-docs-guides-google-pay-configuration-javascript-v3]] - Braintree Google Pay Configuration for JavaScript v3
- [[source-braintree-docs-guides-elo-testing]] - Braintree Elo Testing

### SDK, payment-method and In-Person integration guides (C43)

- [[source-braintree-docs-guides-ach-overview]] - Braintree ACH Direct Debit Overview
- [[source-braintree-docs-guides-paypal-client-side-ios-v7]] - 2026-12-26 · Braintree iOS v7 PayPal client setup, SDK button authentication and nonce handling, CocoaPods migration and certificate warning
- [[source-braintree-docs-deprecated-client-side-encryption-javascript-library]] - Braintree Deprecated Client-Side Encryption JavaScript Library
- [[source-braintree-docs-guides-disputes-testing-go-live-node]] - Braintree Dispute Testing and Go Live (Node.js webpage)
- [[source-braintree-in-person-post-launch-activities-contact-us]] - Braintree In-Person Support and Contact Routes
- [[source-braintree-in-person-guides-testing-your-integration]] - Braintree In-Person Testing Your Integration
- [[source-braintree-in-person-hardware-verifone-e285]] - Braintree In-Person Verifone E285 Hardware
- [[source-braintree-docs-guides-paypal-commerce-channel-api-getting-product-information]] - Braintree PayPal Commerce Channel API — Getting Product Information
- [[source-braintree-docs-guides-apple-pay-configuration-javascript-v3]] - Braintree Apple Pay Configuration for JavaScript v3
- [[source-braintree-docs-guides-reports-custom-node]] - Braintree Custom Reports (Node.js)
- [[source-braintree-docs-reference-general-class-level-vs-instance-methods-node]] - Braintree Class-Level vs Instance Methods (Node.js route)
- [[source-braintree-in-person-guides-making-a-transaction-passing-lodging-data]] - Braintree In-Person Passing Lodging Data
- [[source-braintree-docs-guides-shopper-insights-android-v5]] - Braintree Shopper Insights (Beta) — Android v5
- [[source-braintree-docs-guides-venmo-submit-for-partial-settlement-node]] - Braintree Venmo Submit for Partial Settlement (Node.js)
- [[source-braintree-docs-guides-unionpay-client-side-android-v5]] - Braintree UnionPay Client-Side Implementation for Android v5
- [[source-braintree-docs-guides-customers-node]] - Braintree Customers Guide (Node.js)
- [[source-braintree-docs-guides-fastlane-server-side-node]] - Braintree Fastlane Server-side Integration (Node.js)
- [[source-braintree-docs-guides-sepa-direct-debit-client-side-android-v5]] - Braintree SEPA Direct Debit Client-Side Implementation (Android v5)
- [[source-braintree-docs-guides-amex-express-checkout-client-side-android-v5]] - Braintree Amex Express Checkout Client-Side Implementation (Android v5)
- [[source-braintree-docs-guides-amex-express-checkout-client-side-ios-v7]] - Braintree Amex Express Checkout Profile Retrieval (iOS v7 Route)
- [[source-braintree-docs-guides-network-tokens-bring-your-own-token-node]] - Braintree Bring Your Own Token (Node.js)
- [[source-braintree-docs-guides-pinless-debit-optimized-debit-routing-managing-authorization]] - Braintree PINless Debit Optimized Routing: Managing Authorizations
- [[source-braintree-docs-reference-general-enterprise-third-party-plugins]] - Braintree Enterprise Third-Party Plugins Directory
- [[source-braintree-docs-reference-client-reference-javascript-v2-credit-cards]] - Braintree JavaScript v2 Credit Cards Client Reference
- [[source-braintree-docs-guides-functions-import-data]] - Braintree Functions: Import Data
- [[source-braintree-docs-guides-payment-methods-node]] - Braintree Payment Methods Guide (Node.js)
- [[source-braintree-docs-guides-paypal-checkout-with-vault-android-v5]] - Braintree PayPal Checkout with Vault (Android v5)
- [[source-braintree-docs-reference-client-reference-javascript-v2-browser-support]] - Braintree JavaScript v2 Browser Support
- [[source-braintree-docs-guides-masterpass-server-side-node]] - Braintree Masterpass Server-Side Implementation (Node.js)
- [[source-braintree-docs-guides-paypal-commerce-ios-overview]] - Braintree PayPal Commerce iOS SDK Overview
- [[source-braintree-docs-guides-disputes-overview]] - Braintree Disputes Overview
- [[source-braintree-docs-guides-pinless-debit-optimized-debit-routing-integration]] - Braintree PINless Debit Optimized Debit Routing Integration
- [[source-braintree-docs-guides-venmo-overview]] - Braintree Venmo Overview
- [[source-braintree-docs-guides-paypal-commerce-ios-launch-checklist]] - 2026-12-26 · Unversioned PayPal Commerce iOS SDK launch checklist covering setup priorities, credential obfuscation and OAuth clients for multiple apps sharing one store
- [[source-braintree-docs-guides-paypal-checkout-with-vault-ios-v7]] - Braintree PayPal Checkout with Vault - iOS v7
- [[source-braintree-in-person-post-launch-activities-troubleshooting]] - Braintree In-Person Troubleshooting
- [[source-braintree-docs-guides-pinless-debit-optimized-debit-routing-test-and-go-live]] - Braintree PINless Debit Optimized Routing: Test and Go Live
- [[source-braintree-graphql-integration-guides]] - Braintree GraphQL Integration Guides Overview
- [[source-braintree-docs-guides-google-pay-testing-go-live-javascript-v3]] - Braintree Google Pay Testing and Go Live (JavaScript v3)
- [[source-braintree-docs-guides-network-tokens-how-it-works]] - Braintree How Network Tokens Work
- [[source-braintree-docs-guides-amex-direct-industry-specific-node]] - Braintree Amex Direct Industry-Specific Fields (Node.js)
- [[source-braintree-docs-guides-paypal-commerce-ios-initial-theming-and-configuration]] - Braintree PayPal Commerce iOS Initial Theming and Configuration
- [[source-braintree-docs-guides-google-pay-testing-go-live-android-v5]] - Braintree Google Pay Testing and Go Live for Android v5
- [[source-braintree-in-person-post-launch-activities-managing-firmware-updates]] - Braintree In-Person Managing Firmware Updates
- [[source-braintree-docs-guides-package-tracking-server-side-node]] - Braintree Package Tracking Server-Side Configuration (Node.js)
- [[source-braintree-docs-start-drop-in]] - 2026-12-26 · Braintree Drop-in UI overview, client and server SDK roles, and lifecycle notice with Android, iOS and JavaScript migration guidance
- [[source-braintree-docs-start-example-integrations-drop-in-using-the-examples]] - Braintree Drop-in Example Integrations
- [[source-braintree-in-person-reference-verifone-p400-reference]] - Braintree In-Person Verifone P400 Device Reference
- [[source-braintree-docs-guides-amex-express-checkout-amex-brand-requirements]] - Braintree Amex Express Checkout Brand Requirements
- [[source-braintree-docs-guides-google-pay-overview]] - Braintree Google Pay Overview

### PayPal, wallets, client integration and Node references (C42)

- [[source-braintree-docs-guides-paypal-testing-go-live-javascript-v3]] - Braintree PayPal Testing and Go Live (JavaScript v3)
- [[source-braintree-docs-reference-general-airline-itinerary-data-node]] - Braintree Airline-Itinerary Data Reference (Node.js)
- [[source-braintree-docs-guides-paypal-checkout-with-paypal-javascript-v3]] - Braintree PayPal One-time Payments - JavaScript v3
- [[source-braintree-docs-guides-paypal-checkout-with-paypal-android-v5]] - Braintree PayPal One-time Payments (Android v5)
- [[source-braintree-docs-guides-venmo-client-side-android-v5]] - Braintree Venmo Client-Side Implementation (Android v5)
- [[source-braintree-docs-reference-response-android-pay-card-node]] - Braintree Android Pay Card Response (Node.js)
- [[source-braintree-docs-reference-response-credit-card-node]] - Braintree Credit Card Response Reference (Node.js)
- [[source-braintree-docs-reference-response-apple-pay-card-node]] - Braintree Apple Pay Card Response (Node.js)
- [[source-braintree-docs-reference-response-samsung-pay-card-node]] - Braintree Node.js Samsung Pay Card Response Reference
- [[source-braintree-docs-reference-response-visa-checkout-card-node]] - Braintree Visa Checkout Card Response (Node.js)
- [[source-braintree-docs-reference-response-masterpass-card-node]] - Braintree Masterpass Card Response Reference (Node.js)
- [[source-braintree-docs-reference-response-payment-method-nonce-node]] - Braintree Payment Method Nonce Response Reference (Node.js)
- [[source-braintree-docs-guides-paypal-recurring-payments-javascript-v3]] - Braintree PayPal Recurring Payments - JavaScript v3
- [[source-braintree-docs-guides-paypal-testing-go-live-ios-v7]] - Braintree PayPal Testing and Go Live (iOS v7)
- [[source-braintree-docs-guides-paypal-recurring-payments-android-v5]] - Braintree PayPal Recurring Payments (Android v5)
- [[source-braintree-docs-guides-venmo-client-side-ios-v7]] - 2026-12-26 · Braintree iOS v7 Venmo client guide covering button eligibility, Sandbox setup, tokenization, vaulting and CocoaPods migration
- [[source-braintree-docs-guides-paypal-recurring-payments-ios-v7]] - Braintree PayPal Recurring Payments for iOS v7
- [[source-braintree-docs-guides-paypal-paypal-sdk-migration-guide-javascript-v3]] - Braintree PayPal checkout.js to PayPal JS SDK Migration - JavaScript v3
- [[source-braintree-docs-guides-paypal-checkout-with-paypal-ios-v7]] - Braintree PayPal One-Time Payments for iOS v7
- [[source-braintree-docs-guides-sepa-direct-debit-client-side-javascript-v3]] - Braintree SEPA Direct Debit Client-Side Implementation (JavaScript v3)
- [[source-braintree-docs-guides-paypal-testing-go-live-android-v5]] - Braintree PayPal Testing and Go Live for Android v5
- [[source-braintree-docs-guides-paypal-vault-android-v5]] - Braintree PayPal Vaulted Payments for Android v5
- [[source-braintree-docs-guides-apple-pay-client-side-ios-v7]] - 2026-12-26 · Braintree iOS v7 Apple Pay client guide covering PassKit tokenization, server-side nonce processing, recurring payment MPAN requirements and CocoaPods migration
- [[source-braintree-docs-reference-general-lodging-data-node]] - Braintree Lodging Industry Data (Node.js)
- [[source-braintree-docs-guides-fastlane-client-side-node]] - Braintree Fastlane Client-side Integration (Node route)
- [[source-braintree-docs-guides-ach-server-side-node]] - Braintree ACH Direct Debit Server-side Implementation (Node.js)
- [[source-braintree-docs-guides-paypal-app-switch-ios-v7]] - Braintree PayPal App Switch (Beta) for iOS v7
- [[source-braintree-docs-guides-paypal-server-side-node]] - Braintree PayPal Server-Side Implementation (Node.js)
- [[source-braintree-docs-reference-general-level-2-and-3-processing-required-fields-node]] - 2026-12-26 · Braintree Node.js Level 2 and 3 sale fields, Visa and Mastercard amount validation, and settlement overrides requiring internal approval
- [[source-braintree-docs-guides-sepa-direct-debit-testing-go-live-node]] - Braintree SEPA Direct Debit Testing and Go Live (Node.js)
- [[source-braintree-docs-guides-amex-express-checkout-client-side-javascript-v3]] - Braintree Amex Express Checkout Client-Side Implementation (JavaScript v3)
- [[source-braintree-docs-guides-paypal-client-side-android-v5]] - Braintree PayPal Client-Side Implementation for Android v5
- [[source-braintree-docs-guides-payment-request-setup-and-integration-javascript-v3]] - Braintree Payment Request Setup and Integration (JavaScript v3)
- [[source-braintree-docs-guides-apple-pay-configuration-ios-v7]] - Braintree Apple Pay Configuration for iOS v7
- [[source-braintree-docs-guides-disputes-paypal-disputes-node]] - Braintree Managing PayPal Disputes via the API (Node.js)
- [[source-braintree-docs-guides-paypal-pay-later-offers-ios-v7]] - 2026-12-26 · Braintree iOS v7 guide to eligibility-dependent PayPal Pay Later offers using PayPalPayLaterButton or a manual checkout request
- [[source-braintree-docs-guides-paypal-pay-later-offers-android-v5]] - 2026-12-26 · Android v5 guide to PayPal Pay Later eligibility, the XML and Compose checkout button from SDK 5.35.0, and the manual request flag
- [[source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-server-side-node]] - Braintree PayPal Order: Server-Side Implementation (Node.js)
- [[source-braintree-docs-guides-paypal-vault-ios-v7]] - Braintree PayPal Vaulted Payments for iOS v7
- [[source-braintree-docs-guides-paypal-messaging-ios-v7]] - 2026-12-26 · Braintree iOS v7 guide to PayPal Pay Later messaging for eligible native SDK merchants, Drop-in exclusion and CocoaPods migration
- [[source-braintree-docs-guides-paypal-messaging-android-v5]] - Braintree PayPal Pay Later Messaging — Android v5
- [[source-braintree-docs-guides-server-side-tokenization-node]] - Braintree Server-Side Tokenization (Node.js)
- [[source-braintree-docs-guides-masterpass-client-side-javascript-v3]] - Braintree Masterpass Client-Side Implementation (JavaScript v3)
- [[source-braintree-docs-guides-google-pay-client-side-android-v5]] - Braintree Google Pay Client-Side Implementation for Android v5
- [[source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-payee-email-node]] - Braintree PayPal Order Payee Email (Node.js)
- [[source-braintree-docs-reference-general-paypal-advanced-options-payee-node]] - Braintree Node PayPal Payee Advanced Options
- [[source-braintree-docs-guides-venmo-server-side-node]] - Braintree Venmo Server-Side Implementation (Node.js)
- [[source-braintree-in-person-get-started-1-configure-sandbox]] - Braintree In-Person Configure Sandbox
- [[source-braintree-docs-guides-functions-act-on-fraud]] - Braintree Functions: Act on a Fraud Score from a Vendor
- [[source-braintree-docs-guides-shopper-insights-ios-v7]] - Braintree Shopper Insights (Beta) for iOS v7

### In-Person, payment methods, legacy clients and GraphQL orientation (C41)

- [[source-braintree-in-person-guides-making-a-transaction]] - Braintree In-Person Sale and Refund Transactions
- [[source-braintree-docs-guides-pinless-debit-optimized-debit-routing-network-response-codes]] - Braintree PINless Debit Optimized Routing Network Response Codes
- [[source-braintree-in-person-guides-custom-prompts]] - Braintree In-Person Custom Prompts Guide
- [[source-braintree-in-person-guides-offline-transactions]] - Braintree In-Person Offline Transactions Guide
- [[source-braintree-in-person-guides-setup-reader]] - Braintree In-Person Setup Reader
- [[source-braintree-in-person-reference-app-version-release-notes]] - Braintree In-Person Payment Application Version Release Notes
- [[source-braintree-in-person-guides-making-a-transaction-level-2-and-level-3-data-processing]] - Braintree In-Person Level 2 and Level 3 Data Processing
- [[source-braintree-in-person-guides-paypal-and-venmo-qrc]] - Braintree In-Person PayPal and Venmo QR Code Guide
- [[source-braintree-docs-start-tutorial-drop-in-node]] - Braintree Drop-in Tutorial (Node.js)
- [[source-braintree-in-person-guides-making-a-transaction-initiate-a-card-present-authorization]] - Braintree In-Person Card-Present Authorization
- [[source-braintree-docs-guides-fastlane-flexible-payment]] - Braintree Fastlane Flexible Payment Integration
- [[source-braintree-docs-guides-fastlane-reference]] - Braintree Fastlane Reference Types
- [[source-braintree-in-person-guides-vaulting-and-customers]] - Braintree In-Person Vaulting and Customers
- [[source-braintree-docs-deprecated-client-side-encryption-ios-library]] - Braintree Deprecated Client-Side Encryption iOS Library
- [[source-braintree-docs-guides-paypal-commerce-ios-setup]] - Braintree PayPal Commerce iOS SDK Setup
- [[source-braintree-in-person-reference-faq]] - Braintree In-Person FAQ
- [[source-braintree-in-person-guides-additional-api-calls]] - Braintree In-Person Additional API Calls
- [[source-braintree-docs-guides-fastlane-advanced-option]] - Braintree Fastlane Advanced Options
- [[source-braintree-in-person-guides-graphql-error-handling]] - Braintree In-Person GraphQL Error Handling
- [[source-braintree-docs-guides-fastlane-testing-go-live]] - Braintree Fastlane Testing Guide
- [[source-braintree-docs-reference-client-reference-javascript-v2-paypal]] - Braintree JavaScript v2 PayPal Client Reference
- [[source-braintree-docs-guides-paypal-commerce-channel-api-ordering-a-product]] - Braintree PayPal Commerce Channel API — Ordering a Product
- [[source-braintree-in-person-reference-general-payments-terminology]] - Braintree In-Person General Payments Terminology
- [[source-braintree-docs-guides-package-tracking-overview]] - Braintree Package Tracking Overview
- [[source-braintree-docs-reference-client-reference-javascript-v2-best-practices]] - Braintree JavaScript v2 Best Practices and Troubleshooting
- [[source-braintree-in-person-guides-ready-for-launch]] - Braintree In-Person Ready for Launch
- [[source-braintree-in-person-guides-receipt-printing-api]] - Braintree In-Person Receipt Printing API
- [[source-braintree-docs-guides-sepa-direct-debit-overview]] - Braintree SEPA Direct Debit Overview
- [[source-braintree-docs-guides-fastlane-best-practices]] - Braintree Fastlane Best Practice Guide
- [[source-braintree-in-person-get-started-1-account-structure]] - Braintree In-Person Account Structure
- [[source-braintree-docs-reference-client-reference-javascript-v2-hosted-fields]] - Braintree JavaScript v2 Hosted Fields Client Reference
- [[source-braintree-docs-reference-general-currencies]] - Braintree Currencies Reference
- [[source-braintree-docs-reference-client-reference-javascript-v2-configuration]] - Braintree JavaScript v2 braintree.setup Configuration
- [[source-braintree-in-person-guides-card-data-collection]] - Braintree In-Person Card Data Collection
- [[source-braintree-docs-guides-fastlane-faq]] - Braintree Fastlane Troubleshooting and FAQs
- [[source-braintree-docs-guides-functions-cli-reference]] - Braintree Functions CLI Reference
- [[source-braintree-in-person-hardware-verifone-v400m]] - Braintree In-Person Verifone V400m Hardware
- [[source-braintree-docs-guides-ach-testing-go-live]] - Braintree ACH Testing and Go Live
- [[source-braintree-in-person-about-technical-overview]] - Braintree In-Person Technical Overview
- [[source-braintree-docs-guides-payment-method-types-overview]] - Braintree Payment Method Types Overview
- [[source-braintree-docs-guides-disputes-managing]] - Braintree Managing Disputes via the API
- [[source-braintree-in-person-guides-reporting-and-reconciliation]] - Braintree In-Person Reporting and Reconciliation
- [[source-braintree-in-person-guides-display-information]] - Braintree In-Person Display Information
- [[source-braintree-in-person-partners-overview]] - Braintree In-Person Partners Overview
- [[source-braintree-in-person-hardware-verifone-m400]] - Braintree In-Person Verifone M400 Hardware
- [[source-braintree-in-person-hardware-verifone-p400]] - Braintree In-Person Verifone P400 Hardware
- [[source-braintree-docs-guides-fastlane-overview]] - Braintree Fastlane Overview
- [[source-braintree-in-person-post-launch-activities-network-connection-test]] - Braintree In-Person Network Connection Test
- [[source-braintree-docs-guides-functions-accept-new-payment-method]] - Braintree Functions: Accept a New Payment Method
- [[source-braintree-graphql-guides]] - Braintree GraphQL Get Started Guide


- [[braintree-at-most-once-processing]] - logical-intent request identity and action-specific retry-safety routes
- [[braintree-account-updater]] - issuer-dependent Vault update eligibility, request and reporting routes

### Processor-specific account articles

- [[source-braintree-articles-nab-chargebacks-retrievals-prearbs]] - Braintree NAB Chargebacks, Retrievals, and Pre-Arbs
- [[source-braintree-articles-nab-statements-reconciliation]] - Braintree NAB Statements and Reconciliation
- [[source-braintree-articles-nab-pricing-fees]] - Braintree NAB Pricing and Fees
- [[source-braintree-articles-nab-transactions-accepted-payment-methods]] - Braintree NAB Accepted Payment Methods
- [[source-braintree-articles-nab-transactions-descriptors]] - Braintree NAB Transaction Descriptors
- [[source-braintree-articles-nab-transactions-settlement-funding-timeline]] - Braintree NAB Settlement and Funding Timeline
- [[source-braintree-articles-nab-change-your-bank-account]] - Braintree NAB Change Your Bank Account
- [[source-braintree-articles-nab-overview]] - Braintree NAB-Funded Merchant Account Overview

- [[source-braintree-articles-br-chargebacks-retrievals-prearbs]] - Braintree BR Chargebacks, Retrievals, and Pre-Arbs
- [[source-braintree-articles-br-reporting-reconciliation-disbursement-report]] - Braintree Brazil Disbursement Report
- [[source-braintree-articles-br-reporting-reconciliation-activity-report]] - Braintree Brazil Activity Report
- [[source-braintree-articles-br-transactions-installments]] - Braintree Brazil Installment Transactions
- [[source-braintree-articles-br-reporting-reconciliation-statements]] - Braintree Brazil Statements
- [[source-braintree-articles-br-reporting-reconciliation-transaction-level-fee-report]] - Braintree Brazil Transaction-Level Fee Report
- [[source-braintree-articles-br-transactions-settlement-funding-timeline]] - Braintree Brazil Settlement and Funding Timeline
- [[source-braintree-articles-moneris-transactions-descriptors]] - Braintree Moneris Transaction Descriptors
- [[source-braintree-articles-br-reporting-reconciliation-reconciliation]] - Braintree Brazil Reconciliation
- [[source-braintree-articles-moneris-change-your-bank-account]] - Braintree Moneris Change Your Bank Account
- [[source-braintree-articles-moneris-pricing-fees]] - Braintree Moneris Pricing and Fees
- [[source-braintree-articles-moneris-statements]] - Braintree Moneris Statements
- [[source-braintree-articles-moneris-transactions-accepted-payment-methods]] - Braintree Moneris Accepted Payment Methods
- [[source-braintree-articles-moneris-transactions-settlement-funding-timeline]] - Braintree Moneris Settlement and Funding Timeline
- [[source-braintree-articles-br-payment-capabilities]] - Braintree Brazil Payment Capabilities
- [[source-braintree-articles-moneris-reconciliation]] - Braintree Moneris Reconciliation
- [[source-braintree-articles-br-transactions-accepted-payment-methods]] - Braintree BR Accepted Payment Methods
- [[source-braintree-articles-br-transactions-descriptors]] - Braintree Brazil Transaction Descriptors
- [[source-braintree-articles-moneris-overview]] - Braintree Moneris-Provisioned and -Funded Merchant Account Overview
- [[source-braintree-articles-br-transactions-three-d-secure-processing-requirements]] - Braintree Brazil 3D Secure Processing Requirements

- [[source-braintree-articles-apac-chargebacks-retrievals-prearbs]] - Braintree APAC Chargebacks, Retrievals, and Pre-Arbs
- [[source-braintree-articles-au-chargebacks-retrievals-prearbs]] - Braintree AU Chargebacks, Retrievals, and Pre-Arbs
- [[source-braintree-articles-au-reconciliation]] - Braintree Australia Reconciliation
- [[source-braintree-articles-au-statements]] - Braintree Australia Statements
- [[source-braintree-articles-apac-statements-reconciliation]] - Braintree APAC Statements and Reconciliation
- [[source-braintree-articles-au-pricing-fees]] - Braintree AU Pricing and Fees
- [[source-braintree-articles-apac-pricing-fees]] - Braintree APAC Pricing and Fees
- [[source-braintree-articles-apac-transactions-descriptors]] - Braintree APAC Transaction Descriptors
- [[source-braintree-articles-apac-transactions-accepted-payment-methods]] - Braintree APAC Accepted Payment Methods
- [[source-braintree-articles-au-transactions-descriptors]] - Braintree AU Transaction Descriptors
- [[source-braintree-articles-aib-af-transactions-authorizations]] - Braintree AIB AF Authorizations
- [[source-braintree-articles-aib-bf-transactions-authorizations]] - Braintree AIB BF Authorizations
- [[source-braintree-articles-au-change-your-bank-account]] - Braintree AU Change Your Bank Account
- [[source-braintree-articles-au-transactions-settlement-funding-timeline]] - Braintree AU Settlement and Funding Timeline
- [[source-braintree-articles-apac-transactions-settlement-funding-timeline]] - Braintree APAC Settlement and Funding Timeline
- [[source-braintree-articles-au-transactions-accepted-payment-methods]] - Braintree AU Accepted Payment Methods
- [[source-braintree-articles-apac-change-your-bank-account]] - Braintree APAC Change Your Bank Account
- [[source-braintree-articles-apac-overview]] - Braintree APAC Overview
- [[source-braintree-articles-au-overview]] - Braintree Australia Overview
- [[source-braintree-articles-br-overview]] - Braintree Brazil Overview

- [[source-braintree-articles-aib-af-reconciliation-lr]] - Braintree AIB AF Reconciliation (LR)
- [[source-braintree-articles-aib-af-idempotency-lr]] - Braintree AIB AF At-Most-Once Processing (LR)
- [[source-braintree-articles-aib-bf-chargebacks-retrievals-prearbs]] - Braintree AIB BF Chargebacks, Retrievals, and Pre-Arbs
- [[source-braintree-articles-aib-af-chargebacks-retrievals-prearbs]] - Braintree AIB AF Chargebacks, Retrievals, and Pre-Arbs
- [[source-braintree-articles-aib-bf-pricing-fees]] - Braintree AIB BF Pricing and Fees
- [[source-braintree-articles-aib-af-pricing-fees]] - Braintree AIB AF Pricing and Fees
- [[source-braintree-articles-aib-bf-statements-reporting]] - Braintree AIB BF Statements and Reporting
- [[source-braintree-articles-aib-bf-transactions-descriptors]] - Braintree AIB BF Transaction Descriptors
- [[source-braintree-articles-aib-af-transactions-descriptors]] - Braintree AIB AF Transaction Descriptors
- [[source-braintree-articles-aib-af-transactions-accepted-payment-methods]] - Braintree AIB AF Accepted Payment Methods
- [[source-braintree-articles-aib-af-reconciliation]] - Braintree AIB AF Reconciliation
- [[source-braintree-articles-aib-af-statements]] - Braintree AIB AF Statements
- [[source-braintree-articles-aib-bf-reconciliation]] - Braintree AIB BF Reconciliation
- [[source-braintree-articles-aib-bf-transactions-accepted-payment-methods]] - Braintree AIB BF Accepted Payment Methods
- [[source-braintree-articles-aib-bf-change-your-bank-account]] - Braintree AIB BF Change Your Bank Account
- [[source-braintree-articles-aib-bf-transactions-settlement-funding-timeline]] - Braintree AIB BF Settlement and Funding Timeline
- [[source-braintree-articles-aib-af-change-your-bank-account]] - Braintree AIB AF Change Your Bank Account
- [[source-braintree-articles-aib-af-transactions-settlement-funding-timeline]] - Braintree AIB AF Settlement and Funding Timeline
- [[source-braintree-articles-aib-af-overview]] - Braintree AIB AF Overview
- [[source-braintree-articles-aib-bf-overview]] - Braintree AIB BF Overview


- [[source-braintree-articles-wells-flat-chargebacks-retrievals-prearbs]] - Braintree Wells Flat Chargebacks, Retrievals, and Pre-Arbs (Wells Flat)
- [[source-braintree-articles-wells-ic-chargebacks-retrievals-prearbs]] - Braintree Wells IC Chargebacks, Retrievals, and Pre-Arbs (Wells IC)
- [[source-braintree-articles-wells-ic-statements-reconciliation]] - Braintree Wells IC+ Statements and Reconciliation (Wells IC)
- [[source-braintree-articles-wells-flat-statements-reconciliation]] - Braintree Wells Flat Statements and Reconciliation (Wells Flat)
- [[source-braintree-articles-wells-flat-braintree-marketplace-statements-reconciliation]] - Braintree Marketplace Statements and Reconciliation (Wells Flat)
- [[source-braintree-articles-wells-ic-braintree-marketplace-statements-reconciliation]] - IC+ Braintree Marketplace Statements and Reconciliation (Wells IC)
- [[source-braintree-articles-wells-ic-transactions-descriptors]] - Braintree Wells IC Transaction Descriptors (Wells IC)
- [[source-braintree-articles-wells-flat-transactions-descriptors]] - Braintree Wells Flat Transaction Descriptors (Wells Flat)
- [[source-braintree-articles-wells-flat-transactions-accepted-payment-methods]] - Braintree Wells Flat Accepted Payment Methods (Wells Flat)
- [[source-braintree-articles-wells-ic-transactions-accepted-payment-methods]] - Braintree Wells IC Accepted Payment Methods (Wells IC)
- [[source-braintree-articles-wells-ic-pricing-fees]] - Braintree Wells IC+ Pricing and Fees (Wells IC)
- [[source-braintree-articles-wells-flat-pricing-fees]] - Braintree Wells Flat Pricing and Fees (Wells Flat)
- [[source-braintree-articles-wells-flat-change-your-bank-account]] - Braintree Wells Flat Change Your Bank Account (Wells Flat)
- [[source-braintree-articles-wells-ic-change-your-bank-account]] - Braintree Wells IC Change Your Bank Account (Wells IC)
- [[source-braintree-articles-wells-flat-transactions-settlement-funding-timeline]] - Braintree Wells Flat Settlement and Funding Timeline (Wells Flat)
- [[source-braintree-articles-wells-ic-transactions-settlement-funding-timeline]] - Braintree Wells IC Settlement and Funding Timeline (Wells IC)
- [[source-braintree-articles-wells-ic-transactions-level-2-and-3-processing]] - Braintree Wells IC Level 2 and 3 Processing (Wells IC)
- [[source-braintree-articles-wells-flat-pre-dispute-programs]] - Braintree Wells Flat Pre-dispute Programs (Wells Flat)
- [[source-braintree-articles-wells-flat-overview]] - Braintree Wells Flat Overview (Wells Flat)
- [[source-braintree-articles-wells-ic-overview]] - Braintree Wells IC+ Overview (Wells IC)

- [[source-braintree-articles-adyen-reconciliation]] - Braintree Adyen Reconciliation
- [[source-braintree-articles-chase-transactions-descriptors]] - Braintree Chase Transaction Descriptors
- [[source-braintree-articles-adyen-transactions-descriptors]] - Braintree Adyen Transaction Descriptors
- [[source-braintree-articles-chase-transactions-accepted-payment-methods]] - Braintree Chase Accepted Payment Methods
- [[source-braintree-articles-adyen-pricing-fees]] - Braintree Adyen Pricing and Fees
- [[source-braintree-articles-adyen-change-your-bank-account]] - Braintree Adyen Change Your Bank Account
- [[source-braintree-articles-chase-pricing-fees]] - Braintree Chase Pricing and Fees
- [[source-braintree-articles-chase-change-your-bank-account]] - Braintree Chase Change Your Bank Account
- [[source-braintree-articles-chase-transactions-settlement-funding-timeline]] - Braintree Chase Settlement and Funding Timeline
- [[source-braintree-articles-adyen-transactions-accepted-payment-methods]] - Braintree Adyen Accepted Payment Methods
- [[source-braintree-articles-adyen-overview]] - Braintree Adyen-Provisioned Merchant Account Overview
- [[source-braintree-articles-chase-overview]] - Braintree Chase Overview
- [[source-braintree-articles-chase-reporting-reconciliation]] - Braintree Chase Reporting and Reconciliation
- [[source-braintree-articles-adyen-transactions-settlement-funding-timeline]] - Braintree Adyen Settlement and Funding Timeline

### Account, refund and security guides

- [[source-braintree-articles-guides-at-most-once]] - Braintree At-Most-Once Processing Guide
- [[source-braintree-articles-guides-refund-authorizations]] - Braintree Refund Authorizations
- [[source-braintree-articles-guides-account-updater]] - Braintree Account Updater Guide
- [[source-braintree-articles-guides-account-information]] - Braintree Updating Account Information
- [[source-braintree-articles-risk-and-security-allowlisting]] - Braintree Allowlisting
- [[source-braintree-articles-risk-and-security-overview]] - Braintree Risk and Security Overview

### Orchestration destination guides

- [[braintree-orchestration]] - Braintree processor-connection retrieval hub; destination-qualified operation rules remain in their sources and raw evidence

- [[source-braintree-orchestration-adyen]] - Braintree PayPal Orchestration Adyen Integration Guide
- [[source-braintree-orchestration-ebanx]] - Braintree EBANX Orchestration Integration Guide
- [[source-braintree-orchestration-fatzebra]] - 2026-12-26 · Braintree’s Fat Zebra integration guide for Australia and New Zealand covering PayPal Orchestration Platform setup, transaction reconciliation and retry codes
- [[source-braintree-orchestration-flutterwave]] - Braintree Orchestration Flutterwave Integration Guide
- [[source-braintree-orchestration-stripe]] - Braintree PayPal Orchestration Stripe Integration
- [[source-braintree-orchestration-dlocal]] - Braintree dLocal Payment Orchestration Integration Guide
- [[source-braintree-orchestration-flexfactor]] - Braintree Orchestration: FlexFactor Integration Guide
- [[source-braintree-orchestration-overview]] - Braintree Payment Orchestration Overview

### Forward API references

- [[source-braintree-reference-forward-api-tokenization]] - Braintree Forward API Tokenization Reference
- [[source-braintree-reference-forward-api-overview]] - Braintree Forward API Overview
- [[source-braintree-reference-forward-api-direct-tokenization]] - Braintree Forward API Direct Tokenization Reference
- [[source-braintree-reference-forward-api-forward]] - 2026-12-26 · Forward API incoming request reference covering the sandbox POST endpoint, production eligibility, Trace-Id logging and missing parameter definitions
- [[source-braintree-reference-forward-api-tokenization-errors]] - 2026-12-26 · Forward API tokenization errors, HTTP status mappings, network PAN eligibility, risk disclosure warning and negative tests for an API subject to production eligibility
- [[source-braintree-reference-forward-api-validation-errors]] - 2026-12-26 · Braintree Forward API validation errors, production eligibility and restrictions, Discover cryptograms, device data and inline configuration URLs
- [[source-braintree-reference-forward-api-functions]] - Braintree Forward API Functions Reference
- [[source-braintree-reference-forward-api-variables]] - Braintree Forward API Variables Reference
- [[source-braintree-reference-forward-api-transformation-errors]] - 2026-12-26 · Braintree Forward API transformation errors, type checks, cryptographic failures, write-path restrictions and production eligibility
- [[source-braintree-reference-forward-api-config]] - Braintree Forward API Config
- [[source-braintree-reference-forward-api-vault-errors]] - Braintree Forward API Vault Errors
- [[source-braintree-reference-forward-api-server-errors]] - 2026-12-26 · Forward API server errors, production eligibility, direct tokenization access denial (403), timeout and TLS failures, and destination 5xx errors carried in HTTP 200 responses

### Extend OAuth and Forward API website guides

- [[braintree-extend-oauth]] - Extend connected-merchant OAuth retrieval hub, separate from Braintree Auth
- [[source-braintree-extend-oauth-client-side-ios-v7]] - Braintree Extend OAuth Client-side Connect Flow for iOS v7
- [[source-braintree-extend-oauth-access-tokens-node]] - Braintree Extend OAuth Access Tokens (Node.js)
- [[source-braintree-extend-oauth-client-side-android-v5]] - Braintree Extend OAuth Client-side Connect Flow for Android v5
- [[source-braintree-extend-oauth-reference]] - 2026-12-26 · Braintree Extend OAuth scope catalog with facilitator restrictions, a Shared Vault settlement link and a separate Shared Vault scope, closed beta in production and open beta in sandbox
- [[source-braintree-extend-oauth-connect-urls-node]] - Braintree Extend OAuth Connect URLs (Node.js)
- [[source-braintree-extend-oauth-client-side-javascript-v3]] - Braintree Extend OAuth Client-side Connect Flow for JavaScript v3
- [[source-braintree-extend-oauth-configuration]] - Braintree Extend OAuth Configuration
- [[source-braintree-extend-oauth-overview]] - Braintree Extend OAuth Overview
- [[source-braintree-extend-oauth-shared-vault-node]] - 2026-12-26 · Braintree Extend OAuth Shared Vault (Node.js) guide to platform Vault tokens, connected-merchant transactions and required settlement scopes

- [[braintree-forward-api]] - Forward API request-construction and security retrieval hub
- [[source-braintree-extend-forward-api-examples]] - 2026-12-26 · Forward API sandbox calls for transformations, overrides, multiple payment methods and CVV handling for vaulted cards, plus field-level and message-level JWE configurations. Production use requires eligibility
- [[source-braintree-extend-forward-api-cryptography]] - 2026-12-26 · Forward API cryptography guide covering AES-GCM key requirements, RSA encryption, mutual TLS by environment and production eligibility
- [[source-braintree-extend-forward-api-hyperwallet]] - 2026-12-26 · Braintree Forward API guide to Hyperwallet Bank Card Create and Update, production eligibility and sandbox and UAT testing
- [[source-braintree-extend-forward-api-configuration]] - 2026-12-26 · Braintree Extend Forward API configuration guide covering production eligibility and config review, first-match URL selection and sandbox debug responses
- [[source-braintree-extend-forward-api-tokenization-support]] - 2026-12-26 · Braintree Forward API TPAN forwarding guide for Visa, Mastercard, American Express and Discover, production eligibility and network-specific authorization controls
- [[source-braintree-extend-forward-api-transformations]] - 2026-12-26 · Braintree Forward API ordered transformations, conditional fields and response filtering under production eligibility requirements
- [[source-braintree-extend-forward-api-pgp-key]] - Braintree Forward API PGP Public Key
- [[source-braintree-extend-forward-api-adyen]] - Braintree Forward API Adyen Destination Example
- [[source-braintree-extend-forward-api-braintree-api-forwarding]] - Braintree Extend Forwarding Braintree API Payment Tokens
- [[source-braintree-extend-forward-api-stripe]] - 2026-12-26 · Braintree Forward API shared Stripe configurations, sandbox Payment Methods, Tokens and Charges requests, production eligibility and override logging
- [[source-braintree-extend-forward-api-worldpay]] - 2026-12-26 · Braintree Forward API Worldpay Payment Service XML guide covering `worldpay_shared`, sandbox token creation, production eligibility and override logging risks

### Braintree Auth documentation

- [[braintree-auth]] - provider-specific connection and authorization retrieval hub
- [[source-braintree-auth-overview]] - closed-beta product purpose, connected-merchant roles and service/payment use-case routes
- [[source-braintree-auth-connect]] - 2026-12-26 · Closed-beta Braintree Auth Connect flow for existing merchant accounts, OAuth consent and allowlisted return redirect
- [[source-braintree-auth-configuration]] - platform OAuth application, merchant-facing metadata, redirects and environment-specific credentials
- [[source-braintree-auth-oauth-flow-node]] - Node authorization-code exchange, granted permissions, token lifetimes, refresh and revocation
- [[source-braintree-auth-server-side-node]] - 2026-12-26 · Closed-beta Braintree Auth Node.js guide to merchant Connect URLs, OAuth scopes, redirect and state checks, and login-only controls
- [[source-braintree-auth-merchant-api-node]] - Node merchant-scoped gateway, transaction/customer examples and revoked-access errors
- [[source-braintree-auth-multi-currency-node]] - Auth-signup merchant currency creation/listing, payment-method and Amex qualifications
- [[source-braintree-auth-reference-node]] - 2026-12-26 · Closed-beta Braintree Auth Node.js reference for merchant signup and login, transaction and dispute scopes, merchant ID and downloadable software credential safety
- [[source-braintree-auth-webhooks-node]] - Node connected-merchant events, disputes, OAuth revocation and notification boundaries
- [[source-braintree-auth-testing-go-live-node]] - 2026-12-26 · Braintree Auth closed-beta Node.js guide to sandbox OAuth test scopes, production Connect underwriting and checkout device data
- [[source-braintree-auth-client-side-ios-v7]] - iOS v7 Connect client route, custom-scheme security conflict and historical certificate notice
- [[source-braintree-auth-client-side-android-v5]] - Android v5 Connect client route, server-owned OAuth and historical certificate conditions
- [[source-braintree-auth-client-side-javascript-v3]] - 2026-12-26 · Closed-beta Braintree Auth JavaScript v3 Connect button setup with a server-generated URL and required page container
- [[source-braintree-auth-branding-ios-v7]] - iOS-routed branding guidance and Connect button asset, not SDK or modal behavior
- [[source-braintree-auth-branding-android-v5]] - Android-routed branding guidance and Connect button asset, not SDK or modal behavior
- [[source-braintree-auth-branding-javascript-v3]] - JavaScript branding, copy variants, modal/redirect distinctions and post-authorization display

### Client SDK website policy and migration

- [[source-braintree-client-sdk-migration-javascript-v3]] - historical v2-to-v3 migration, modular components, explicit tokenization and Kount Custom condition
- [[source-braintree-client-sdk-deprecation-policy-javascript-v3]] - historical JavaScript browser and lifecycle policy; not current package support
- [[source-braintree-client-sdk-deprecation-policy-ios-v7]] - historical iOS platform/lifecycle policy and version-status lookup; not current v7 status
- [[source-braintree-client-sdk-deprecation-policy-android-v5]] - historical Android platform/version policy and missing captured category definitions

- [[source-braintree-client-sdk-migration-android-v5]] - historical Android v4-to-v5 migration guide and consequential upgrade warnings
- [[source-braintree-client-sdk-migration-ios-v7]] - 2026-12-26 · Braintree iOS SDK v6-to-v7 migration guide covering installation options, initializer changes, Venmo fallback and PayPal Native Checkout removal
- [[source-braintree-client-sdk-setup-android-v5]] - Android v5 setup guide, client authorization and dated certificate notice
- [[source-braintree-client-sdk-setup-ios-v7]] - iOS v7 setup guide, universal-link return and location-permission qualifications

### Client authorization website guides

- [[source-braintree-authorization-tokenization-key-android-v5]] - Android v5-routed tokenization-key guide; scope limits and historical certificate/version tension
- [[source-braintree-authorization-tokenization-key-ios-v7]] - iOS v7-routed tokenization-key guide; scope limits and historical certificate/version tension

### Credit-card integration website guides

- [[source-braintree-credit-cards-server-side-node]] - Node.js website guide for server-side card transactions and verification
- [[source-braintree-credit-cards-testing-go-live-node]] - Node.js-routed sandbox testing and production-transition guide
- [[source-braintree-credit-cards-submit-for-partial-settlement-node]] - limited-release Node.js credit-card partial-settlement guide with unresolved eligibility and refund-authority conflicts
- [[source-braintree-credit-cards-overview]] - unversioned card-integration overview with version-specific Card Fields/Hosted Fields qualification
- [[source-braintree-credit-cards-configuration]] - card configuration guide and qualified account/fraud-tool routes
- [[source-braintree-credit-cards-client-side-android-v5]] - 2026-12-26 · Android v5 Card Fields for XML views and Jetpack Compose, the guide’s `ui-components` 5.29.0+ requirement and nonce handoff
- [[source-braintree-credit-cards-client-side-ios-v7]] - iOS v7 client card-entry and tokenization guide

### Drop-in setup and customization website guides

- [[source-braintree-drop-in-customization-javascript-v3]] - JavaScript v3 customization guide with source-qualified lifecycle conflict
- [[source-braintree-drop-in-setup-and-integration-android-v5]] - Android v5-routed native Drop-in setup guide; not modular SDK compatibility proof
- [[source-braintree-drop-in-customization-android-v5]] - Android v5-routed native Drop-in customization guide and consequential configuration cautions
- [[source-braintree-drop-in-setup-and-integration-ios-v7]] - iOS v7-routed setup notice with unsupported Drop-in and v5 alternative-route qualification
- [[source-braintree-drop-in-customization-ios-v7]] - iOS v7-routed customization notice with unsupported Drop-in and v5 alternative-route qualification

### Hosted Fields FAQ and styling website guides

- [[source-braintree-hosted-fields-faq-javascript-v3]] - JavaScript v3 Hosted Fields FAQ and integration-boundary guide
- [[source-braintree-hosted-fields-styling-javascript-v3]] - JavaScript v3 Hosted Fields styling responsibilities and limitations

### 3D Secure advanced options and Rules Manager website guides

- [[source-braintree-3d-secure-overview]] - 2026-12-26 · Unversioned Braintree 3DS and SCA overview covering checkout options, authentication handoff and conditional liability shift
- [[source-braintree-3d-secure-advanced-options-javascript-v3]] - 2026-12-26 · JavaScript v3 guide to 3DS liability, vaulted cards, eligible Google Pay cards, SCA exemptions and data-only verification
- [[source-braintree-3d-secure-advanced-options-android-v5]] - 2026-12-26 · Android v5 advanced 3DS guide covering issuer challenge requests, client liability flags, eligible Google Pay cards, SCA exemptions and data-only verification
- [[source-braintree-3d-secure-advanced-options-ios-v7]] - 2026-12-26 · iOS v7 3D Secure advanced options for liability shifts, vaulted cards, challenge requests, Brazilian combo cards, SCA exemptions and data-only eligibility
- [[source-braintree-3d-secure-rules-manager-android-v5]] - Android v5-routed Control Panel rules policy and client verification boundary
- [[source-braintree-3d-secure-rules-manager-javascript-v3]] - JavaScript v3-routed Rules Manager policy, overrides and custom-field routes

### Checkout UI and Hosted Fields orientation website guides

- [[source-braintree-start-checkout-ui-comparison]] - UI-selection comparison with captured table-association limits
- [[source-braintree-start-hosted-fields]] - Hosted Fields start guide, merchant/Braintree responsibilities and integration routes
- [[source-braintree-hosted-fields-examples-javascript-v3]] - JavaScript v3 examples navigation, not verified example execution
- [[source-braintree-hosted-fields-upgrading-from-custom-javascript-v3]] - v3-routed legacy v2-only availability notice, not a captured migration procedure

### Premium Fraud Management Tools integration website guides

- [[source-braintree-premium-fraud-management-tools-client-side-javascript-v3]] - 2026-12-26 · JavaScript v3 Premium Fraud Management Tools device-data collection, merchant-server handoff and FraudNet initialization callback
- [[source-braintree-premium-fraud-management-tools-server-side-node]] - Node server submission, product-qualified risk responses and unresolved bypass conflict
- [[source-braintree-premium-fraud-management-tools-testing-go-live-node]] - Node sandbox scenarios and qualified production transition
- [[source-braintree-premium-fraud-management-tools-client-side-android-v5]] - Android v5 client collection, consent and historical lifecycle warning
- [[source-braintree-premium-fraud-management-tools-webhooks-node]] - Advanced-only Node reviewed-transaction notification and lookup boundary
- [[source-braintree-premium-fraud-management-tools-client-side-ios-v7]] - 2026-12-26 · Premium Fraud Management Tools for iOS v7, device-data handoff, automatic-vault verification limits, PayPal Vault requirements and CocoaPods migration
- [[source-braintree-premium-fraud-management-tools-overview]] - Umbrella fraud-tool purpose, applicability and qualified chargeback-evidence workflow
- [[source-braintree-premium-fraud-management-tools-configuration]] - Umbrella configuration responsibilities and sandbox-first qualification

### Node testing and response reference

- [[source-braintree-general-testing-node]] - Node sandbox testing categories and explicit production boundaries
- [[source-braintree-transaction-response-node]] - Node transaction response identity/status/risk locators and outcome qualifications

### Local Payment Methods website guides

- [[source-braintree-local-payment-methods-overview]] - Developer-guide orientation and applicability/deprecation/currency boundaries
- [[source-braintree-local-payment-methods-configuration-javascript-v3]] - JavaScript v3 configuration responsibilities and account/environment prerequisites
- [[source-braintree-local-payment-methods-configuration-android-v5]] - Android v5 configuration checklist and historical certificate qualification
- [[source-braintree-local-payment-methods-configuration-ios-v7]] - iOS v7-routed configuration checklist, historical certificate and execution boundary
- [[source-braintree-local-payment-methods-client-side-custom-android-v5]] - Android v5 custom-client request/nonce handoff and dependency/webhook qualifications
- [[source-braintree-local-payment-methods-client-side-custom-ios-v7]] - 2026-12-26 · iOS v7 custom Local Payment Methods requests, Swift sample defect, webhook requirement and CocoaPods migration
- [[source-braintree-local-payment-methods-server-side-node]] - Node server transaction/notification responsibilities and Payment Context alternative boundary
- [[source-braintree-local-payment-methods-testing-go-live-node]] - Node local-payment sandbox fixtures, linked PayPal test account and production cautions
- [[source-braintree-local-payment-methods-pay-upon-invoice-javascript-v3]] - JavaScript v3 Pay Upon Invoice flow, prerequisites and payment/funding qualifications
- [[source-braintree-local-payment-methods-pay-upon-invoice-android-v5]] - Android v5 route carrying a JavaScript v3-only availability notice
- [[source-braintree-local-payment-methods-pay-upon-invoice-ios-v7]] - iOS v7 route carrying a JavaScript v3-only availability notice
- [[source-braintree-local-payment-methods-bancomatpay]] - BANCOMAT Pay initiation/payment-ID and later webhook single-use-token boundary
- [[source-braintree-local-payment-methods-mbway]] - MB WAY initiation, conditional applicability and notification/nonce handoff
- [[source-braintree-local-payment-methods-boleto-bancario]] - Boleto non-instant payment route with unresolved GraphQL support and currency tension
- [[source-braintree-local-payment-methods-trustly]] - Trustly non-instant association and unresolved family currency/lifecycle wording
- [[source-braintree-local-payment-methods-multibanco]] - Multibanco non-instant payment and seven-day completion/notification boundary
- [[source-braintree-local-payment-methods-oxxo]] - OXXO non-instant route with unresolved currency wording and example boundary
- [[source-braintree-local-payment-methods-alipay]] - Alipay limited-release applicability and unresolved currency-code/EUR/CNY relationship
- [[source-braintree-local-payment-methods-grabpay]] - GrabPay applicability notice with unresolved Singapore-versus-global seller scope
- [[source-braintree-local-payment-methods-satispay]] - Satispay limited-release Italy-buyer applicability and separate integration navigation

### Marketplace documentation

- [[source-braintree-marketplace-article-overview]] - article-level Marketplace model, scope and eligibility qualifications
- [[source-braintree-marketplace-guide-overview]] - developer-guide orientation, constraints and operation routes
- [[source-braintree-marketplace-article-onboarding]] - applicant, business and verification roles distinct from Node procedure
- [[source-braintree-marketplace-guide-onboarding-node]] - Node sub-merchant account creation, conditional information and pending result
- [[source-braintree-marketplace-guide-confirmation-node]] - Node post-verification approval/decline webhook confirmation
- [[source-braintree-marketplace-guide-create-node]] - Node sub-merchant transaction creation and service-fee route
- [[source-braintree-marketplace-article-processing]] - article-level service fees, escrow, refunds and chargeback responsibility
- [[source-braintree-marketplace-article-funding]] - article-level disbursement, escrow and exception-notification boundaries
- [[source-braintree-marketplace-guide-update-node]] - Node sub-merchant account updates and unchanged omitted attributes
- [[source-braintree-marketplace-guide-testing-go-live-node]] - sandbox simulations, production transition and real-payment cautions

The collected Marketplace overviews and recurring-billing overview state incompatibility, while the testing/go-live guide discusses recreating recurring-billing settings. The sources retain this unresolved conflict; none proves current Marketplace support or recurring-billing compatibility. See [[braintree-marketplace]].

### Recurring billing articles and response reference

- [[braintree-recurring-billing]] - provider-specific retrieval hub separating articles, Node guides and API references
- [[source-braintree-recurring-article-overview]] - article-level monthly billing model and prerequisites
- [[source-braintree-recurring-article-plans]] - Control Panel plan lifecycle and notice boundaries
- [[source-braintree-recurring-article-billing-cycles]] - monthly cycle anchoring and date/duration routes
- [[source-braintree-recurring-article-trial-periods]] - trial charge timing and customer-notice risk
- [[source-braintree-recurring-article-subscriptions]] - Control Panel subscription administration and consequential limits
- [[source-braintree-recurring-article-advanced-settings]] - retry, Past Due balance and proration conditions
- [[source-braintree-recurring-article-email-notifications]] - customer email triggers and activation scope
- [[source-braintree-recurring-article-add-ons-discounts]] - add-on and discount association and override routes
- [[source-braintree-recurring-article-mastercard-requirements]] - Mastercard-specific recurring-billing conditions
- [[source-braintree-subscription-response-node]] - Node response-history object values and evidence limits

### Control Panel, historical network updates and GraphQL website guides (C40)

- [[source-braintree-articles-control-panel-transactions-declines]] - 2026-12-26 · Braintree authorization and settlement decline codes, PayPal duplicate invoice IDs, and Visa and Mastercard retry guidance with unresolved Visa conflicts
- [[source-braintree-articles-control-panel-users-roles-scim-scim-integration]] - Braintree SCIM Integration Guide
- [[source-braintree-articles-risk-and-security-compliance-network-updates-2024-s-2024-all]] - Braintree Spring 2024 Network Updates
- [[source-braintree-articles-control-panel-users-roles-scim-scim-faq]] - Braintree SCIM FAQ
- [[source-braintree-articles-risk-and-security-compliance-network-updates-2023-f-2023-all]] - Braintree Fall 2023 Visa and Mastercard Network Updates
- [[source-braintree-articles-risk-and-security-compliance-network-updates-2024-f-2024-all]] - Braintree April 2025 Network Release Guide
- [[source-braintree-articles-guides-single-sign-on-sso]] - 2026-12-26 · SAML 2.0 Control Panel SSO onboarding, login testing, MFA attribution, pre-SCIM user conversion and IdP migration
- [[source-braintree-graphql-integration-guides-ach-direct-debit]] - Braintree GraphQL ACH Direct Debit Integration Guide
- [[source-braintree-graphql-guides-transactions]] - Braintree GraphQL Transactions Guide
- [[source-braintree-articles-risk-and-security-compliance-network-updates-2023-s-2023-all]] - Braintree All Spring 2023 Network Updates
- [[source-braintree-graphql-guides-payment-methods]] - Braintree GraphQL Payment Methods Guide
- [[source-braintree-graphql-guides-making-api-calls]] - Braintree GraphQL: Making API Calls
- [[source-braintree-articles-risk-and-security-compliance-network-updates-2023-visa-f23]] - Braintree 2023 Visa Network Fee and Pricing Updates
- [[source-braintree-graphql-guides-request-batching]] - Braintree GraphQL Request Batching Guide
- [[source-braintree-articles-risk-and-security-compliance-network-updates-2024-mc-su24]] - Braintree 2024 Mastercard Network Updates
- [[source-braintree-graphql-integration-guides-credit-cards]] - Braintree GraphQL Credit Card Integration Guide
- [[source-braintree-articles-risk-and-security-compliance-network-updates-2023-visa-s23]] - Braintree Visa Spring 2023 Network Updates
- [[source-braintree-articles-risk-and-security-compliance-network-updates-2024-v-su24]] - Braintree Visa Network Updates (2024 v-su24)
- [[source-braintree-articles-risk-and-security-compliance-network-updates-appendix]] - Braintree Network Updates Appendix
- [[source-braintree-graphql-guides-search]] - Braintree GraphQL Search Guide
- [[source-braintree-graphql-guides-concepts]] - Braintree GraphQL Payment API Concepts
- [[source-braintree-graphql-integration-guides-venmo]] - Braintree GraphQL Venmo Integration Guide
- [[source-braintree-graphql-guides-connections]] - Braintree GraphQL Connections and Pagination Guide
- [[source-braintree-graphql-guides-migrating]] - Braintree GraphQL Server SDK Migration Guide
- [[source-braintree-graphql-guides-customers]] - Braintree GraphQL Customers Guide
- [[source-braintree-graphql-integration-guides-apple-pay]] - Braintree GraphQL Apple Pay Integration Guide
- [[source-braintree-articles-risk-and-security-compliance-network-updates-2023-mastercard-f23]] - Braintree 2023 Mastercard Network Fee and Advice-Code Updates
- [[source-braintree-graphql-integration-guides-account-onboarding]] - Braintree GraphQL Account Onboarding
- [[source-braintree-articles-guides-application-uploader-overview]] - Braintree Application Uploader Overview
- [[source-braintree-articles-risk-and-security-compliance-network-updates-overview]] - Braintree Network Updates Overview
- [[source-braintree-articles-guides-fraud-tools-overview]] - Braintree Fraud Tools Overview
- [[source-braintree-graphql-integration-guides-google-pay]] - Braintree GraphQL Google Pay Integration Guide
- [[source-braintree-graphql-integration-guides-financing-options]] - Braintree GraphQL Brazil Billing Agreement Installments Guide
- [[source-braintree-articles-guides-application-uploader-paypal-intake-data-dictionary]] - Braintree PayPal Intake Data Dictionary
- [[source-braintree-articles-risk-and-security-compliance-network-updates-2023-mastercard-s23]] - Braintree Mastercard Spring 2023 Network Updates
- [[source-braintree-articles-guides-application-uploader-paypal-uob-api-data-dictionary]] - Braintree Account Onboarding API Data Dictionary
- [[source-braintree-graphql-guides-collecting-payment-information]] - Braintree GraphQL Collecting Payment Information Guide
- [[source-braintree-graphql-guides-testing]] - Braintree GraphQL: Testing in Sandbox
- [[source-braintree-graphql-guides-node-query]] - Braintree GraphQL Node Query Guide
- [[source-braintree-graphql-integration-guides-uploading-files]] - Braintree GraphQL Uploading Files for Mutations Guide
- [[source-braintree-articles-risk-and-security-compliance-data-protection-laws]] - Braintree Data Protection Laws Guidance
- [[source-braintree-articles-risk-and-security-compliance-network-compliance]] - Braintree Network Compliance Guidance
- [[source-braintree-articles-guides-paypal-here]] - Braintree PayPal Here on Braintree
- [[source-braintree-articles-guides-payment-methods-masterpass]] - Braintree Masterpass Historical Payment Method Guide
- [[source-braintree-graphql-integration-guides-local-payment-contexts]] - Braintree GraphQL Local Payment Contexts Integration Guide
- [[source-braintree-articles-guides-configuring-spf-records]] - Braintree Configuring SPF Records
- [[source-braintree-articles-guides-application-uploader-sample-file]] - Braintree Application Uploader Sample File
- [[source-braintree-articles-risk-and-security-compliance-prohibited-transactions]] - Braintree Prohibited Transactions
- [[source-braintree-articles-risk-and-security-compliance-network-updates-2023-all-networks-s23]] - Braintree Icelandic Krona Spring 2023 All-Network Update
- [[source-braintree-articles-guides-fraud-tools-basic-overview]] - Braintree Basic Fraud Tools Overview

### Other website documentation


- [[source-braintree-articles-risk-and-security-chargebacks-retrievals-chargeback-reason-codes]] - Braintree Chargeback Reason Codes
- [[source-braintree-articles-risk-and-security-chargebacks-retrievals-disputing-chargebacks]] - Braintree Disputing Chargebacks
- [[source-braintree-articles-risk-and-security-risk-factors-identifying-fraud]] - Braintree Identifying Fraud Guide
- [[source-braintree-articles-risk-and-security-compliance-pci-compliance]] - Braintree PCI Compliance Guidance
- [[source-braintree-articles-risk-and-security-compliance-overview]] - Braintree Compliance Overview
- [[source-braintree-articles-risk-and-security-compliance-ecommerce-website-requirements]] - Braintree Ecommerce Website Requirements
- [[source-braintree-articles-risk-and-security-chargebacks-retrievals-overview]] - Braintree Chargebacks, Retrievals, and Pre-Arbitrations Overview
- [[source-braintree-articles-risk-and-security-chargebacks-retrievals-reducing-chargebacks]] - Braintree Reducing Chargebacks
- [[source-braintree-articles-risk-and-security-card-brand-monitoring-programs-overview]] - Braintree Card Brand Monitoring Programs Overview
- [[source-braintree-articles-risk-and-security-risk-factors-mitigating-risk]] - Braintree Mitigating Risk
- [[source-braintree-articles-risk-and-security-underwriting-overview]] - Braintree Underwriting Overview
- [[source-braintree-articles-risk-and-security-underwriting-periodic-reviews]] - Braintree Periodic Underwriting Reviews

- [[source-braintree-payment-methods-ach]] - ACH verification, delayed/reversible settlement, returns and internally conflicting void guidance
- [[source-braintree-payment-methods-venmo]] - Venmo checkout/vaulting, merchant and customer eligibility, profile setup and refund window
- [[source-braintree-payment-methods-apple-pay]] - conditional Apple Pay platform scope, DPAN model, consent guidance and certificate setup
- [[source-braintree-payment-methods-google-pay]] - Android/web eligibility and method-specific card, fraud and vaulting boundaries
- [[source-braintree-payment-methods-local-payment-methods]] - regional methods, PayPal-account prerequisite, redirect contexts and unsupported recurring/dispute routes
- [[source-braintree-payment-methods-secure-remote-commerce]] - 2026-12-26 · Visa Click to Pay (SRC) end of support, transaction error and decline risk, and JavaScript v4 Hosted Fields guidance for card payments
- [[source-braintree-payment-methods-paypal-credit]] - deprecated credit-line guide and separate Pay Later successor route
- [[source-braintree-payment-methods-unionpay]] - dedicated integration deprecation/limited-release tension, SMS verification and qualified card behavior
- [[source-braintree-payment-methods-paypal-pay-later-offers]] - country-qualified offers, Checkout with Vault enablement and messaging restrictions
- [[source-braintree-payment-methods-sepa-direct-debit]] - pilot-only mandate/setup, post-disbursement returns and recurring support

- [[source-braintree-payment-methods-paypal-best-practices]] - PayPal integration practices and their qualified platform, checkout and vaulting boundaries
- [[source-braintree-payment-methods-paypal-disputes]] - PayPal-specific dispute access, deadlines and evidence routes distinct from card disputes
- [[source-braintree-paypal-pay-later-offers-javascript-v3]] - JavaScript v3 Pay Later presentation and setup route with conflicting same-date offer-table warning
- [[source-braintree-payment-methods-paypal-setup-guide]] - PayPal Business Account and Braintree production setup sequence and prerequisites
- [[source-braintree-paypal-checkout-with-vault-javascript-v3]] - JavaScript v3 checkout-plus-vault consent, token handoff and returning-customer distinction
- [[source-braintree-payment-methods-paypal-processing]] - PayPal authorization, capture, settlement transition, partial-settlement and legacy-vault boundaries
- [[source-braintree-payment-methods-paypal-funding-reconciliation]] - PayPal funding and Settlement Withdrawal route separate from reconciliation and deposit proof
- [[source-braintree-payment-methods-paypal-overview]] - PayPal payment-method orientation, availability and One-Time/Vaulted/Recurring routes
- [[source-braintree-payment-methods-paypal-shared-data]] - PayPal account creation/linking data-sharing categories and consent boundary
- [[source-braintree-paypal-messaging-javascript-v3]] - JavaScript v3 URL whose captured body covers native iOS/Android Pay Later Messaging eligibility and Drop-in exclusion

- [[source-braintree-control-panel-security-two-factor-authentication]] - Control Panel 2FA requirement, method order and account-recovery boundaries, not payment authentication
- [[source-braintree-control-panel-security-rotating-api-keys]] - API-key exposure response and safe overlapping-validity cutover
- [[source-braintree-fraud-tools-basic-risk-threshold-rules]] - velocity-check configuration, supported methods, required submitted fields and override limit
- [[source-braintree-fraud-tools-basic-avs-cvv-rules]] - credit-card AVS/CVV post-approval gateway rejection and Vault/international qualifications
- [[source-braintree-fraud-tools-3d-secure]] - cardholder authentication, enrollment and conditional liability shift, not authorization proof
- [[source-braintree-fraud-tools-premium-fraud-protection]] - named Fraud Protection approve/decline decision route, distinct from Advanced
- [[source-braintree-fraud-tools-premium-fraud-protection-advanced]] - Advanced eligibility, review flow and Not Evaluated fallback
- [[source-braintree-fraud-tools-premium-kount-custom]] - Kount risk-decision handoff, finality/discrepancy and responsibility split
- [[source-braintree-fraud-tools-premium-chargeback-protection]] - two named tools, conditional protection and eligibility, unresolved bypass support conflict and indemnity direction
- [[source-braintree-fraud-tools-premium-effortless-chargeback-protection]] - reason-code-specific evidence, conditional fee/amount waiver and non-waived fee limits

- [[source-braintree-get-started-overview]] - merchant/gateway roles, Direct/Extend/Auth orientation and Control Panel/API interaction routes
- [[source-braintree-get-started-explore]] - getting-started navigation map without importing linked-guide behavior
- [[source-braintree-get-started-try-it-out]] - Sandbox versus Production testing, isolation and non-transfer boundaries
- [[source-braintree-get-started-get-paid]] - post-settlement funding guidance distinct from payment acceptance and deposit proof
- [[source-braintree-get-started-payment-methods]] - collected method categories, eligibility limits and unresolved SRC support-status conflict
- [[source-braintree-get-started-currencies]] - presentment/settlement currencies and qualified multi-currency setup
- [[source-braintree-get-started-data-migration-overview]] - import/export orientation and migration scope limits
- [[source-braintree-get-started-data-migration-imports]] - inbound secure transfer, identifier mapping and two-import limit
- [[source-braintree-get-started-data-migration-exports]] - outbound Vault export, PCI/key prerequisites and two-export limit
- [[source-braintree-get-started-data-migration-public-key]] - public-key encryption route with current-key acquisition boundary

- [[source-braintree-control-panel-important-gateway-credentials]] - environment-specific gateway credentials and merchant-account identifiers with role and private-key security boundaries
- [[source-braintree-control-panel-search]] - basic and advanced Control Panel searches with object-specific results, indexing delays and CSV limits
- [[source-braintree-control-panel-users-roles-managing-users-roles]] - user and role administration, account activation and password-reset safety boundaries
- [[source-braintree-control-panel-vault-update]] - Vault customer, payment-method and address updates with PCI, subscription, AVS and shipping boundaries
- [[source-braintree-control-panel-vault-card-verification]] - card-verification purpose and outcomes, distinct from payment authorization and customer identity
- [[source-braintree-control-panel-custom-fields]] - custom-field configuration, visibility and permission boundaries
- [[source-braintree-control-panel-users-roles-log-in-with-paypal]] - PayPal-credential access to Braintree Control Panel, distinct from PayPal payment setup
- [[source-braintree-control-panel-vault-create]] - Control Panel Vault customer creation, card and CVV boundaries, distinct from payment authorization
- [[source-braintree-control-panel-users-roles-role-permissions]] - role-permission action scopes and the preserved Account Admin versus Forward API scope tension
- [[source-braintree-control-panel-vault-overview]] - Vault administration, export and CVV boundaries with routes to dedicated operation pages

- [[source-braintree-control-panel-reporting-overview]] - Control Panel report categories and account/location qualifications, with dedicated report pages for eligibility detail
- [[source-braintree-control-panel-reporting-settlement-batch-summary]] - processor batch totals, report access, exclusions, cutoff and email settings without funding proof
- [[source-braintree-control-panel-reporting-transaction-level-fee-report]] - pricing-model fee report, country-eligibility conflict, post-disbursement availability and reconciliation limits
- [[source-braintree-control-panel-reporting-transaction-summary]] - current-status trend report that must not be used for reconciliation
- [[source-braintree-control-panel-reporting-decline-analysis]] - decline-rate views and data-skew boundaries, not a retry policy
- [[source-braintree-control-panel-reporting-expiring-cards]] - Vault expiry report and separate card-update/action boundary
- [[source-braintree-control-panel-reporting-1099-k]] - qualified 1099-K access, timing and processor-specific form boundaries in the collected page
- [[source-braintree-control-panel-reporting-grant-api-report]] - beta Grant API recipient count and volume report with limited visibility
- [[source-braintree-control-panel-webhooks]] - Control Panel webhook configuration, permission, test and production-caution routes
- [[source-braintree-control-panel-audit-webhooks]] - select-partner authentication/admin notification catalog distinct from transaction webhooks

- [[source-braintree-control-panel-managing-authorizations]] - verify/store versus repeated authorization, qualified amount adjustments, and conflicting region availability in the collected page
- [[source-braintree-control-panel-email-receipts]] - transaction/refund email-receipt activation, configuration, manual generation and custom-receipt boundaries
- [[source-braintree-control-panel-bank-identification-numbers]] - Control Panel/CSV BIN lookup, six-digit availability and dated PCI qualifications
- [[source-braintree-control-panel-duplicate-checking]] - conditional duplicate matching, default time window, gateway rejection and Control Panel configuration
- [[source-braintree-control-panel-transaction-create]] - manual creation and payment-method eligibility with authorization/settlement boundaries
- [[source-braintree-control-panel-transaction-clone]] - copied transaction data, compatibility restrictions, CVV and permission boundaries
- [[source-braintree-transaction-lifecycle]] - authorization, settlement submission, settling and merchant-account settlement without inferred bank funding
- [[source-braintree-control-panel-gateway-rejections]] - gateway-rule versus bank decline, pre/post-authorization rejection and automatic-void limits
- [[source-braintree-control-panel-transaction-issues]] - separate issue category, notification/recipient routes and absent investigation workflow
- [[source-braintree-control-panel-descriptors]] - soft, hard and dynamic descriptors with bank, region and Control Panel/API boundaries

- [[source-braintree-best-practices-node]] - 2026-12-26 · Node.js best practices for response codes, SDK versions, timeout recovery, TLS and browser testing
- [[source-braintree-authorization-responses]] - processor authorization response classes, gateway-rejection distinction and card-network retry restrictions
- [[source-braintree-exceptions-node]] - Node server-SDK exception categories and distinct timeout boundaries without inferred transaction failure or retry safety
- [[source-braintree-result-objects-node]] - Node result-wrapper versus collection behavior, and validation-only error details distinct from other failed results
- [[source-braintree-server-sdk-deprecation-policy]] - server-SDK lifecycle categories and maintenance routes without inferring a current version's status
- [[source-braintree-server-sdk-migration-guide-node]] - historical Node 2.24.0-or-earlier to v3 migration changes and damaged legacy-function rendering
- [[source-braintree-upgrade]] - historical Server-to-Server, Transparent Redirect and Braintree.js migration routes to client SDKs and payment-method nonces
- [[source-braintree-settlement-responses]] - capture-request processor responses distinguishing settled, pending and declined outcomes
- [[source-braintree-avs-cvv-responses]] - AVS postal/street and CVV response categories, with damaged response-object naming and no inferred transaction outcome
- [[source-braintree-merchant-advice-codes]] - optional Mastercard advice codes, stop/no-retry instructions and exact wait durations under separate retry restrictions

- [[source-braintree-recurring-billing-manage-node]] - Node.js subscription-management guide covering status-qualified updates, proration and failed-charge behavior, past-due retries, version-qualified retry settlement, and transaction-based refunds
- [[source-braintree-recurring-billing-testing-go-live-node]] - Braintree Node.js route for sandbox recurring-billing setup and test-value locators, plus the separate production credentials, recreated settings and plans, environment switch, and limited real-payment settlement checks
- [[source-braintree-recurring-billing-create-node]] - Braintree Node.js guide to stored-payment-method and plan prerequisites, plan-derived subscription setup, and start-date or trial-dependent creation, charge and status timing
- [[source-braintree-recurring-billing-overview]] - Braintree recurring-billing availability, plan-and-Vault setup flow, and `Pending`, `Active`, `Past Due`, `Expired` and `Canceled` subscription meanings
- [[source-braintree-recurring-billing-plans-node]] - Braintree plan-template inheritance, EU price and dormant-customer notice qualification, and Control Panel/API boundaries for recurring-billing add-ons and discounts
- [[source-braintree-transactions-guide-node]] - Node.js transaction guide distinguishing sale authorization, settlement submission, pre-settlement void, refund, parameter-scoped validation errors, and account-qualified dispute retrieval
- [[source-braintree-webhooks-disbursement-node]] - Node.js `disbursement` and deprecated `transaction_disbursed` notification conditions for Braintree-funded merchant accounts, with broad payload-category and bank-departure boundaries
- [[source-braintree-webhooks-sub-merchant-account-node]] - Node.js Braintree Marketplace sub-merchant approval and decline notification conditions, with notification-kind, trigger-time and `MerchantAccount` payload routes
- [[source-braintree-webhooks-test-node]] - Node.js `check` test notification triggered in the Control Panel, with only notification kind and UTC trigger time documented and no business-object payload established
- [[source-braintree-webhooks-braintree-auth-node]] - Closed-beta Node.js Braintree Auth notifications for connected-merchant underwriting/application and PayPal link-status events, with connected-merchant and OAuth-application payload routes

- [[source-braintree-subscription-create-node]] - Node.js subscription creation using a vaulted payment-method token or conditional nonce, with 3DS-first-transaction, merchant-account currency, plan-modification and start-date qualifications routed to exact raw sections
- [[source-braintree-subscription-update-node]] - Node.js updates to an existing subscription, including add-on and discount add-update-remove scope, conditional 3DS-enriched nonce guidance for the next transaction, and the option that removes all existing add-ons and discounts
- [[source-braintree-transaction-search-node]] - Node.js transaction search through `gateway.transaction.search()`, with callback `response.each()` consumption, criteria routes, the preserved policy limitation, refund-versus-credit scope, and timezone-qualified date searches
- [[source-braintree-transaction-submit-for-partial-settlement-node]] - Node.js multiple partial settlement against one parent authorization, with separate child transactions and child-only refund restrictions, plus a preserved payment-method availability conflict and damaged lifecycle-status rendering
- [[source-braintree-transaction-adjust-authorization-node]] - Node.js adjustment of an `authorized` transaction's amount, with lower-amount partial-reversal attempts, higher-amount incremental-authorization attempts, and the some-market merchant-fee qualification
- [[source-braintree-transaction-clone-transaction-node]] - Node.js creation of a new transaction by copying all original attributes except amount, with required amount and settlement-submission option input plus Braintree's preferred Vault-reuse alternative
- [[source-braintree-transaction-hold-in-escrow-node]] - Braintree Marketplace-specific Node.js hold-in-escrow invocation by transaction ID, limited to `authorized` or `submitted_for_settlement` transactions and preserving the empty-handler result boundary
- [[source-braintree-transaction-release-from-escrow-node]] - Braintree Marketplace-specific Node.js escrow release by transaction ID, with the `held` prerequisite, master/sub-merchant fund distribution, next-business-day timing, and empty-handler evidence boundary
- [[source-braintree-transaction-cancel-release-node]] - Braintree Marketplace-specific Node.js cancellation of a previously requested escrow release while `escrow_status` is `release_pending`, explicitly distinct from refund evidence
- [[source-braintree-transaction-line-item-find-all-node]] - Node.js transaction-ID retrieval of a Transaction Line Item collection, with callback and Promise result variables, the preserved policy notice, and unreconstructed damaged explanatory prose

- [[source-braintree-dispute-add-text-evidence-node]] - Braintree Node.js text-evidence addition for `open` disputes, restricted to merchants with Control Panel dispute access, with plain and categorized evidence routes and a separate finalization boundary for submission to the banks
- [[source-braintree-merchant-account-create-node]] - Node.js merchant-account creation examples covering individual/business identity, bank-oriented funding, terms acceptance, master-merchant association, callback arguments and a Promise-resolved result value, without establishing universal onboarding eligibility
- [[source-braintree-merchant-account-create-for-currency-node]] - Braintree Node.js currency-specific merchant-account creation for Braintree Auth merchants, with callback and Promise result handling plus unsupported-currency validation routes
- [[source-braintree-merchant-account-update-node]] - Node.js merchant-account update example using an account identifier, an individual first-name change and a `result.success` callback check, with a separate not-found route and no inferred wider update effects
- [[source-braintree-merchant-account-all-node]] - Node.js merchant-account collection retrieval through `gateway.merchantAccount.all()`, with callback `forEach` consumption and displayed `currencyIsoCode` access, without importing account-creation or update behavior
- [[source-braintree-merchant-account-find-node]] - Node.js single merchant-account lookup by ID through `gateway.merchantAccount.find()`, with callback arguments and separate response-object and not-found routes
- [[source-braintree-webhooks-grant-api-node]] - Node.js Grant API notifications for updates to previously granted payment instruments and grantor revocation, with side-qualified update kinds and broad payload-category routes
- [[source-braintree-webhooks-oauth-node]] - Node.js OAuth access-revocation notification for connected merchants, with production closed-beta and sandbox open-beta qualifications plus payload and parsing routes
- [[source-braintree-webhooks-local-payment-methods-node]] - Node.js instant local-payment completion and reversal versus non-instant funding and expiry events, with the completion event's separate nonce-based Transaction Sale route
- [[source-braintree-settlement-batch-summary-generate-node]] - Node.js date-scoped settlement batch summary reporting with single-custom-field grouping examples and callback or Promise access to summary records

- [[source-braintree-search-fields-node]] - Node.js search-field categories and operators, including the 255-character text limit and distinct non-time versus time-range boundary semantics
- [[source-braintree-search-results-node]] - Node.js search-result consumption through version-qualified no-callback object-mode streams or callback-provided `each` iteration, with lazy-fetch race behavior, maximum-count guidance and transaction-versus-other-search caps
- [[source-braintree-customer-search-node]] - Node.js customer search through `gateway.customer.search()`, with callback `response.each()` consumption, raw routes for filter examples and operator restrictions, the preserved results-limitation notice, and the unavailable all-customers Node call
- [[source-braintree-credit-card-verification-search-node]] - Node.js credit-card-verification search by verification, customer, card, payment-method, billing-address or creation-time criteria, with callback iteration, qualified timezone behavior and a preserved policy-based result-limitation notice
- [[source-braintree-dispute-accept-node]] - Braintree Node.js dispute acceptance by ID, restricted to merchants with Control Panel dispute access, with the prior-refund do-not-accept warning and an unreconstructed missing status-eligibility value
- [[source-braintree-dispute-finalize-node]] - Braintree Node.js dispute finalization for `Open` disputes, restricted to merchants with Control Panel dispute access, requiring the finalize call to submit evidence to the banks and transition status to `Disputed`
- [[source-braintree-dispute-find-node]] - Braintree Node.js single-dispute lookup by dispute ID, restricted to merchants with Control Panel dispute access and preserving the results-limitation policy notice
- [[source-braintree-dispute-search-node]] - Braintree Node.js dispute search with callback `response.forEach()` result access, raw routes for criteria and operators, Control Panel access qualification, and the preserved results-limitation notice
- [[source-braintree-document-upload-create-node]] - Node.js document-upload creation with an `EvidenceDocument` kind and file-stream example, preserving the displayed result-variable mismatch and no inference that upload creation submits dispute evidence
- [[source-braintree-dispute-remove-evidence-node]] - Braintree Node.js removal of one evidence item by dispute and evidence IDs while the dispute is `Open`, restricted to merchants with Control Panel dispute access and distinct from evidence submission or finalization

- [[source-braintree-payment-method-create-node]] - Node.js existing-customer payment-method creation with required customer ID and nonce, default and billing-address behavior, payment-type limits on duplicate rejection, card-verification and Premium Fraud Management Tools guidance, and nonce-versus-raw-card precedence
- [[source-braintree-payment-method-update-node]] - Node.js stored-payment-method updates by token, including shared or replacement billing-address behavior, PayPal/default-method restrictions, card verification with the AVS-update transaction/CVV rejection condition, and nonce-association and precedence rules
- [[source-braintree-subscription-search-node]] - Node.js subscription search through `gateway.subscription.search()`, with callback and stream result consumption, qualified filter-example routes, the preserved results-limitation policy notice, and no reconstructed SDK version from the damaged rendering
- [[source-braintree-subscription-retry-charge-node]] - Node.js manual retry of a past-due subscription charge, with the explicit example amount, displayed success access, and separate transaction-settlement submission route
- [[source-braintree-payment-method-grant-node]] - limited-release Node.js Grant API route for giving another Braintree merchant controlled access to one customer payment method through a recipient access token and returned nonce
- [[source-braintree-payment-method-revoke-node]] - limited-release Node.js revocation of a payment-method grant, deleting the granted version from the receiving merchant's Vault without importing the separate payment-method deletion cascade
- [[source-braintree-webhooks-transaction-node]] - Node.js ACH and SEPA Direct Debit transaction settlement notification kinds, qualified post-settled decline wording, and damaged availability/attribute-rendering boundaries
- [[source-braintree-webhooks-account-updater-node]] - feature-restricted Account Updater daily-report webhook, including its 24-hour updated-method scope, no-updates suppression, payload-category route, and one-week report-link expiry
- [[source-braintree-webhooks-fraud-protection-node]] - Node.js `transaction_reviewed` notification for an accepted or rejected Fraud Protection Dashboard review, with requested-not-completed void/refund scope and review payload categories
- [[source-braintree-address-find-node]] - Node.js lookup of one address by customer ID plus address ID, with `err`/`address` callback evidence, separate response-object navigation, and a shared customer-or-address not-found route

- [[source-braintree-plan-update-node]] — plan updates, omission warning and override/trial guidance
- [[source-braintree-plan-create-node]] — merchant prerequisite and plan-creation input routes
- [[source-braintree-plan-find-node]] — single-plan lookup and result forms
- [[source-braintree-add-on-all-node]] — add-on collection retrieval and SDK-language boundary
- [[source-braintree-discount-all-node]] — discount collection retrieval and result access
- [[source-braintree-credit-card-update-node]] — stored-card update and nonce/raw-card precedence
- [[source-braintree-credit-card-create-node]] — card creation and qualified PCI/input guidance
- [[source-braintree-credit-card-expiring-between-node]] — expiry-date retrieval and incomplete-example boundaries
- [[source-braintree-credit-card-find-node]] — card-token lookup and qualified alternative guidance
- [[source-braintree-credit-card-delete-node]] — card-token deletion without imported downstream effects
- [[source-braintree-address-create-node]] — customer-scoped Vault address creation and limits
- [[source-braintree-webhooks-dispute-node]] — dispute notification triggers and attribute routes
- [[source-braintree-address-update-node]] — address-ID/customer-ID updates and error routes
- [[source-braintree-address-delete-node]] — address deletion and payment-method reference removal
- [[source-braintree-plan-all-node]] — callback/Promise retrieval of a Plan collection
- [[source-braintree-customer-update-node]] — customer updates and payment-method update boundaries
- [[source-braintree-transaction-find-node]] — transaction lookup and Marketplace-qualified escrow example
- [[source-braintree-subscription-cancel-node]] — subscription cancellation and billing-effect guidance
- [[source-braintree-webhooks-subscription-node]] — subscription notification triggers and payload limits
- [[source-braintree-subscription-find-node]] — subscription lookup, result handling and policy notice
- [[source-braintree-customer-create-node]] — Node customer creation and verification variants with retained evidence gaps
- [[source-braintree-payment-method-find-node]] — stored payment-method lookup and result-limitation notice
- [[source-braintree-webhooks-payment-method-node]] — scoped payment-method revocation and customer-data update events
- [[source-braintree-customer-delete-node]] — customer deletion and cascading consequences
- [[source-braintree-customer-find-node]] — customer-ID lookup with an explicit missing-code limitation
- [[source-braintree-tokenization-key-javascript-v3]] — reduced-privilege client authorization and JavaScript initialization
- [[source-braintree-webhooks-testing-go-live-node]] — sample versus delivered webhook testing and limitations
- [[source-braintree-payment-method-nonce-find-node]] — non-consuming nonce lookup and risk-check information
- [[source-braintree-payment-method-nonce-create-node]] — nonce creation with source-qualified usage guidance
- [[source-braintree-payment-method-delete-node]] — deletion and associated-subscription consequences
- [[source-braintree-transaction-submit-for-settlement-node]] — explicit Node settlement submission and availability-qualified adjustment/data routes
- [[source-braintree-authorization-overview]] — client-authorization capability comparison and selection guidance
- [[source-braintree-client-token-generate-node]] — Node token generation and customer-ID variant
- [[source-braintree-transaction-void-node]] — void eligibility and conditional reversal
- [[source-braintree-authorization-client-token]] — signed-token roles and validity boundaries
- [[source-braintree-hosted-fields-events-javascript-v3]] — JavaScript Hosted Fields events and field-state retrieval
- [[source-braintree-transaction-refund-node]] — Node refund requirements and failure distinctions
- [[source-braintree-webhooks-parse-node]] — webhook parsing, ordering and retry qualifications
- [[source-braintree-payment-method-nonces]] — nonce/single-use naming, use and lifespan boundaries
- [[source-braintree-webhooks-create-node]] — webhook configuration and destination requirements
- [[source-braintree-get-started]] — initial integration and client/server flow; preserves the website-versus-repository Drop-in lifecycle-date conflict
- [[source-braintree-transaction-sale-node]] — Node transaction creation and raw-detail routes, including the risk/fraud prerequisite and an inconsistent example
- [[source-braintree-webhooks-overview]] — notification overview, permissions and volume boundaries
- [[source-braintree-control-panel-overview]] — administrative UI, reporting limitations and environment isolation
- [[source-braintree-credit-cards-client-javascript-v3]] — version-qualified Card Fields/Hosted Fields support boundary

## GraphQL API Contract

Latest ingested delta: `default-branch@eb3aaef` (committed 2026-11-10, ingested 2026-12-28). Mastercard link IDs can now be supplied for externally stored cards, separately from payment tokens. The schema also exposes scored risk factors and a nullable Account Updater result on the card transaction snapshot. The comparison adds no PayPal or Venmo checkout, vaulting or tokenization operation. See [[source-github-graphql-api]] for the request conditions and response fragment, and [[changelog-github-graphql-api]] for the three dated changes.

Latest ingested schema baseline: `default-branch@9f76e60`, exact SHA `9f76e60580da00f6740a20692d0b5ea2f313d93e`, committed 2026-10-20 and ingested 2026-10-23. Approved additive full review with focused reading preserves the prior `3a89f42` history. The new contract removes the two PayPal shipping booleans in favor of `shippingPreference`, replaces merchant-account search `id` with a token-oriented text filter, and makes the subscription response's payment-method ID nullable while creation still requires it. It adds 3DS device/status fields, qualified refund-surcharge attribution, transaction customer names and OAuth-scope descriptions. Schema additions and dated deprecation prose do not prove client-SDK support, merchant eligibility, a new enforcement date or payment success. [[source-github-graphql-api]] [[changelog-github-graphql-api]]

The `braintree/graphql-api` baseline at exact commit `3a89f42` exposes the GraphQL contract for transaction authorization, charge, capture, partial capture, refunds and voids; client tokens, tokenization and vaulting; PayPal one-time payments and billing agreements; Venmo payment contexts; 3D Secure; and recurring billing plans and subscriptions.

The schema is field-level contract evidence, not proof of merchant enablement or client-SDK support. Integration questions should combine it with the appropriate Web, Android, iOS, or server SDK source rather than treating schema presence as an end-to-end capability claim.

## Node.js Server SDK Surface

Node `braintree@3.41.1` fixes local `NotFoundError` failures for safe integer IDs such as `gateway.customer.find(12345)`. The same path check applies to existing vaulted-token and transaction operations. Keep zero-padded or large IDs as strings. Vault creation, sale options and reversal behavior are unchanged. [[source-github-braintree-node]] [[changelog-github-braintree-node]]

Node package `braintree@3.41.0` adds gateway-selected void/full-refund reversal, previous Mastercard external-vault link inputs in sale/verification signatures, and five validation constants. Reversal validates the path ID but forwards options without PHP's explicit field allowlist; resolved API errors remain `success: false` results. Existing direct transaction create/credit forwarding, runtime/dependencies and all 3.39.0/3.40.0 history remain preserved. No merchant enablement or payment execution is inferred. [[source-github-braintree-node]] [[changelog-github-braintree-node]]

`braintree@3.39.0` provides gateway configuration, client-token generation, customer and payment-method vault operations, transaction authorization and settlement, refunds and voids, PayPal and Venmo instruments, card verification and 3DS data, plans and subscriptions, and signed webhook parsing.

The server SDK does not render checkout. Browser or native SDKs collect approval or payment data and return a nonce or token to the merchant server. PayPal customer sessions are restricted to authorized merchants, and legacy Venmo SDK transaction parameters warn merchants to migrate to Pay with Venmo.

The Node `braintree@3.40.0` update expands local path-ID/token validation to a nonempty ASCII letter/digit/underscore/hyphen allowlist, adds ACH-type transaction search, and announces refund `surchargeAmount` support. Existing refund options forwarding is unchanged; no live acceptance or ACH enablement is inferred. Audit custom IDs and error handling before upgrade. The `3.39.0` baseline remains preserved in [[source-github-braintree-node]] and [[changelog-github-braintree-node]].

## PHP Server SDK Surface

PHP `braintree_php@6.40.1` restores integer IDs in URL paths and includes them in dispute not-found messages. Customer lookup accepts zero locally, but payment-method and transaction lookups still reject `0` and `"0"`. See [[braintree-server-sdk]] for the Node.js and Ruby differences, [[source-github-braintree-php]] for the PHP checks and [[changelog-github-braintree-php]] for the upgrade history.

PHP `braintree_php@6.40.0` fixes PHP 8.2+ dynamic-property deprecation notices in SignatureService and Error\Validation without changing signing or transaction logic. Composer still declares PHP >=7.3.0; the README separately updates tested branches, recommends latest-patch 8.4/8.5 and reports a PHP-runtime security advisory. These dated upstream claims are not an independent security assessment, and upgrading the SDK does not patch the interpreter. All earlier PHP knowledge remains preserved. [[source-github-braintree-php]] [[changelog-github-braintree-php]]

PHP `braintree_php@6.39.0` adds `reverse()` / `reverseNoValidate()` for a gateway-selected void or full refund, plus previous Mastercard external-vault link inputs and five validation constants. Reversal allows `apiRequestKey`, not a partial-refund amount; `reverseNoValidate()` still validates and throws on an unsuccessful validation result. Static card-verification enforces its expanded signature, unlike the direct gateway wrapper. Older PHP history remains intact. [[source-github-braintree-php]] [[changelog-github-braintree-php]]

`braintree_php@6.37.0` provides PHP gateway configuration, client-token generation, customer and payment-method vault operations, transaction authorization and settlement, refunds and voids, PayPal and Venmo instruments, plans and subscriptions, and signed webhook parsing.

The PHP package requires PHP 7.3 or later and supports key credentials or OAuth credentials without mixing them. Webhook signature verification specifically requires public/private API keys. The exact release hardens Address and Dispute path IDs, adds PayPal email validation codes, and adds preferred-payment-method context to client-token generation.

The separately retained `braintree_php@6.38.0` delta extends the existing path-segment helper across 14 gateway classes, with method-specific `InvalidArgumentException` or `NotFound` failures before HTTP dispatch. It adds settlement shipping fields (inherited by partial settlement), ACH-type search and explicit refund `surchargeAmount` acceptance plus validation code `97605`. These are PHP implementation changes, not gateway acceptance or merchant enablement proof. The `6.37.0` baseline remains preserved in [[source-github-braintree-php]] and [[changelog-github-braintree-php]].

## Ruby Server SDK Surface

Ruby `braintree@4.42.0` adds gateway-selected void/full-refund reversal via `Transaction.reverse`/`reverse!`, optional `api_request_key`, Mastercard external-vault card/customer and previous-link transaction/verification inputs, and six validation constants. Reversal does not accept a partial-refund amount or implement a local fallback; verification's declared signature is not invoked by its create method. All 4.40.0/4.41.0 knowledge remains version-qualified. [[source-github-braintree-ruby]] [[changelog-github-braintree-ruby]]

Ruby `braintree@4.41.0` adds preferred_payment_method_token to backend client-token generation and expands path-ID checks across15 gateways with Ruby-specific ArgumentError/stringification behavior. It also adds ACH-type search, explicit refund surcharge_amount and GET/DELETE query-hash forwarding without new encoding. This supersedes the older token-option gap below only for4.41.0; frontend saved-payment support and gateway acceptance remain separate. All4.40.0 history is preserved. [[source-github-braintree-ruby]] [[changelog-github-braintree-ruby]]

`braintree@4.40.0` provides Ruby gateway configuration, client-token generation, customer and payment-method vault operations, transaction authorization and settlement, refunds and voids, PayPal and Venmo instruments, plans and subscriptions, and signed webhook parsing.

The active 4.x package requires Ruby 2.6 or later and supports key credentials or OAuth credentials without mixing them. Its exact release hardens Address and Dispute path IDs, adds PayPal email validation codes, and adds network-qualified 3DS pass-through fields. Unlike the retained Node and PHP baselines, its client-token signature does not expose `preferredPaymentMethodToken`.

## Web SDK Surface

- Hosted Fields provides merchant-styled, Braintree-hosted card inputs.
- 3D Secure verifies card nonces and reports liability-shift outcomes.
- PayPal Checkout v6, Venmo, Fastlane, Apple Pay, and Google Pay connect external wallet experiences to Braintree processing.
- Local Payment, SEPA, US bank account, and Instant Verification cover additional payment and bank-verification paths.
- Data Collector, Payment Ready, and preferred-method signals support risk and presentation decisions but do not themselves prove eligibility.

## Card Brand Detection Utility

Latest implementation is `credit-card-type@10.3.1`, SHA `b1ca7027bcba9377382abaf7db8d6902c8842ec1`, delta ingested 2026-11-07 after the notes revision. It adds Elo ranges `650057-650081` and `651680-651704` without changing APIs or algorithms. The independent Braintree Web 3.148.0 pin now has matching utility-source evidence; this does not prove processing acceptance. All earlier knowledge and source_count 797 remain intact. [[source-github-credit-card-type]] [[changelog-github-credit-card-type]]

The 2026-11-07 notes-only delta adds upstream confirmation of the existing 10.3.0 Troy feature at the same SHA; it does not change detector implementation. The June commit-backed date, October GitHub publication and August baseline ingestion remain distinct in [[changelog-github-credit-card-type]].

`credit-card-type@10.3.0` is a standalone CommonJS utility that infers likely card brands from partial or complete number prefixes and supplies expected number lengths, formatting gaps, and security-code metadata. Its exact release adds Troy; the retained v10 changelog also records Naranja and Verve additions.

The package has no runtime dependencies and can be used independently of Braintree processing. It does not validate a PAN, choose a co-badged processing network, tokenize a card, establish merchant acceptance, or authorize a payment. Its mutable custom-card and ordering APIs affect subsequent detector calls in the same loaded module.

## UUID Utility

`@braintree/uuid@2.0.0` is a zero-argument CommonJS UUID v4 generator used in Braintree's JavaScript SDK ecosystem. It tries global `crypto.randomUUID()`, falls back to `crypto.getRandomValues()` with explicit version and variant bits, and throws when neither secure source is available; it has no insecure random fallback or runtime dependency.

The retained `braintree-web@3.144.0` package pins UUID `2.0.0`, while `braintree-web-drop-in@1.47.0` pins UUID `1.0.1`. The v2 implementation therefore cannot be projected onto that Drop-in baseline. UUID generation is internal utility behavior, not payment-resource creation, API idempotency, tokenization, eligibility, or transaction processing.

## Input Formatting Utility

`braintree/restricted-input` at `default-branch@8dcc6ea` contains package metadata for `restricted-input@4.2.0` and provides pattern-driven filtering and formatting for browser inputs. It accepts alpha, digit, and wildcard placeholders, inserts permanent characters, preserves selection state, handles paste and autofill events, and exposes the unformatted value and runtime pattern changes.

The utility uses separate iOS, Android Chrome or ChromeOS, KitKat WebView, IE9, and base strategies. Detected Samsung browser cases disable active formatting because the source notes that digits can be dropped. Exact classification is delegated to `@braintree/browser-detection@^2.1.1`. The package does not detect a card brand, validate a PAN, mask sensitive data, tokenize a card, establish merchant acceptance, or process a payment.

## Drop-in Surface

The additive `braintree-web-drop-in@1.48.0` update hardens the displayed card suffix through numeric conversion, truncation, and zero-padding; it retains the HTML template and the same runtime dependencies. This is not new checkout functionality or a digits-only validator. Its September 10 release leaves the September 1 no-updates notice unchanged, while the website guide gives October lifecycle dates; retain this unresolved source-specific conflict rather than infer renewed support. [[source-github-braintree-web-drop-in]] [[changelog-github-braintree-web-drop-in]] [[source-braintree-get-started]]

`braintree-web-drop-in@1.47.0` provides an opinionated UI for cards, PayPal, PayPal Credit, Venmo, Apple Pay, and Google Pay, with vaulted-method display, optional Data Collector output, and 3D Secure verification. It pins `braintree-web@3.123.2`, not the separately retained `3.144.0` modular SDK.

The repository schedules Drop-in deprecation for 2026-09-01 and unsupported status for 2027-09-01 and directs merchants to migrate to the modular Braintree SDK. Its notice says processing will be supported for one year after deprecation, while processing on unsupported SDKs may be suspended at any time. Current support status should be rechecked for time-sensitive guidance.

## Android SDK Surface

`braintree-android@5.35.0` adds Pay Later buttons and improves PayPal and Venmo return handling after Activity recreation. Pay Later modifies the checkout request, so use a separate request for ordinary PayPal. Button availability does not guarantee a nonce. Vaulting and server transaction requirements are unchanged. [[source-github-braintree-android]] [[changelog-github-braintree-android]] [[braintree-android-sdk]]

`braintree-android@5.34.0` adds per-launcher result keys for Google Pay and 3DS, an optional Google Pay transaction attempt ID and a Compose-compatible SEPA launcher constructor. These changes affect callback routing and troubleshooting, not PayPal or Venmo vaulting. [[source-github-braintree-android]] [[changelog-github-braintree-android]] [[braintree-android-sdk]]

`braintree-android@5.33.0` adds a Compose CardFields form and controller for card tokenization using the existing nonce/server model. Applications own the submit button, validity gating and duplicate-submit handling. Card fields including CVV use saveable state; masking and restoration code do not prove secure storage or field clearing. This is not Drop-in, 3DS or new wallet functionality. Older Android history remains preserved. [[source-github-braintree-android]] [[changelog-github-braintree-android]] [[braintree-android-sdk]]

`braintree-android@5.32.0` adds checkout/session campaign ID inputs, beta Shopper Insights GraphQL-error propagation and optional recommendation expiry, a vaulted Venmo commonId fallback and a Compose-compatible Google Pay launcher constructor. Campaign inputs do not prove offer eligibility; expiry is not automatically enforced, and payerInfo can overwrite the Venmo ID fallback. Deep-link guidance is documentation-only. Earlier history and the Browser Switch discrepancy remain preserved. [[source-github-braintree-android]] [[changelog-github-braintree-android]] [[braintree-android-sdk]]

`braintree-android@5.31.0` automatically sends device model and available/total memory with PayPal Checkout/Vault authorization when app switch passes its existing checks and an app-link return URL exists. This does not guarantee server app-switch selection. Release notes report Browser Switch 3.6.0, while the retained dependency document still lists 3.5.1; resolved version remains unverified. See [[source-github-braintree-android]] and [[braintree-android-sdk]]. The 5.30.0 baseline below remains historical evidence.

`braintree-android@5.30.0` provides modular native clients for cards, PayPal, Venmo, Google Pay, local payments, SEPA, 3D Secure, fraud data, and payment-method presentation. Redirect-capable methods use a request/launcher/result pattern with app-link or deep-link return handling before nonce tokenization.

PayPal and Venmo are separate Braintree modules. Venmo can launch the Venmo app or a mobile browser and supports conditional multi-use vaulting with a customer-scoped client token. This is distinct from the standalone `paypal/paypal-android` SDK, whose retained `2.3.0` source does not establish a native Venmo path.

## Android Drop-in Surface

The v6 Drop-in UI is **Deprecated**. SDK updates ended October 1, 2026. Processing is supported for one year; on October 1, 2027 assistance ends and processing may be suspended at any time. Migrate to the modular Android SDK before then. The December 11 README at `default-branch@279ec67` changes no payment code or dependencies. [[source-github-braintree-android-drop-in]] [[changelog-github-braintree-android-drop-in]]

> [!warning] Contradiction
> The October dates now agree with the [[source-braintree-docs-guides-drop-in-overview-android-v5|Drop-in overview]]. The September schedule and Inactive label below are historical. The October 20 tooling commit still postdates deprecation; it does not imply renewed maintenance of the released SDK.

### Earlier Android Drop-in evidence

The later `default-branch@55fc0bd` (2026-10-20; ingested 2026-10-29) changes only two Gradle files: Dokka/doc-tool dependencies, old publishing classpath entries and test-only JUnit. Payment implementation, Braintree 4.50.0 pin, API floors, 6.17.1-SNAPSHOT metadata and README lifecycle notice remain unchanged. This post-deprecation tooling maintenance does not establish a new stable release, renewed support or a tested payment change. The earlier lifecycle and release records below remain preserved. [[source-github-braintree-android-drop-in]] [[changelog-github-braintree-android-drop-in]]

The later repository ref `default-branch@72c0586` (2026-04-23; ingested 2026-10-20) adds README notices scheduling deprecation for 2026-09-01, no further updates, and unsupported status for 2027-09-01, after which processing may be suspended. It recommends the independently versioned modular SDK. Its stale Inactive wording does not extend those dates. The certificate warning changes to March 30, 2026 for Drop-in 5.4.2 through 6.15.0, directing upgrades to 6.16.0+. HEAD's `6.17.1-SNAPSHOT` is development metadata, not a stable release or new payment implementation. The original baseline below and its 4.50.0 dependency boundary remain preserved. [[source-github-braintree-android-drop-in]] [[changelog-github-braintree-android-drop-in]] [[braintree-android-sdk]]

`drop-in@6.17.0` provides a prebuilt Android payment-selection experience for cards, PayPal, Venmo, Google Pay, saved methods, vault management, card 3D Secure, and device-data collection. It requires Android API 21+ and pins Braintree Android `4.50.0`, so behavior from the independently retained `braintree-android@5.30.0` modular SDK cannot be attributed to it.

Most selections return a nonce for server processing. PayPal defaults to a vault request, Venmo defaults to single use, and Venmo visibility requires remote enablement plus an available Venmo app switch at this baseline. Customer-scoped client tokens enable saved-method retrieval and deletion.

## iOS SDK Surface

`braintree-ios@7.14.0` adds the SwiftUI `PayPalPayLaterButton` to BraintreeUIComponents. Use separate checkout request objects for standard PayPal and Pay Later because the new button changes the supplied object on initialization. The result is a nonce for server processing, not a charge or automatic vault. CocoaPods support ends with 7.13.1; prefer Swift Package Manager for 7.14.0. [[source-github-braintree-ios]] [[changelog-github-braintree-ios]] [[braintree-ios-sdk]]

`braintree-ios@7.13.1` releases the GraphQL header correction first reviewed at `9cfa623`. The notes specify uppercase BIN flags and two-letter card issuance and Venmo address countries. Handle the parser's mixed-case `"Unknown"` fallback as well. PayPal and Venmo vaulting are unchanged. [[source-github-braintree-ios]] [[changelog-github-braintree-ios]] [[braintree-ios-sdk]]

The separately ingested unreleased `default-branch@9cfa623` (2026-10-30) corrects the GraphQL version header to `2024-08-23`. Upstream notes announce uppercase BIN flags and two-letter card/Venmo address country codes, but unchanged parsing still defaults missing BIN flags to `"Unknown"` and does not normalize country strings. Review case/country assumptions; gateway behavior was not executed. At the time of that branch ingest, the latest ingested package was `braintree-ios@7.13.0`. [[source-github-braintree-ios]] [[changelog-github-braintree-ios]] [[braintree-ios-sdk]]

`braintree-ios@7.12.0` announces Xcode 27/iOS 27 support and upgrades the PayPalMessages dependency to 2.0.0; its declared minimum remains iOS 16. Those are release/dependency statements, not local build or messaging eligibility proof. See [[source-github-braintree-ios]].

`braintree-ios@7.13.0` lowers its declared minimum to iOS 15 and adds finite background-task handling around PayPal return tokenization. Cancellation maps to returnBackgroundTaskExpired without independently proving OS expiry. Apple Pay recurring metadata in the demo remains iOS 16+. Older deployment requirements remain version-qualified history; see [[source-github-braintree-ios]] and [[changelog-github-braintree-ios]].

`braintree-ios@7.11.0` moves the risk dependency to remote PayPalRisk 5.6.0 after an upstream-reported signing-certificate revocation. Carthage consumers need dynamic-framework embedding; binary validation was not performed. See [[source-github-braintree-ios]].

The `braintree-ios@7.10.0` delta adds optional campaign context to PayPal Checkout and beta Shopper Insights, exposes optional recommendation expiry, and fixes vaulted Venmo externalID parsing. The retained 7.9.0 baseline below remains historical. See [[source-github-braintree-ios]] and [[changelog-github-braintree-ios]].

`braintree-ios@7.9.0` provides modular native clients for cards, PayPal, Venmo, Apple Pay, local payments, SEPA, 3D Secure, fraud data, Shopper Insights, messaging, and payment UI. It requires iOS 16+, Xcode 16.2+, and Swift 5.10+.

PayPal supports separate checkout and vault requests, including billing-agreement consent and recurring metadata. Venmo is a separate native Braintree module using universal-link app switch with browser fallback and conditional multi-use vaulting. Apple Pay support creates and tokenizes a native payment request; the demo's recurring sheet does not by itself establish later merchant charges.

## iOS Drop-in Surface

The v9 Drop-in UI is **Deprecated**. Updates ended October 1, 2026. Braintree supports processing for one year; on October 1, 2027 assistance ends and processing may be suspended at any time. Migrate to the modular iOS SDK before then. [[source-github-braintree-ios-drop-in]] [[changelog-github-braintree-ios-drop-in]]

> [!warning] Contradiction
> The README at `ae66bc6` (2026-04-23, ingested 2026-10-27) listed September 1 in both years and labeled v9 Inactive. The December 11 README at `42749c1` now agrees with the [[source-braintree-drop-in-setup-and-integration-ios-v7|website guide]] on the October dates. Its Feedback section still says active development, contrary to the dated notice. This documentation change leaves `9.14.0` intact.

`BraintreeDropIn@9.14.0` provides a prebuilt UIKit payment-selection experience for cards, PayPal, Venmo, Apple Pay, saved methods, vault management, and card 3D Secure. It supports iOS 12+ and requires `braintree_ios` 5.27.0, so behavior from the independently retained `braintree-ios@7.9.0` modular SDK cannot be attributed to it.

Most selections return a nonce for server processing. Apple Pay selection returns only a method type and requires the merchant to present and tokenize the Apple Pay sheet separately. Venmo visibility additionally requires remote enablement and an installed Venmo app at this baseline.

## iOS PopupBridge Surface

`PopupBridge@3.1.0` adapts PayPal or Braintree web checkout running inside `WKWebView`: JavaScript requests a popup, native code opens `ASWebAuthenticationSession`, and the validated return URL is delivered to the page. It requires iOS 16+, Xcode 16.2+, and Swift 5.10+.

Exact release `3.1.0` adds a merchant return-scheme initializer for Venmo app switch. The bridge reports whether Venmo is installed and can advertise the merchant scheme to Braintree Web, but it does not enable Venmo, create a payment session, tokenize a payment, or process a transaction. Its README lists PayPal SDK v5 as supported and v6 or later as unsupported.

The retained podspec, privacy manifest, and PayPal data-collector guide conflict with the exact runtime: the podspec names the replaced browser controller, the privacy manifest has blank declarations despite analytics metadata transmission, and the guide uses delegate callbacks removed in v2. See [[source-github-popup-bridge-ios]] for the exact boundaries.

## Android PopupBridge Surface

`popup-bridge@5.3.0` adapts a web checkout running inside an Android WebView by exposing a JavaScript interface, opening popup URLs through Braintree Browser Switch, persisting the pending request, and returning deep-link data to the page. The exact build requires Android API 23+, targets API 37, and uses Browser Switch `3.5.1`.

The host activity owns the deep link, must use `PopupBridgeWebViewClient`, and must forward return intents through `handleReturnToApp()`. Venmo installation state is injected after page load. As on iOS, this is transport evidence rather than payment-session, tokenization, merchant-enablement, or processing evidence.

The retained Android README and migration guides conflict with the exact runtime on minimum SDK, lifecycle handling, version status, and data-collector APIs. See [[source-github-popup-bridge-android]] for the exact `5.3.0` behavior.

## Mobile SDK Developer Tooling

`braintree/mobile-sdk-tooling` at `default-branch@a3b0ffe` provides a shared GitHub Actions review digest for configured Braintree mobile SDK repositories. It authenticates with a GitHub App, reduces each reviewer's full history to the latest decisive state, applies CODEOWNER-aware approval counting and inner-source routing, and posts qualifying pull requests to Slack.

This is engineering-operations evidence only. It does not establish SDK implementation behavior, release readiness, merchant eligibility, or payment processing. Its current limitations include a 100-open-pull-request cap per repository, manual daylight-saving cron maintenance, individual-only CODEOWNER extraction, and Ubuntu/GNU shell assumptions.

The `default-branch@42661bf` update replaces the per-repository and inner-source Slack groups with three review-stage buckets sorted oldest first. The stale-activity threshold and Tuesday/Thursday restriction are gone, but the inner-source tech-lead gate remains. PRs with at least two counted approvals and a non-`CLEAN` state do not appear, so the digest is not a release gate. See [[source-github-mobile-sdk-tooling]] and [[changelog-github-mobile-sdk-tooling]].

## Web SDK Release Automation

`braintree/web-sdk-github-actions` at `default-branch@e9c8ae9` retains CI, version/changelog preparation, branch/PR creation, publication, release-note and cleanup wiring. It is engineering tooling, not a payment SDK. README full-pipeline claims exceed the retained implementation; change detection has a confirmed shell syntax error, and dry-release jobs do not transfer the bumped artifact. Older pinned actions and excluded generated bundles remain unverified. See [[source-github-web-sdk-github-actions]], [[changelog-github-web-sdk-github-actions]] and [[braintree-sdk-release-automation]].

## Versioned Implementation Knowledge

The retained history begins with `braintree-web@3.143.0`; the preceding checkpoint is `3.147.0` at exact SHA `f3357c49c7b71f079d031c3ddf89cdfe444f6511`. Version 3.144.0 added non-v6 PayPal View/Edit Funding Instrument, expanded PayPal Checkout v6 session options, and prevented failed incognito detection from aborting Venmo creation. Version 3.145.0 fixes v6 checkout-with-vault tokenization, adds ECD-gated Venmo desktop address requests and QR rescan UI, and improves client loading and popup recovery. Version 3.146.0 adds v6 View/Edit Saved Payment with a preferred vaulted-token client context, presentation-option forwarding, and Hosted Fields/frame-message hardening. Version 3.147.0 adds awaited app-switch return helpers for payment/billing-agreement wrappers, shared locale normalization/update handling, and BIN-length validation hardening. Initialization failures can remain cached on a return wrapper; locale state is cached before success despite the implementation comment. These are not a new saved-payment-edit or returning-buyer introduction. The supplemental sandbox helper is not production credential-handling guidance. Recovery analytics and approval do not prove payment success; delegated SDK and gateway behavior remain outside the retained implementation evidence. See [[source-github-braintree-web]] and [[changelog-github-braintree-web]].

Latest ingested stable Braintree Web release: `braintree-web@3.148.0`, SHA `0b989560481a1274a8fda27e426f6297d3bde552`, delta ingested 2026-11-06. Adds v6 frame-service cleanup and conditional shopper-session metadata forwarding, fixes the exact trailing `?customer_id=` fingerprint shim for Instant Verification, and pins `credit-card-type@10.3.1`. Shared SDK identity/load-order and existing-instance branches limit metadata forwarding; it is not buyer authentication or payment confirmation. All earlier history and source_count 797 remain preserved. [[source-github-braintree-web]] [[changelog-github-braintree-web]]

Separate Braintree Web preview: `braintree-web@4.0.0-alpha.0`, SHA `9672fcf9dcd6100b74ca863e8691bb7bfc019dc6`, published 2026-09-14 and ingested 2027-01-01 with the same-commit migration guide. It requires Promise-based completions, explicit Venmo usage and 3DS2, and changes PayPal v5 checkout defaults. PayPal v6 still uses approval callbacks and tokenization; do not assume later v3 App Switch return helpers or treat the stories as proof of server vaulting. The alpha is not recommended for production and does not advance the stable track. See [[braintree-web-sdk]], [[paypal-braintree-integration]], [[source-github-braintree-web]] and [[changelog-github-braintree-web]].

Repository evidence is not current enablement guidance. PayPal, Venmo, and Fastlane modules have configuration or delegated-runtime boundaries, and legacy source modules should not be treated as recommendations for new integrations.

## Knowledge Status

- Ingested website-document sources: 185 (Braintree C01–C23; raw snapshots collected 2026-09-16)
- Ingested cumulative GitHub repository sources: 17
- Ingested package releases: 15
- Latest retained GraphQL API ref: `default-branch@eb3aaef` at `eb3aaef7bb37e8cc60ba99818e8b468111282d56` (delta from `9f76e60`, ingested 2026-12-28)
- Original GraphQL API baseline: `default-branch@3a89f42` at `3a89f427466a0a978dbfcfd953913f4e76c3264a`
- Latest ingested Braintree Node release: `braintree@3.41.1` at `5a28ddb21445e36e4b5dc5bae8d6115a23553d37` (ingested 2026-12-26)
- Previous Braintree Node release: `braintree@3.41.0` at `5d24276b0a8345735c657c45af13b93af40e945d` (ingested 2026-10-30; all earlier history preserved)
- Latest ingested Braintree PHP release: `braintree_php@6.40.1` at `5b201c452ece50dc96c2125f76843a5a76ef6022` (ingested 2026-12-26)
- Previous Braintree PHP release: `braintree_php@6.40.0` at `b116668cb1c66b10aceb71e7753a49fbf4e44fd6` (ingested 2026-10-29; all earlier history preserved)
- Latest retained Braintree Ruby release: `braintree@4.42.0` at `647f4bb8a45a869cb4d664077d28287881d299b1`; all 4.40.0/4.41.0 history preserved
- Latest retained Braintree Web release: `braintree-web@3.147.0` at `f3357c49c7b71f079d031c3ddf89cdfe444f6511`
- Latest retained card-brand detector release: `credit-card-type@10.3.1` at `b1ca7027bcba9377382abaf7db8d6902c8842ec1` (ingested 2026-11-07; 10.3.0 baseline and notes revision preserved)
- Latest retained UUID utility release: `@braintree/uuid@2.0.0` at `d134a2ca93d12705a76ff036baeba568016f9b13`
- Latest retained input formatter ref: `default-branch@8dcc6ea` at `8dcc6ea9e6cea44eef2b02fbc3f7569a602fa089` (`package.json` 4.2.0)
- Latest retained Drop-in release: `braintree-web-drop-in@1.47.0` at `ec1c7c533c2e878545f2b25505c56b7e22dc1c17`
- Latest ingested Android release: `braintree-android@5.35.0` at `66a1d74238a5ab4b565b441e513ef9ba16bf38c7` (ingested 2026-12-26)
- Previous Android release: `braintree-android@5.34.0` at `19dfe5726610a0366ae1a2ef1051f6700da61236` (ingested 2026-12-26)
- Previous Android release: `braintree-android@5.33.0` at `04b82bbb1cb49e3a5ad44bac920704ba03c99317`
- Latest retained Android Drop-in release: `drop-in@6.17.0` at `da8a702bb37e3a4567e5ba4dd8cbc2257acc37c7`
- Latest ingested Android Drop-in documentation ref: `default-branch@279ec67` at `279ec67375916b70444f2581c737b735c59f87eb` (2026-12-28); not a new package release
- Previous Android Drop-in build ref: `default-branch@55fc0bd` at `55fc0bd3a43299af800a5d94a71f8c9853069818` (2026-10-29); tooling-only delta, not a new package release; earlier 72c0586 history preserved
- Latest ingested iOS release: `braintree-ios@7.14.0` at `5833ee87e01a383b41f919da3f2c96b04f682b89` (ingested 2026-12-27)
- Previous iOS release: `braintree-ios@7.13.1` at `ce6eb663d73baab33ade510cb166937fd35e7c26` (ingested 2026-12-27)
- Earlier iOS release: `braintree-ios@7.13.0` at `020dfb7a7803ec3ce8b2df2a0f71e386a4bf84e3`
- Latest retained iOS Drop-in release: `BraintreeDropIn@9.14.0` at `d951d104ac960188824bda191be2f57c57351a31`
- Latest ingested iOS Drop-in documentation ref: `default-branch@42749c1` at `42749c18804ffb4cc1dd09f9ea838607582d67ed` (2026-12-28); not a new package release
- Previous iOS Drop-in documentation ref: `default-branch@ae66bc6` at `ae66bc646250711940d72834caab3c377d485879` (2026-10-27)
- Latest retained iOS PopupBridge release: `PopupBridge@3.1.0` at `00256b4b8c58367287fe35a442a33cd7c010a94f`
- Latest retained Android PopupBridge release: `popup-bridge@5.3.0` at `f30654168b997ea1dd95ebc61901582ae00bebb0`
- Latest retained mobile SDK tooling ref: `default-branch@a3b0ffe` at `a3b0ffe7931cde179f8b0dfdd5162979adf81683`
- Latest retained web SDK automation ref: `default-branch@e9c8ae9` at `e9c8ae99ae5365f91f8e5372ae2d9d2dc7a427e0`

## Sources

- [[source-github-web-sdk-github-actions]] - web SDK release-automation contracts and caveats
- [[changelog-github-web-sdk-github-actions]] - commit-qualified automation history
- [[source-github-graphql-api]] - commit-qualified GraphQL API contract
- [[changelog-github-graphql-api]] - GraphQL schema history
- [[source-github-braintree-node]] - cumulative Node.js server SDK implementation baseline
- [[changelog-github-braintree-node]] - package-qualified Node.js release ledger
- [[source-github-braintree-php]] - cumulative PHP server SDK implementation baseline
- [[changelog-github-braintree-php]] - package-qualified PHP release ledger
- [[source-github-braintree-ruby]] - cumulative Ruby server SDK implementation baseline
- [[changelog-github-braintree-ruby]] - package-qualified Ruby release ledger
- [[source-github-braintree-web]] — cumulative Braintree Web implementation baseline
- [[changelog-github-braintree-web]] — package-qualified release ledger
- [[source-github-credit-card-type]] - cumulative card-brand detection implementation baseline
- [[changelog-github-credit-card-type]] - package-qualified card-brand detector release ledger
- [[source-github-uuid]] - cumulative secure UUID generation baseline
- [[changelog-github-uuid]] - package-qualified UUID utility release ledger
- [[source-github-restricted-input]] - cumulative browser input-formatting implementation baseline
- [[changelog-github-restricted-input]] - commit-qualified formatter and package-history ledger
- [[source-github-braintree-web-drop-in]] - cumulative Drop-in implementation baseline
- [[changelog-github-braintree-web-drop-in]] - package-qualified Drop-in release ledger
- [[source-github-braintree-android]] - cumulative native Android implementation baseline
- [[changelog-github-braintree-android]] - package-qualified Android release ledger
- [[source-github-braintree-android-drop-in]] - 6.17.0 implementation, earlier tooling and 279ec67 correction to the October lifecycle dates
- [[changelog-github-braintree-android-drop-in]] - package-qualified Android Drop-in release ledger
- [[source-github-braintree-ios]] - cumulative native iOS implementation baseline
- [[changelog-github-braintree-ios]] - package-qualified iOS release ledger
- [[source-github-braintree-ios-drop-in]] - 9.14.0 implementation, ae66bc6 notice and 42749c1 correction to the October lifecycle dates
- [[changelog-github-braintree-ios-drop-in]] - package-qualified iOS Drop-in release and documentation-ref ledger
- [[source-github-popup-bridge-ios]] - cumulative iOS WebView popup transport baseline
- [[changelog-github-popup-bridge-ios]] - package-qualified iOS PopupBridge release ledger
- [[source-github-popup-bridge-android]] - cumulative Android WebView popup transport baseline
- [[changelog-github-popup-bridge-android]] - package-qualified Android PopupBridge release ledger
- [[source-github-mobile-sdk-tooling]] - cumulative mobile SDK review automation through `default-branch@42661bf`
- [[changelog-github-mobile-sdk-tooling]] - commit-qualified mobile SDK tooling history

## Related

- [[braintree-sdk-release-automation]] - release preparation, publication and evidence boundaries
- [[braintree-fraud-tools]] - Basic velocity and AVS/CVV controls
- [[braintree-3d-secure]] - cardholder authentication and conditional liability shift
- [[braintree-fraud-protection]] - named Fraud Protection risk decisions
- [[braintree-fraud-protection-advanced]] - Advanced review and risk-decision route
- [[braintree-kount-custom]] - Kount decision handoff and finality
- [[braintree-chargeback-protection]] - conditional protection-tool and eligibility route
- [[braintree-effortless-chargeback-protection]] - Effortless evidence and fee boundaries
- [[braintree-webhooks]] — website-document notification entry
- [[braintree-control-panel]] — website-document administration entry
- [[braintree-index]] — Braintree catalog and operations links
- [[braintree-log]] — collection and ingest history
- [[braintree-web-sdk]] — browser SDK concept
- [[card-brand-detection]] - generic brand inference, ambiguity, UI metadata, and validation boundary
- [[payment-input-formatting]] - generic pattern, browser-event, paste, caret, and validation boundaries
- [[braintree-server-sdk]] - shared server integration boundary and package-qualified evidence rules
- [[braintree-web-drop-in]] - prebuilt checkout UI and migration boundary
- [[braintree-android-sdk]] - native Android request, launcher, nonce, PayPal, and Venmo model
- [[braintree-ios-sdk]] - native iOS nonce, PayPal, Venmo, Apple Pay, and migration model
- [[braintree-popup-bridge]] - WebView popup transport and payment-processing boundary
- [[paypal-braintree-integration]] — Braintree PayPal v6 processing boundary
