---
title: "Adyen iOS SDK"
type: concept
category: technology
tags: [adyen, ios, swift, mobile, sdk, drop-in, components, apple-pay, 3d-secure]
---

## Adyen iOS SDK

Adyen iOS is a modular native checkout SDK. Its two primary integration choices are Drop-in, which presents the available payment methods as an all-in-one checkout surface, and individual Components, which let the merchant own the surrounding payment flow and UI.

## iOS 5.28.0 vs Android 5.23.0

Both releases shipped on 2026-12-16. When the server returns a disclaimer in a payment method's `configuration`, Drop-in displays it below the method in the list. A custom chooser must render it itself. Following the link is separate from choosing the method; it does not record consent or submit payment.

| Integration decision | iOS 5.28.0 | Android 5.23.0 |
| --- | --- | --- |
| Read the response | Decode `PaymentMethods`, then read `paymentMethod.disclaimer`: `message`, `linkText` and `link`. Decoding a single concrete model can miss the shared configuration. | Read `paymentMethod.configuration`: `disclaimerMessage`, `disclaimerLinkText` and `disclaimerLink`. |
| Stored methods | Stored models can carry the data, but Drop-in explicitly suppresses the message on stored rows. | The regular row mapper builds the disclaimer. The stored row mapper does not. |
| Appearance and navigation | Reuse `DropInComponent.Style.listComponent.listItem`: subtitle styling for text and title color for the link. A tap opens `SFSafariViewController`. | Use `AdyenCheckout.DropIn.PaymentMethodDisclaimer`. A tap launches a Custom Tab. |
| Accessibility | VoiceOver gets the row label plus the message and a separate named link action. Dynamic Type fonts rescale. The labeled save switch, billing header and card logo changes came in `5.27.0`. | A named link action is rebound on row reuse. `5.23.0` also restores Tab access to switches, marks the billing title as a heading and excludes the logo list from TalkBack traversal. |
| Native 3DS2 | Still `2.4.4`. The release script checks version consistency after removing CocoaPods. | Still `2.2.28`. For native 3DS2 release builds Adyen advises AGP `9.4.1+` or an explicit R8 `9.4.18+` pin in `android/settings.gradle`. This is Android-only build guidance. |
| Upgrade risk | `5.27.0` was the last CocoaPods release. Switch package manager and check module imports. | The parameterized `Configuration` constructor and `copy` changed from six to nine strings. Rebuild affected precompiled callers; the no-argument constructor remains. |

**Custom chooser example:** for `Read %{linkText}` and label `terms`, render `Read terms`. Both native implementations replace only the first placeholder. Link only the inserted label, and only for an HTTP(S) URL with a host. A missing or invalid URL leaves plain text. A blank label removes the placeholder; hide a blank result. A message without a placeholder stays plain. Do not copy the override rules from [[adyen-web-disclaimers]].

**Check the actual iOS screen.** With `allowPreselectedPaymentView` (default on), the shopper can see a saved method first. With `allowsSkippingPaymentList` (default off), one presentable regular component and no stored or paid components can bypass the list. Neither path guarantees a list-row notice is visible. Test both paths as well as the regular chooser.

See [[source-github-adyen-ios]], [[changelog-github-adyen-ios]], [[source-github-adyen-android]] and [[changelog-github-adyen-android]] for the separate release histories. These are source findings, not device or payment tests.

## Upgrading to iOS 5.28.0

- Remove the Adyen checkout pods. With Swift Package Manager, the previous default `Adyen` pod maps to `AdyenDropIn` and `AdyenSession`. Select and import individual products as needed, including `AdyenCardScanner` for scanning. Carthage remains an alternative.
- Apple Pay now maps `PKPaymentNetwork.chinaUnionPay` to Adyen's `cup` when filtering device networks by the returned brands. This fixes a mismatch, not account enablement or card availability. The payment and finalization flow below still applies.
- Verify the native versions resolved by wrappers. [[adyen-react-native-sdk]] documents `@adyen/react-native@2.14.0` with iOS `5.27.0` and Android `5.22.0`, both before these changes.

## Retained baseline and updates

The first retained baseline is `adyen-ios@5.25.1` at exact SHA `5f6779b31299e3067de3a5279a816f3b8d2fbdf3`. The retained README marks 5.x active and lists iOS 12, Xcode 15, and Swift 5.7 as minimum requirements. It supports Swift Package Manager, CocoaPods, and Carthage.

This is version-qualified repository evidence, not current merchant eligibility guidance. The payment methods returned by the merchant backend, account configuration, shopper context, region, and transaction determine what can actually be offered.

The 2026-10-15 ingest added `adyen-ios@5.26.0` at `da347498d07b843e5af3f9eb871376514ffdf38c`. The next full ingests cover `5.27.0` (2026-11-07) and `5.28.0` (2026-12-27). See [[source-github-adyen-ios]] for each implementation and [[changelog-github-adyen-ios]] for the release history.

> [!warning] Contradiction
> The `5.26.0` release notes identify this as the last CocoaPods release and announce SPM/Carthage-only distribution afterward, while the same-tag README still advertises CocoaPods installation and the podspec remains present. This is a distribution-policy announcement, not evidence that `5.26.0` cannot be installed with CocoaPods. The discrepancy is also recorded in [[source-github-adyen-ios]].

### `5.26.0` notes correction collected 2026-11-07

The warning above records the original release notes captured on 2026-10-14, not the latest wording. A same-SHA notes revision collected and delta-ingested on 2026-11-07 removes the CocoaPods final-release notice from `5.26.0` and leaves the iPhone Duo and implementation highlights unchanged. Both captures remain preserved in [[source-github-adyen-ios]] and [[changelog-github-adyen-ios]]. This is a documentation correction, not an SDK upgrade, dependency change or verified CocoaPods installation result. Do not continue presenting `5.26.0` as the cutoff based on the superseded capture alone.

## `5.27.0` accessibility and distribution update

Earlier implementation: `adyen-ios@5.27.0`, SHA `15167f660094853d204dc6cd25a068eddf1bc2b2` (released 2026-10-30, full additive ingest 2026-11-07 with focused reading). Earlier `5.25.1`, `5.26.0` and both dated distribution-note captures remain preserved.

- The storage toggle exposes one labeled native UISwitch rather than switching accessibility ownership between the wrapper and switch. This does not create server tokens or change merchant consent responsibilities.
- Expiry and CVC fields retain expected input-format text through editing, validation and reset. Shared label construction combines title, format and the currently shown validation error; the new accessibilityInputFormat property belongs to an AdyenInternal SPI type, not an advertised merchant checkout API. Expiry initialization also retains supplied localization parameters.
- Card-logo images get labels/image traits; their collection disables selection and, on iOS 15+, focus. Address/toolbar titles become accessibility headers; cancel-button labeling covers custom-image styles. This does not establish removal of card-network choice elsewhere.
- Source-derived findings beyond the release highlights: SubmitButton accessibility activation checks enabled/interaction state before dispatching touchUpInside; scanner overlay constraints are set up once, with width clamped at zero and the retained width constraint updated before layout.

The `5.27.0` release note now carries the final-CocoaPods-release notice removed from the revised `5.26.0` notes. Its README still documents CocoaPods and the podspec declares `5.27.0`; record the future-distribution announcement without claiming this final version cannot be installed. README requirements stay iOS 12, Xcode 15 and Swift 5.7, with no retained dependency-pin change. Independent React Native/delegated SDK histories are not automatically advanced by this native update.

Merchant checks: VoiceOver toggle activation/labeling, expiry/CVC guidance before/after errors, headers/cancel controls, disabled/loading submit behavior and scanner resizing; plan package-manager upgrades using version-qualified distribution guidance. No Xcode build, package installation, device/VoiceOver, compliance or payment test was performed. Exact files and release history: [[source-github-adyen-ios]] and [[changelog-github-adyen-ios]].

## Integration and server boundary

Every payment Component uses an `AdyenContext` containing the client key, environment, optional payment context, and analytics configuration. A client key identifies the web service user but does not replace server credentials.

`AdyenSession` can initialize from a server-created Session and internally perform `/payments`, `/payment/details`, partial-payment, and stored-method operations. Its delegate reports completion, failure, and external-app transitions. A merchant can optionally take over the payments or additional-details step through handler protocols.

In the advanced flow, the merchant implements the payment-method, `/payments`, `/payments/details`, order, balance, and stored-method calls and passes resulting actions back to Drop-in or an action Component. The demo explicitly recommends a merchant backend and limits direct API-key use to testing.

## Module architecture

| Module | Responsibility |
| --- | --- |
| `AdyenDropIn` | Payment-method list, stored methods, selection, partial-payment reload, and action delegation |
| `AdyenSession` | Session setup and client orchestration of payments, details, orders, and stored methods |
| `AdyenCard` | Card and stored-card forms, BIN lookup, co-badged choice, installments, and card scanning integration |
| `AdyenComponents` | Apple Pay, bank debit, bank redirect, wallet, issuer-list, UPI, PayTo, and other payment Components |
| `AdyenActions` | Redirect, 3DS2, SDK, await, voucher, QR-code, and document follow-up actions |
| `AdyenEncryption` | Client-side card and bank-detail encryption using an Adyen-provided public key |
| Optional modules | Cash App Pay, Twint, WeChat Pay, SwiftUI helpers, card scanning, and delegated authentication |

Several optional paths delegate runtime behavior to separately versioned dependencies, including Adyen 3DS2, authentication, networking, WeChat Pay, Cash App Pay, and the bundled Twint SDK. Their presence in the package does not make this snapshot evidence for the complete delegated implementation. The exact `Adyen3DS2@2.4.4` runtime is independently documented in [[adyen-3ds2-ios-sdk]], while `AdyenWeChatPayInternal@2.2.0` packaging and Tencent public-header evidence belong to [[adyen-wechatpay-ios-wrapper]].

## Cards, storage, and partial payments

The Card Component supports card-brand detection, BIN lookup, holder name, billing address, storage consent, installments, country-specific fields, stored-card security code, and co-badged card choice. It filters several US debit brands from display while retaining them as supported implementation detail.

Card fields and ACH bank details are encrypted with a fetched public key before submission. The resulting `PaymentComponentData` carries payment-method details, amount, optional order, storage choice, installments, browser information when needed, and SDK analytics data. It is still input for the merchant or Session payment call, not proof that a transaction has succeeded.

Drop-in can display and remove stored methods when the corresponding delegate allows it. Partial-payment support checks a balance, creates an order, reloads payment methods against the remaining amount, and can cancel the order.

## Apple Pay and external apps

`ApplePayComponent` wraps `PKPaymentAuthorizationViewController`, validates device and network support, and submits the authorized Apple Pay token as payment details. After receiving the payment response, the integration must call `finalizeIfNeeded` for both success and failure so the Apple Pay sheet receives its terminal status.

Cash App Pay can request one-time and on-file grants and requires a redirect URL. Twint uses its own SDK and callback scheme. WeChat Pay requires a real device, configured URL-query schemes, and its independently versioned SDK. These native handoffs require app-return handling and must not be inferred from the generic presence of a payment-method model alone.

## Actions, analytics, and privacy

`AdyenActionComponent` routes redirect, native redirect, 3DS2 fingerprint and challenge, delegated authentication, SDK, await, voucher, QR-code, and document actions to specialized Components. Redirects may use an in-app browser or external application and return additional details for the next payment-details call.

Analytics configuration can disable event analytics, but the initial analytics request remains part of the configured level. The privacy manifest declares product interaction for analytics plus user ID, contact, payment, name, email, phone, and address data for app functionality; it marks these categories as not linked and not used for tracking.

The SDK can identify native iOS, React Native, or Flutter wrappers for analytics. Release `5.25.1` fixes a component-form layout problem affecting cross-platform SDK integrations, but the release note does not identify a specific changed source file in this first baseline.

## Version-qualified changes in `5.26.0`

- **Apple Pay after a partial payment:** Drop-in's `PreApplePayComponent.order` now forwards reads and writes to its wrapped `ApplePayComponent`. The existing manager assigns the partial-payment order, and Apple Pay submission includes that order in `PaymentComponentData`. This fixes order propagation for the remaining-amount payment, not a new Apple Pay payment method or proof of successful authorization.
- **CVC value versus display:** Previously the formatter truncated only the formatted display while numeric sanitization could retain extra digits. It now caps the sanitized value as well: four digits for Amex, three for other or unknown brands. Single-character edits exceeding that limit are rejected; multi-character replacements pass to the formatter. The default standalone validator still accepts three to four digits; brand-bound validators enforce the selected brand's length.
- **Currency conversion:** `AmountFormatter` uses an uppercase currency-code lookup table maintained in the SDK, with system ICU/CLDR fallback for absent codes. Conversion APIs retain `localeIdentifier` for compatibility but no longer use it to choose decimal places; display localization remains. This is source-derived behavior, not a release-note claim or new currency-eligibility list.
- **Presentation:** Safe-area toolbar constraints, form content/frame layout guides, explicit margins and keyboard-frame settling address adaptive layouts. Taller keyboard frames publish immediately; shorter/hidden frames settle for 0.15 seconds. Default inactive text titles and separators use `#757575` in light mode and `#8E8E93` in dark mode, without changing custom overrides or the generic secondary-label/separator colors.
- **Demo app returns:** The SwiftUI demo handles a URL at scene connection and subsequent URL callbacks, forwarding it to `RedirectComponent` and conditionally Cash App Pay. The UIKit AppDelegate adds scene configuration; its new UIKit SceneDelegate is outside the retained capsule, so the full UIKit scene-return path is not established here.

Evidence and exact file links: [[source-github-adyen-ios]] and [[changelog-github-adyen-ios]]. No SDK build, device, accessibility, wallet or payment execution was performed.

## December 27, 2026 guide revisions

> [!warning] Contradiction
> **TWINT in iOS Drop-in.** The September guide required no TWINT-specific configuration in Sessions or Advanced. The December website guide requires `callbackAppScheme` for both flows. Pass only the scheme, excluding the host and path. The ordinary Sessions `/sessions` and Advanced `/payments` requests still need no extra TWINT parameters. This is an integration guide change. The SDK snapshot above has its own version scope. [[source-adyen-docs-payment-methods-twint-ios-drop-in]]

## Related

- [[source-adyen-docs-payment-methods-affirm-ios]] — iOS Affirm Drop-in/Redirect Component chooser (2026-09-15); child pages own flow-specific requirements.


- [[source-adyen-docs-payment-methods-bancontact-bancontact-mobile-ios]] — Bancontact mobile iOS Drop-in/Components chooser (2019-modified, 2026-09-15 capture); its base-guide label/URL mismatch is qualified in the source.


- [[source-adyen-docs-payment-methods-bancontact-bancontact-card-ios-drop-in]] — iOS Drop-in Bancontact card v5.0.0+ Sessions default and v4.x.x no-extra-config tabs, with issuer 3DS redirect (2026-09-15 capture).


- [[source-adyen-docs-payment-methods-affirm-ios-component]] — 2026-09-15 Affirm iOS Components Sessions/Advanced guide for request fields, native component setup and 28-day capture; source flags mixed Web examples and prerequisite links.


- [[source-adyen-docs-payment-methods-bacs-ios]] — 2026-09-15 BACS iOS chooser for Drop-in and BACSDirectDebitComponent child guides plus Sessions/Advanced base routes; method behavior remains in linked sources.


- [[source-adyen-docs-payment-methods-sepa-direct-debit-ios-component]] — SEPA Direct Debit iOS `SEPADirectDebitComponent` guide for existing Sessions/Advanced integrations; Advanced prerequisite/action links need source-qualified reading (2026-09-15 capture).


- [[source-adyen-docs-payment-methods-trustly-ios]] — 2026-09-15 Trustly iOS chooser for Drop-in and Redirect Component child guides plus Sessions base routes; overview-linked funds warning remains in source.


- [[source-adyen-docs-payment-methods-trustly-ios-component]] — 2026-09-15 Trustly iOS Redirect Component guide for v5 Sessions/Advanced and historical v4 setup, with TEST/live Customer Area gates and overview-linked funds warning.


- [[source-adyen-docs-payment-methods-twint-ios-drop-in]] — 2026-12-27 · The 2026-12-27 TWINT iOS Drop-in guide covers callback configuration and recurring payments for existing Sessions and Advanced integrations.


- [[source-adyen-docs-payment-methods-duitnow-ios]] — 2019-modified, 2026-09-15-captured DuitNow iOS chooser for Drop-in and Components child guides plus iOS Sessions main integration routes.


- [[source-adyen-docs-payment-methods-gopay-ios]] — 2026-09-15 GoPay iOS chooser for Drop-in or InstantPaymentComponent child guides and four Sessions/Advanced base routes; child pages own method behavior.


- [[source-adyen-docs-payment-methods-gopay-ios-drop-in]] — 2026-09-15 GoPay iOS Drop-in Sessions/Advanced add-on for request fields, redirect and settlement-gated recurring, with qualified cross-platform examples.


- [[source-adyen-docs-payment-methods-swish-ios]] — 2026-09-15 Swish iOS chooser linking Drop-in and InstantPaymentComponent child guides plus Sessions/Advanced main guides.


- [[source-adyen-docs-payment-methods-alipay-plus-ios-drop-in]] — 2026-12-27 · The 2026-12-27 Adyen Alipay+ iOS Drop-in guide covers Sessions and Advanced testing with the Adyen Payment Simulator after test Customer Area setup, while direct wallet testing uses a live penny payment.


- [[source-adyen-docs-payment-methods-momo-wallet-ios-drop-in]] — 2026-09-15 MoMo iOS Drop-in Sessions/Advanced guide for base setup, Advanced redirect handling, recurring-token fields and test/live prerequisites.


- [[source-adyen-docs-payment-methods-kakaopay-ios-component]] — 2026-09-15 iOS Components Sessions/Advanced KakaoPay guide for redirect prerequisites, recurring-token creation and TEST/LIVE wording boundaries.


- [[source-adyen-docs-payment-methods-paypay-ios-component]] — 2026-09-15 PayPay-specific iOS Components Sessions/Advanced guide for redirects, TEST simulator and LIVE app/IP conditions, with unresolved `None`/configuration and Advanced-link examples.


- [[source-adyen-docs-payment-methods-paypal-ios-drop-in]] — 2026-09-15 PayPal guide for existing iOS Drop-in, covering Sessions/Payments request context, webhook outcomes, recurring-account permissions and capture-dependent refunds.


- [[source-adyen-docs-online-payments-upgrade-your-integration-upgrade-to-ios-5-0-0]] — 2026-09-15 snapshot of Adyen's v4.10.1-or-earlier to iOS v5.0.0 online-checkout migration guide for callbacks, `AdyenContext`, Component/Drop-in settings, Apple Pay and card brand types; Checkout API v69 is recommended, while the iDEAL note is for later v5.9.0.


- [[source-github-adyen-ios]] - cumulative exact-SHA repository evidence
- [[changelog-github-adyen-ios]] - package-qualified release ledger
- [[adyen-3ds2-ios-sdk]] - independently versioned native 3DS2 runtime
- [[adyen-wechatpay-ios-wrapper]] - independently versioned Tencent SDK wrapper used by WeChat Pay
- [[source-github-adyen-web]] - independently versioned browser SDK
- [[adyen-react-native-sdk]] - independently versioned wrapper; check the native pins for the selected release
- [[co-badged-cards]] - cross-provider card-network choice
- [[adyen]] - company and knowledge-status page
