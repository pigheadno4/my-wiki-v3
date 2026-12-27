# B47 retrieval audit

All 45 route questions and 45 detail questions passed on the installed December refresh. Each of 15 independent sessions handled three assigned guides. No question needed a source repair or a repeat. The answers assess the documented scope of the named guide. They do not establish current runtime behavior.

Every path starts at [the wiki index](../../../../wiki/index.md) and follows [the Braintree index](../../../../wiki/braintree-index.md) through the listed reciprocal concept routes. For each guide, the coordinator checked the catalog entry, matched the requested object and SDK, searched sibling filenames and checked links to related raw evidence. Both captures were read in full to distinguish changes from retained statements. September line numbers appear where used. The input files preserve the exact route rows, filename matches and extra links. The sessions received those matches, source pages and evidence, so this measures assisted retrieval with fixed questions.

## Positions 1–3

[Route and search evidence](queries/q01-03/81b4a6fe6eb2/input.json) · [Audit responses](queries/q01-03/81b4a6fe6eb2/answer.json)

### 1. Braintree Forward API Tokenization Support

[braintree-payment-platform](../../../../wiki/concepts/braintree-payment-platform.md) → [source-braintree-extend-forward-api-tokenization-support](../../../../wiki/sources/braintree/source-braintree-extend-forward-api-tokenization-support.md)

**PASS**  Where can I find the December Braintree guide for Forward API Tokenization Support and which task or decision does it cover?

[[braintree-index]] or [[braintree-payment-platform]] → [[source-braintree-extend-forward-api-tokenization-support]]. The December 26 [Forward API Tokenization Support guide](https://developer.paypal.com/braintree/docs/guides/extend/forward-api/tokenization-support) explains which network tokens can be forwarded to third parties, how to select tokenization and which authorization restrictions apply.

**PASS**  Which card networks are listed for forwarding TPANs in September and December, and what limits production access?

September listed Discover and Mastercard. December adds Visa and American Express. Both captures restrict Discover to US-issued credit cards, PayPal and Venmo accounts, and Mastercard to EU/UK-issued credit cards and PayPal accounts. Both networks limit PayPal support to channel-initiated billing agreements. Mastercard excludes Venmo. For Visa and American Express, consult the Account Manager about regions, PayPal and Venmo support. American Express also requires the Vault customer's email or phone. Both captures require production Forward API eligibility, separate tokenization approval and linked PayPal credentials. Contact the Account Manager or Business Development about eligibility.

[tokenization-support-2026-12-26.md](../../../../raw/braintree/docs/guides/extend/forward-api/tokenization-support-2026-12-26.md#L1) lines 1, 2, 14, 17, 19, 24, 27, 31, 36, 38, 40, 43, 45, 53, 72, 75, 78, 81 · [tokenization-support-2026-09-16.md](../../../../raw/braintree/docs/guides/extend/forward-api/tokenization-support-2026-09-16.md#L17) lines 17, 19, 24, 26, 31, 33

### 2. Braintree Transaction Declines and Retry Guidance

[braintree-control-panel](../../../../wiki/concepts/braintree-control-panel.md) → [source-braintree-articles-control-panel-transactions-declines](../../../../wiki/sources/braintree/source-braintree-articles-control-panel-transactions-declines.md)

**PASS**  Where can I find the December Braintree guide for Transaction Declines and Retry Guidance and which task or decision does it cover?

[[braintree-index]] or [[braintree-control-panel]] → [[source-braintree-articles-control-panel-transactions-declines]]. The December 26 [Understanding Transaction Declines guide](https://developer.paypal.com/braintree/articles/control-panel/transactions/declines) helps merchants distinguish processor declines from gateway rejections, interpret authorization and settlement codes, and decide whether to retry under the applicable network guidance.

**PASS**  How does this guide describe decline 4027 and which invoice or account is affected?

December lists 4027, Duplicate Invoice ID, as a settlement decline following successful authorization. The submitted invoice number has already been used for that PayPal business account. Every transaction and billing agreement requires a unique Invoice ID. September's settlement table ends at 4026 and does not list 4027. The guide gives no 4027-specific retry instruction.

[declines-2026-12-26.md](../../../../raw/braintree/articles/control-panel/transactions/declines-2026-12-26.md#L1) lines 1, 2, 6, 18, 47, 54, 63, 65, 80, 100, 578, 580, 596 · [declines-2026-09-16.md](../../../../raw/braintree/articles/control-panel/transactions/declines-2026-09-16.md#L578) lines 578, 580, 595

### 3. Braintree Secure Remote Commerce

[braintree-payment-methods](../../../../wiki/concepts/braintree-payment-methods.md) → [source-braintree-payment-methods-secure-remote-commerce](../../../../wiki/sources/braintree/source-braintree-payment-methods-secure-remote-commerce.md)

**PASS**  Where can I find the December Braintree guide for Secure Remote Commerce and which task or decision does it cover?

[[braintree-index]] or [[braintree-payment-methods]] → [[source-braintree-payment-methods-secure-remote-commerce]]. The December 26 [Secure Remote Commerce guide](https://developer.paypal.com/braintree/articles/guides/payment-methods/secure-remote-commerce) explains Visa Click to Pay support status, the consequences of attempting transactions and the recommended alternative for accepting cards.

**PASS**  How does the December notice change the September support guidance and what alternative is recommended?

September already announced the January 20, 2026 support cutoff and warned of an unsupported-payment-method error and possible decline, yet also invited eligible merchants in listed locations using iOS v4 or JavaScript v3 to request limited-release access. December removes that conflicting invitation and setup guidance, confirming PayPal ended support on the same January 20 date. Every Visa Click to Pay transaction returns a `Payment method not supported` error and risks decline. December recommends JavaScript SDK v4 Hosted Fields for secure credit card acceptance with control over desktop and mobile checkout styling.

[secure-remote-commerce-2026-12-26.md](../../../../raw/braintree/articles/guides/payment-methods/secure-remote-commerce-2026-12-26.md#L1) lines 1, 2, 14, 17, 18, 20 · [secure-remote-commerce-2026-09-16.md](../../../../raw/braintree/articles/guides/payment-methods/secure-remote-commerce-2026-09-16.md#L15) lines 15, 23, 30, 33, 44, 46, 48, 90

## Positions 4–6

[Route and search evidence](queries/q04-06/565f0c5a9f85/input.json) · [Audit responses](queries/q04-06/565f0c5a9f85/answer.json)

### 4. Braintree Single Sign-On (SSO) Onboarding Guide

[braintree-control-panel](../../../../wiki/concepts/braintree-control-panel.md) → [source-braintree-articles-guides-single-sign-on-sso](../../../../wiki/sources/braintree/source-braintree-articles-guides-single-sign-on-sso.md)

**PASS**  Where can I find the December Braintree guide for Single Sign-On (SSO) Onboarding Guide and which task or decision does it cover?

Find [[source-braintree-articles-guides-single-sign-on-sso]] through [[braintree-index]] or [[braintree-control-panel]]. The December 26 [Single Sign-On (SSO) Onboarding Guide](https://developer.paypal.com/braintree/articles/guides/single-sign-on-sso) covers SAML 2.0 Control Panel onboarding, identity-provider configuration, MFA attribution, login testing, user conversion before SCIM onboarding and provider migration.

**PASS**  Where does the article now direct the merchant to submit an SSO request and how did the directions change?

September 16 directed merchants to their CSM/TAM or Braintree support for initial setup. December 26 directs them through [Braintree support](https://developer.paypal.com/braintree/help), removing the CSM/TAM alternative from that step. Supply the merchant public ID, all login email domains, IdP X.509 signing certificate and SSO HTTP POST-binding URL. Okta users obtain the latter two during setup. Braintree returns a callback URL and may provide a separate issuer/audience value. December still permits a CSM to open a migration ticket. The revised wording does not establish that CSM/TAM assistance is prohibited.

[single-sign-on-sso-2026-12-26.md](../../../../raw/braintree/articles/guides/single-sign-on-sso-2026-12-26.md#L1) lines 1, 2, 6, 14, 55, 58, 67, 74, 87, 88, 89, 90, 115, 118, 121, 124, 127, 130, 135, 221, 374, 377, 380, 467, 480, 482, 490 · [single-sign-on-sso-2026-09-16.md](../../../../raw/braintree/articles/guides/single-sign-on-sso-2026-09-16.md#L1) lines 1, 2, 115, 118, 121, 124, 127, 130, 135, 490

### 5. Braintree 3D Secure Advanced Options — Android v5

[braintree-android-sdk](../../../../wiki/concepts/braintree-android-sdk.md) · [braintree-3d-secure](../../../../wiki/concepts/braintree-3d-secure.md) → [source-braintree-3d-secure-advanced-options-android-v5](../../../../wiki/sources/braintree/source-braintree-3d-secure-advanced-options-android-v5.md)

**PASS**  Where can I find the December Braintree guide for 3D Secure Advanced Options — Android v5 and which task or decision does it cover?

Find [[source-braintree-3d-secure-advanced-options-android-v5]] through [[braintree-index]], [[braintree-android-sdk]] or [[braintree-3d-secure]]. The December 26 [3D Secure Advanced Options — Android v5](https://developer.paypal.com/braintree/docs/guides/3d-secure/advanced-options/android/v5) guide covers challenge requests, liability interpretation, vaulted cards, Brazilian combo cards, Google Pay eligibility, SCA exemptions and data-only verification.

**PASS**  What does the guide say about requesting a challenge and what can the merchant control?

Set `challengeRequested = true` on `ThreeDSecureRequest` to override the default 3DS behavior and ask the cardholder’s bank to issue an authentication challenge. The merchant controls the request. The guide provides no guarantee that the bank will issue a challenge, authentication will succeed or liability will shift. September 16 contained an empty challenge section. December 26 supplies the instruction, which establishes a documentation change without establishing when SDK support began.

[v5-2026-12-26.md](../../../../raw/braintree/docs/guides/3d-secure/advanced-options/android/v5-2026-12-26.md#L1) lines 1, 2, 7, 17, 21, 46, 47, 48, 249, 298, 300, 301, 318, 324, 346, 381, 383 · [v5-2026-09-16.md](../../../../raw/braintree/docs/guides/3d-secure/advanced-options/android/v5-2026-09-16.md#L1) lines 1, 2, 298, 300, 301

### 6. Braintree 3D Secure Advanced Options — iOS v7

[braintree-3d-secure](../../../../wiki/concepts/braintree-3d-secure.md) → [source-braintree-3d-secure-advanced-options-ios-v7](../../../../wiki/sources/braintree/source-braintree-3d-secure-advanced-options-ios-v7.md)

**PASS**  Where can I find the December Braintree guide for 3D Secure Advanced Options — iOS v7 and which task or decision does it cover?

Find [[source-braintree-3d-secure-advanced-options-ios-v7]] through [[braintree-index]] or [[braintree-3d-secure]]. The December 26 [3D Secure Advanced Options — iOS v7](https://developer.paypal.com/braintree/docs/guides/3d-secure/advanced-options/ios/v7) guide covers liability decisions, vaulted-card verification, challenge requests, Brazilian combo-card selection, SCA exemptions and data-only eligibility.

**PASS**  How do the two snapshots cover the Visa Digital Authentication Framework, and what can we infer?

September 16 documented Visa DAF through `requestVisaDAF` in `verifyCard()`, with eligibility confirmed by the acquiring bank. Issuer step-up establishes a credential valid for up to two years. Subsequent transactions with the same payment instrument and merchant should be frictionless with full liability shift, without a guarantee. PSD2 transactions require an acquirer TRA exemption. Other supported regions require no exemption. The listed coverage was North America (cross-border only), Latin America/Caribbean, Europe, Asia Pacific (excluding Japan, India and Bangladesh), and Central Europe/Middle East/Africa (excluding Russia). December 26 ends after the US data-only DCAP guidance and omits the DAF section. This establishes a documentation omission only. Neither discontinuation nor continued availability, eligibility or SDK behavior can be inferred.

[v7-2026-12-26.md](../../../../raw/braintree/docs/guides/3d-secure/advanced-options/ios/v7-2026-12-26.md#L1) lines 1, 2, 7, 17, 19, 34, 35, 40, 231, 277, 279, 280, 292, 294, 313, 315, 317, 321, 323, 326, 327, 328, 329, 331 · [v7-2026-09-16.md](../../../../raw/braintree/docs/guides/3d-secure/advanced-options/ios/v7-2026-09-16.md#L1) lines 1, 2, 323, 329, 332, 334

## Positions 7–9

[Route and search evidence](queries/q07-09/b115add5e1b1/input.json) · [Audit responses](queries/q07-09/b115add5e1b1/answer.json)

### 7. Braintree 3D Secure Advanced Options for JavaScript v3

[braintree-3d-secure](../../../../wiki/concepts/braintree-3d-secure.md) → [source-braintree-3d-secure-advanced-options-javascript-v3](../../../../wiki/sources/braintree/source-braintree-3d-secure-advanced-options-javascript-v3.md)

**PASS**  Where can I find the December Braintree guide for 3D Secure Advanced Options for JavaScript v3 and which task or decision does it cover?

[[braintree-index]] → [[source-braintree-3d-secure-advanced-options-javascript-v3]], also indexed under [[braintree-3d-secure]]. The December 26 JavaScript v3 guide at https://developer.paypal.com/braintree/docs/guides/3d-secure/advanced-options/javascript/v3 covers advanced verifyCard() options, liability decisions, vaulted cards, eligible Google Pay cards, SCA exemptions and data-only verification.

**PASS**  How does the current page distinguish client input from server verification of the nonce?

Client-side verifyCard() takes the amount, nonce and BIN. Treat exposed authentication parameters as UI-only because they pass through the client. For server-side inspection, retrieve the nonce with gateway.paymentMethodNonce.find() and examine threeDSecureInfo for enrollment, status and both liability flags. Missing information means the nonce was not 3D Secured. This lookup reports authentication information without establishing payment approval. If an eligible card fails authentication, card brands recommend another payment method. Using the new nonce requires permitting server-side risk processes and required: false. An ineligible card can proceed without liability shift. American Express may subsequently revoke a SafeKey shift.

[v3-2026-12-26.md](../../../../raw/braintree/docs/guides/3d-secure/advanced-options/javascript/v3-2026-12-26.md#L1) lines 1, 2, 7, 17, 19, 21, 26, 27, 28, 29, 35, 36, 57, 58, 59, 63, 65, 110, 111, 113, 114, 115, 116, 118, 162, 276, 328, 376, 378, 382, 397, 399, 432, 434, 440

### 8. Braintree 3D Secure Overview

[braintree-3d-secure](../../../../wiki/concepts/braintree-3d-secure.md) → [source-braintree-3d-secure-overview](../../../../wiki/sources/braintree/source-braintree-3d-secure-overview.md)

**PASS**  Where can I find the December Braintree guide for 3D Secure Overview and which task or decision does it cover?

[[braintree-index]] → [[source-braintree-3d-secure-overview]], also indexed under [[braintree-3d-secure]]. The December 26 unversioned guide at https://developer.paypal.com/braintree/docs/guides/3d-secure/overview explains 3DS, SCA applicability, checkout integration choices and the authentication handoff to subsequent Braintree operations.

**PASS**  What does the overview say about when 3DS authenticates and what it establishes?

3DS authenticates during checkout to help verify customer identity and assess fraud risk. Generate a client token, collect payment information through Hosted Fields, Fastlane or Drop-in UI, then verify the card amount. The customer may be prompted if the issuer requests authentication or local law requires it. The overview places SCA requirements where both issuer and acquirer countries are PSD2-regulated. Successful or unnecessary authentication supplies a nonce or authentication_id for subsequently creating a transaction, customer or payment method. It does not establish payment authorization, gateway acceptance or settlement. The overview broadly describes chargeback liability shifting on verified transactions, which should not be treated as an unconditional guarantee.

[overview-2026-12-26.md](../../../../raw/braintree/docs/guides/3d-secure/overview-2026-12-26.md#L1) lines 1, 2, 7, 16, 21, 32, 35, 36, 37, 39, 44, 47, 52, 53, 54, 55, 57, 60

### 9. Braintree Apple Pay Client-Side Implementation for iOS v7

[braintree-apple-pay](../../../../wiki/concepts/braintree-apple-pay.md) → [source-braintree-docs-guides-apple-pay-client-side-ios-v7](../../../../wiki/sources/braintree/source-braintree-docs-guides-apple-pay-client-side-ios-v7.md)

**PASS**  Where can I find the December Braintree guide for Apple Pay Client-Side Implementation for iOS v7 and which task or decision does it cover?

[[braintree-index]] → [[source-braintree-docs-guides-apple-pay-client-side-ios-v7]], also indexed under [[braintree-apple-pay]]. The December 26 iOS v7 guide at https://developer.paypal.com/braintree/docs/guides/apple-pay/client-side/ios/v7 covers Apple Pay integration after certificate and Merchant ID setup, PassKit payment tokenization, server-side nonce processing, recurring-payment MPAN requirements and SDK installation choices.

**PASS**  How did SDK installation guidance change and what is the CocoaPods date?

September provided CocoaPods installation with pod 'Braintree/ApplePay' and Carthage installation with BraintreeApplePay and BraintreeCore. December retains the Carthage instructions and replaces CocoaPods setup with a migration notice. Braintree stopped publishing all iOS SDK modules and PopupBridge to CocoaPods on November 1, 2026. December 2, 2026 was the separate announced CocoaPods Trunk read-only date. The final CocoaPods releases were Braintree iOS SDK 7.13.1 and PopupBridge 3.2.0. Existing pods remain buildable, but future versions, features, bug fixes and security patches require migration to Swift Package Manager (recommended) or Carthage. December also omits September’s Drop-in guidance, which does not establish a change in support.

[v7-2026-12-26.md](../../../../raw/braintree/docs/guides/apple-pay/client-side/ios/v7-2026-12-26.md#L1) lines 1, 2, 7, 17, 18, 20, 23, 24, 25, 27, 39, 47, 49, 52, 64, 71, 177, 181, 183, 191, 271, 283, 291, 295, 302 · [v7-2026-09-16.md](../../../../raw/braintree/docs/guides/apple-pay/client-side/ios/v7-2026-09-16.md#L1) lines 1, 2, 7, 32, 35, 38, 40, 46, 50, 52, 55, 59, 61, 63, 69, 74

## Positions 10–12

[Route and search evidence](queries/q10-12/67ca14161ddf/input.json) · [Audit responses](queries/q10-12/67ca14161ddf/answer.json)

### 10. Braintree Auth Client-side Connect Flow for JavaScript v3

[braintree-auth](../../../../wiki/concepts/braintree-auth.md) → [source-braintree-auth-client-side-javascript-v3](../../../../wiki/sources/braintree/source-braintree-auth-client-side-javascript-v3.md)

**PASS**  Where can I find the December Braintree guide for Auth Client-side Connect Flow for JavaScript v3 and which task or decision does it cover?

[[braintree-index]] → [[source-braintree-auth-client-side-javascript-v3]], also linked from [[braintree-auth]]. https://developer.paypal.com/braintree/docs/guides/braintree-auth/client-side/javascript/v3 covers adding the Connect with Braintree button to a platform page using JavaScript v3.

**PASS**  What is the access status and what action initiates the client flow?

Braintree Auth is in closed beta. Interested platforms should contact Braintree. The merchant starts the connection through the Connect with Braintree button. The platform loads braintree-oauth-connect.js and supplies the required server-generated connect_url as connectUrl and a required container. Successful script execution displays the button in that container.

[v3-2026-12-26.md](../../../../raw/braintree/docs/guides/braintree-auth/client-side/javascript/v3-2026-12-26.md#L1) lines 1, 2, 7, 14, 18, 22, 30, 31, 36, 43, 49, 50, 51, 52, 53

### 11. Braintree Auth Merchant Connect Flow

[braintree-auth](../../../../wiki/concepts/braintree-auth.md) → [source-braintree-auth-connect](../../../../wiki/sources/braintree/source-braintree-auth-connect.md)

**PASS**  Where can I find the December Braintree guide for Auth Merchant Connect Flow and which task or decision does it cover?

[[braintree-index]] → [[source-braintree-auth-connect]], also linked from [[braintree-auth]]. https://developer.paypal.com/braintree/docs/guides/braintree-auth/connect covers the closed-beta merchant-facing Connect journey, OAuth consent and return to the platform.

**PASS**  Where does the button take the merchant and what choices does the page describe?

Clicking Connect with Braintree redirects the merchant to a Braintree-hosted page cobranded with PayPal powered by Braintree and the platform’s logo. December describes signing into an existing Braintree account with either PayPal or Braintree credentials. At Authorize, the merchant grants the requested OAuth permissions, with transaction:sale as the example. Agree and Return redirects to an allowlisted OAuth URI. September also described default signup, optional login-only configuration and Finish Later. December omits those options without establishing their withdrawal.

[connect-2026-12-26.md](../../../../raw/braintree/docs/guides/braintree-auth/connect-2026-12-26.md#L1) lines 1, 2, 7, 14, 17, 19, 24, 29 · [connect-2026-09-16.md](../../../../raw/braintree/docs/guides/braintree-auth/connect-2026-09-16.md#L24) lines 24, 29, 34

### 12. Braintree Auth Reference (Node.js)

[braintree-auth](../../../../wiki/concepts/braintree-auth.md) · [braintree-payment-platform](../../../../wiki/concepts/braintree-payment-platform.md) → [source-braintree-auth-reference-node](../../../../wiki/sources/braintree/source-braintree-auth-reference-node.md)

**PASS**  Where can I find the December Braintree guide for Auth Reference (Node.js) and which task or decision does it cover?

[[braintree-index]] → [[source-braintree-auth-reference-node]], also linked from [[braintree-auth]] and [[braintree-payment-platform]]. https://developer.paypal.com/braintree/docs/guides/braintree-auth/reference/node is the closed-beta Node.js reference for merchant onboarding choices, OAuth scopes, merchant identification and downloadable-software credential protection.

**PASS**  How does the guide distinguish creating an account from connecting an existing account?

New merchants create a Braintree account through signup, where the platform can prepopulate documented user and business fields. Existing merchants sign in through a Connect URL within the OAuth scope. To restrict connection to existing Braintree merchants, the platform sets login_only=true on the connect_url so the landing page displays only the login form.

[node-2026-12-26.md](../../../../raw/braintree/docs/guides/braintree-auth/reference/node-2026-12-26.md#L1) lines 1, 2, 7, 14, 18, 20, 21, 23, 24, 28, 42, 46, 65, 67, 69, 72, 74, 82, 84, 85, 87

## Positions 13–15

[Route and search evidence](queries/q13-15/a14161f93da7/input.json) · [Audit responses](queries/q13-15/a14161f93da7/answer.json)

### 13. Braintree Auth Server-side Connect Flow (Node.js)

[braintree-auth](../../../../wiki/concepts/braintree-auth.md) → [source-braintree-auth-server-side-node](../../../../wiki/sources/braintree/source-braintree-auth-server-side-node.md)

**PASS**  Where can I find the December Braintree guide for Auth Server-side Connect Flow (Node.js) and which task or decision does it cover?

[[braintree-index]] → [[braintree-auth]] → [[source-braintree-auth-server-side-node]]. The December 26 Node.js guide at /braintree/docs/guides/braintree-auth/server-side/node covers starting merchant OAuth with gateway.oauth.connectUrl, redirect allowlisting, scope selection, state verification and login-only controls.

**PASS**  Which server step follows merchant authorization, and what does the closed beta condition cover?

After authorization, verify that the state returned with the access code matches the non-guessable, properly escaped value submitted initially. The redirect URI must be allowlisted and also handles merchants choosing to finish later. This guide does not document a subsequent token exchange. Closed beta applies to Braintree Auth as a whole, with contact invited to express interest.

[node-2026-12-26.md](../../../../raw/braintree/docs/guides/braintree-auth/server-side/node-2026-12-26.md#L1) lines 1, 2, 18, 20, 25, 31, 51, 54, 56, 61, 64, 67

### 14. Braintree Auth Testing and Go Live (Node.js)

[braintree-auth](../../../../wiki/concepts/braintree-auth.md) → [source-braintree-auth-testing-go-live-node](../../../../wiki/sources/braintree/source-braintree-auth-testing-go-live-node.md)

**PASS**  Where can I find the December Braintree guide for Auth Testing and Go Live (Node.js) and which task or decision does it cover?

[[braintree-index]] → [[braintree-auth]] → [[source-braintree-auth-testing-go-live-node]]. The December 26 Node.js guide at /braintree/docs/guides/braintree-auth/testing-go-live/node covers closed-beta sandbox OAuth testing, production Connect and underwriting limitations, and checkout requirements for platforms enabling payments.

**PASS**  How does the sandbox guide specify scopes and what happened to the default-scope wording?

Append desired scopes in parentheses to fake-valid-auth-code, separating multiple scopes with commas, to simulate a Connect URL requesting those scopes. The token acts for the platform's own merchant. September explicitly defaulted to read_write and illustrated read_only or read_write,shared_vault_transactions. December illustrates transaction:search or transaction:search,transaction:sale and omits the default-scope statement. The omission establishes no runtime default change.

[node-2026-12-26.md](../../../../raw/braintree/docs/guides/braintree-auth/testing-go-live/node-2026-12-26.md#L1) lines 1, 2, 18, 26, 29, 30, 34, 46, 50, 54, 62, 78, 86, 88, 89, 91, 99, 100, 102, 105, 117, 120 · [node-2026-09-16.md](../../../../raw/braintree/docs/guides/braintree-auth/testing-go-live/node-2026-09-16.md#L54) lines 54, 86, 88, 89, 91

### 15. Braintree iOS SDK v6-to-v7 migration

[braintree-ios-sdk](../../../../wiki/concepts/braintree-ios-sdk.md) → [source-braintree-client-sdk-migration-ios-v7](../../../../wiki/sources/braintree/source-braintree-client-sdk-migration-ios-v7.md)

**PASS**  Where can I find the December Braintree guide for iOS SDK v6-to-v7 migration and which task or decision does it cover?

[[braintree-index]] → [[braintree-ios-sdk]] → [[source-braintree-client-sdk-migration-ios-v7]]. The December 26 guide at /braintree/docs/guides/client-sdk/migration/ios/v7 covers upgrading Braintree iOS SDK v6 to v7, including installation, breaking initializer changes, Venmo fallback and PayPal Native Checkout removal.

**PASS**  How did the iOS v7 installation options change between captures?

September listed Swift Package Manager, CocoaPods and Carthage. December lists Swift Package Manager and Carthage, omitting CocoaPods without establishing that support ended. Both require Carthage v0.38.0+ and carthage update --use-xcframeworks for Carthage upgrades. Both retain Xcode 16.2+, Swift 5.10+, an iOS 16.0 minimum deployment target and Enable Modules set to YES for applications containing Objective-C.

[v7-2026-12-26.md](../../../../raw/braintree/docs/guides/client-sdk/migration/ios/v7-2026-12-26.md#L1) lines 1, 2, 17, 19, 25, 26, 34, 36, 39, 41, 48, 50, 54, 73, 75, 145, 147 · [v7-2026-09-16.md](../../../../raw/braintree/docs/guides/client-sdk/migration/ios/v7-2026-09-16.md#L34) lines 34, 36, 39, 41, 48, 50, 54

## Positions 16–18

[Route and search evidence](queries/q16-18/fa613c7f6466/input.json) · [Audit responses](queries/q16-18/fa613c7f6466/answer.json)

### 16. Braintree Credit Cards: Android v5 Standard Client-Side Implementation

[braintree-android-sdk](../../../../wiki/concepts/braintree-android-sdk.md) · [braintree-payment-methods](../../../../wiki/concepts/braintree-payment-methods.md) → [source-braintree-credit-cards-client-side-android-v5](../../../../wiki/sources/braintree/source-braintree-credit-cards-client-side-android-v5.md)

**PASS**  Where can I find the December Braintree guide for Credit Cards: Android v5 Standard Client-Side Implementation and which task or decision does it cover?

[[braintree-index]] → [[source-braintree-credit-cards-client-side-android-v5]] at https://developer.paypal.com/braintree/docs/guides/credit-cards/client-side/android/v5. The December 26 standard Android v5 guide covers integrating Card Fields using XML views or Jetpack Compose, validating checkout input and obtaining a payment-method nonce. The advanced guide is for more direct tokenization control.

**PASS**  Which card inputs does the Android guide describe and how does it handle tokenization?

Card Fields collects card number, expiration date and CVV with built-in formatting, validation, brand detection and tokenization. The app supplies other fields and its own pay button. The guide requires Android SDK setup, ui-components (SDK 5.29.0+) and a tokenization key or client token. Enable payment only when the form is valid. XML registers a result callback before submit(). Compose uses rememberCardFieldsController, observes isFormValid and handles the submit callback. Both return a nonce for server-side transaction creation or an error. Optional cardholder name and postal code can accompany tokenization. September documented XML only. December adds Compose without establishing its first supported SDK version.

[v5-2026-12-26.md](../../../../raw/braintree/docs/guides/credit-cards/client-side/android/v5-2026-12-26.md#L1) lines 1, 2, 16, 18, 26, 27, 28, 29, 34, 84, 109, 125, 134, 148, 162, 184, 186, 194, 201, 213, 221, 224, 227, 241, 313 · [v5-2026-09-16.md](../../../../raw/braintree/docs/guides/credit-cards/client-side/android/v5-2026-09-16.md#L16) lines 16, 28, 33, 54, 78, 103, 119, 142, 156, 171

### 17. Braintree Extend Forward API Configuration

[braintree-payment-platform](../../../../wiki/concepts/braintree-payment-platform.md) → [source-braintree-extend-forward-api-configuration](../../../../wiki/sources/braintree/source-braintree-extend-forward-api-configuration.md)

**PASS**  Where can I find the December Braintree guide for Extend Forward API Configuration and which task or decision does it cover?

[[braintree-index]] → [[source-braintree-extend-forward-api-configuration]] at https://developer.paypal.com/braintree/docs/guides/extend/forward-api/configuration. The December 26 guide covers combining incoming merchant, payment-method and destination data with a config defining outgoing request structure and transformations. Sandbox permits inline configs and debug previews without forwarding. Production requires eligibility and Braintree review and import of configs referenced by name.

**PASS**  How can one configuration cover multiple URLs and what still has to match?

Each config has one url regex. Group alternative destinations with | inside that expression. The incoming request supplies either url for one destination or urls for an ordered list. The selected destination must match the config regex. The first matching list entry wins, and no match fails with "Request URL does not match config URL regex". The example skips example.com/post and selects https://postman-echo.com/post. December adds this documentation. September did not specify multiple-URL selection.

[configuration-2026-12-26.md](../../../../raw/braintree/docs/guides/extend/forward-api/configuration-2026-12-26.md#L1) lines 1, 2, 17, 19, 22, 23, 28, 35, 70, 90, 92, 102, 106, 107, 121, 156 · [configuration-2026-09-16.md](../../../../raw/braintree/docs/guides/extend/forward-api/configuration-2026-09-16.md#L28) lines 28, 35, 45, 50, 82, 87, 90

### 18. Braintree Forward API Cryptography

[braintree-payment-platform](../../../../wiki/concepts/braintree-payment-platform.md) → [source-braintree-extend-forward-api-cryptography](../../../../wiki/sources/braintree/source-braintree-extend-forward-api-cryptography.md)

**PASS**  Where can I find the December Braintree guide for Forward API Cryptography and which task or decision does it cover?

[[braintree-index]] → [[source-braintree-extend-forward-api-cryptography]] at https://developer.paypal.com/braintree/docs/guides/extend/forward-api/cryptography. The December 26 guide covers destination-required encryption or signing beyond transport TLS, including AES-GCM, RSA public-key encryption and mutual TLS. Sandbox permits per-request PEM client certificates and keys. Production requires eligibility and loads certificates and keys with the config when necessary.

**PASS**  Which AES key lengths are documented and in which encoding?

Each AES-GCM keys array entry must be a hexadecimal string of 32, 48 or 64 characters, decoding respectively to 16, 24 or 32 bytes (128, 192 or 256 bits). The aes-gcm key index starts at zero. Generate a nonce with aes-gcm-nonce and include it in the request for destination decryption. Transmit AES keys securely using the recommended Forward API PGP public key before submission. September showed an example key without specifying the permitted lengths. December explicitly defines them.

[cryptography-2026-12-26.md](../../../../raw/braintree/docs/guides/extend/forward-api/cryptography-2026-12-26.md#L1) lines 1, 2, 17, 22, 28, 30, 36, 37, 38, 40, 48, 49, 62, 71, 77, 78, 114, 116 · [cryptography-2026-09-16.md](../../../../raw/braintree/docs/guides/extend/forward-api/cryptography-2026-09-16.md#L28) lines 28, 30, 36, 37, 38, 41, 46, 47, 60

## Positions 19–21

[Route and search evidence](queries/q19-21/e1e4223431a6/input.json) · [Audit responses](queries/q19-21/e1e4223431a6/answer.json)

### 19. Braintree Forward API Examples

[braintree-forward-api](../../../../wiki/concepts/braintree-forward-api.md) → [source-braintree-extend-forward-api-examples](../../../../wiki/sources/braintree/source-braintree-extend-forward-api-examples.md)

**PASS**  Where can I find the December Braintree guide for Forward API Examples and which task or decision does it cover?

[[braintree-index]] → [[braintree-forward-api]] → [[source-braintree-extend-forward-api-examples]] → [[raw/braintree/docs/guides/extend/forward-api/examples-2026-12-26]]. The guide demonstrates constructing sandbox forwarding requests with functions, transformations, overrides, multiple payment methods, vaulted-card CVV handling and JWE encryption. Production Forward API use requires eligibility.

**PASS**  What is the trace identifier for and where are the encryption examples?

The Trace-Id request header supplies a caller-selected tracer that appears in all logs for that request. September already documented tracing. December adds Encryption with jwe-encrypt at line 607, with field-level encryption at lines 610–660 and message-level encryption at lines 663–714. Both build data under transformation-local /var and use the recipient’s public key supplied as a JSON string in data.jwk. FLE encrypts one JSON field while leaving other fields readable. MLE sends a bare compact JWE as the entire body with Content-Type: application/jose. The displayed JSON wrapper is illustrative.

[examples-2026-12-26.md](../../../../raw/braintree/docs/guides/extend/forward-api/examples-2026-12-26.md#L1) lines 1, 2, 17, 19, 27, 29, 33, 34, 37, 38, 39, 124, 184, 186, 302, 438, 440, 485, 584, 607, 610, 612, 632, 633, 634, 636, 652, 657, 660, 663, 665, 684, 686, 689, 704, 706, 711, 714 · [examples-2026-09-16.md](../../../../raw/braintree/docs/guides/extend/forward-api/examples-2026-09-16.md#L178) lines 178, 180, 576, 598, 601, 608

### 20. Braintree Forward API Hyperwallet Integration

[braintree-payment-platform](../../../../wiki/concepts/braintree-payment-platform.md) → [source-braintree-extend-forward-api-hyperwallet](../../../../wiki/sources/braintree/source-braintree-extend-forward-api-hyperwallet.md)

**PASS**  Where can I find the December Braintree guide for Forward API Hyperwallet Integration and which task or decision does it cover?

[[braintree-index]] → [[braintree-payment-platform]] → [[source-braintree-extend-forward-api-hyperwallet]] → [[raw/braintree/docs/guides/extend/forward-api/hyperwallet-2026-12-26]]. The guide covers forwarding to Hyperwallet REST v4 Bank Card Create and Update. Use hyperwallet_sandbox for sandbox-to-sandbox and hyperwallet_integration for sandbox-to-UAT or production-to-production. Production requires eligibility. Updates use the card token returned by creation. Sandbox requires supported test card numbers, while UAT requires onboarding-assisted nonce-tokens representing vaulted debit cards.

**PASS**  Which Hyperwallet example error fields changed and does the change establish a different payout outcome?

In the non-US transferMethodCountry error example, September used the keys "message " and "code " and the value "EXTERNAL_ACCOUNT_TYPE_NOT_SUPPORTED ". December removes their trailing spaces, yielding "message", "code" and "EXTERNAL_ACCOUNT_TYPE_NOT_SUPPORTED". The message text and non-US trigger remain unchanged. This example correction establishes no different payout outcome. The guide documents bank-card creation and updating, with no evidence of payout initiation or completion.

[hyperwallet-2026-12-26.md](../../../../raw/braintree/docs/guides/extend/forward-api/hyperwallet-2026-12-26.md#L1) lines 1, 2, 18, 20, 27, 28, 29, 35, 36, 37, 54, 55, 72, 73, 98, 111, 112, 123, 127, 128, 129, 130, 131, 152, 156, 157, 160, 169 · [hyperwallet-2026-09-16.md](../../../../raw/braintree/docs/guides/extend/forward-api/hyperwallet-2026-09-16.md#L20) lines 20, 156, 157, 160

### 21. Braintree Forward API Stripe Destination Example

[braintree-forward-api](../../../../wiki/concepts/braintree-forward-api.md) → [source-braintree-extend-forward-api-stripe](../../../../wiki/sources/braintree/source-braintree-extend-forward-api-stripe.md)

**PASS**  Where can I find the December Braintree guide for Forward API Stripe Destination Example and which task or decision does it cover?

[[braintree-index]] → [[braintree-forward-api]] → [[source-braintree-extend-forward-api-stripe]] → [[raw/braintree/docs/guides/extend/forward-api/stripe-2026-12-26]]. The guide explains how to select Braintree’s shared Stripe destination configurations and construct sandbox forwarding requests. Optional fields go in override.body as a JSON or XML string. Braintree logs override data, so exclude sensitive data and customer PII.

**PASS**  Which Stripe API operations does this guide describe and what condition applies in production?

The guide describes creating a payment method (POST /v1/payment_methods, stripe_create_payment_method), token (POST /v1/tokens, stripe_create_token) and charge (POST /v1/charges, stripe_create_charge). Any merchant can select these shared configurations by request name without submitting or uploading a configuration. Stripe authorization uses the Bearer-prefixed secret key in sensitive_data.PLATFORM_SECRET_KEY. Production Forward API use remains subject to eligibility through Braintree’s Account Manager or Business Development. The sandbox examples establish no successful execution or production approval.

[stripe-2026-12-26.md](../../../../raw/braintree/docs/guides/extend/forward-api/stripe-2026-12-26.md#L1) lines 1, 2, 17, 19, 22, 25, 28, 32, 37, 40, 44, 51, 52, 53, 61, 65, 72, 73, 74, 82, 86, 93, 94, 95, 107, 109

## Positions 22–24

[Route and search evidence](queries/q22-24/3e259be092d4/input.json) · [Audit responses](queries/q22-24/3e259be092d4/answer.json)

### 22. Braintree Forward API Transformations

[braintree-forward-api](../../../../wiki/concepts/braintree-forward-api.md) → [source-braintree-extend-forward-api-transformations](../../../../wiki/sources/braintree/source-braintree-extend-forward-api-transformations.md)

**PASS**  Where can I find the December Braintree guide for Forward API Transformations and which task or decision does it cover?

From [[braintree-index]] or [[braintree-forward-api]], follow [[source-braintree-extend-forward-api-transformations]] to the December 26, 2026 guide at https://developer.paypal.com/braintree/docs/guides/extend/forward-api/transformations. It explains how to configure ordered transformations that place and modify payment-method data in outbound forwarding requests.

**PASS**  What do the transformations affect and how does the guide qualify production use?

Transformations run in listed order. `/body`, `/header` and `/urlparam` construct the destination request body, headers and query string. `/var` stores intermediate results for later transformations and is never itself sent. `if_defined` applies a transformation only when the specified variable or template lookup is defined. `sanitize_value?` set to true replaces the evaluated value with `FILTERED` in Braintree’s recorded destination response. The caller’s response is filtered only when `sanitize_response` is also true. These settings do not redact the outbound request. Production Forward API use is subject to eligibility. Contact the Account Manager or Business Development for details.

[transformations-2026-12-26.md](../../../../raw/braintree/docs/guides/extend/forward-api/transformations-2026-12-26.md#L1) lines 1, 2, 14, 16, 17, 19, 32, 35, 36, 37, 38, 103, 112, 129

### 23. Braintree Forward API Worldpay Destination Guide

[braintree-forward-api](../../../../wiki/concepts/braintree-forward-api.md) → [source-braintree-extend-forward-api-worldpay](../../../../wiki/sources/braintree/source-braintree-extend-forward-api-worldpay.md)

**PASS**  Where can I find the December Braintree guide for Forward API Worldpay Destination Guide and which task or decision does it cover?

From [[braintree-index]] or [[braintree-forward-api]], follow [[source-braintree-extend-forward-api-worldpay]] to the December 26, 2026 guide at https://developer.paypal.com/braintree/docs/guides/extend/forward-api/worldpay. It explains how to forward XML requests to Worldpay using a shared configuration and illustrates sandbox token creation.

**PASS**  What Worldpay interface and shared configuration does the guide identify?

The guide identifies the Worldpay Payment Service XML API and `worldpay_shared`. Any merchant can select this shared configuration by `name` without submitting or uploading a configuration. It sends XML POST requests to `secure-test.worldpay.com` in sandbox and `secure.worldpay.com` in production, both at `/jsp/merchant/xml/paymentService.jsp`. There are no transformations, so `override.body` supplies the entire XML request body. The sandbox example places Worldpay credentials in `override.header.Authorization`. Braintree warns that data sent this way appears in its logs and advises against sending sensitive data or customer PII. Production Forward API use remains subject to eligibility.

[worldpay-2026-12-26.md](../../../../raw/braintree/docs/guides/extend/forward-api/worldpay-2026-12-26.md#L1) lines 1, 2, 14, 16, 17, 19, 21, 26, 36, 37, 38, 39, 40, 41, 45, 47, 48, 49

### 24. Braintree Extend OAuth Reference

[braintree-extend-oauth](../../../../wiki/concepts/braintree-extend-oauth.md) → [source-braintree-extend-oauth-reference](../../../../wiki/sources/braintree/source-braintree-extend-oauth-reference.md)

**PASS**  Where can I find the December Braintree guide for Extend OAuth Reference and which task or decision does it cover?

From [[braintree-index]] or [[braintree-extend-oauth]], follow [[source-braintree-extend-oauth-reference]] to the December 26, 2026 guide at https://developer.paypal.com/braintree/docs/guides/extend/oauth/reference. It maps resource-oriented and additional OAuth scopes to operations for connected merchants, helping applications select the appropriate permissions. OAuth is listed as closed beta in production and open beta in sandbox.

**PASS**  How is facilitated dispute search narrower than ordinary dispute search?

`dispute:search/facilitated` permits searching only disputes where the connected OAuth application was a facilitator. The ordinary `dispute:search` scope has no facilitator restriction stated in this guide. The catalog does not establish that either scope has actually been granted.

[reference-2026-12-26.md](../../../../raw/braintree/docs/guides/extend/oauth/reference-2026-12-26.md#L1) lines 1, 2, 14, 16, 17, 20, 22, 43, 49, 82, 84, 88, 89

## Positions 25–27

[Route and search evidence](queries/q25-27/7f7aa2ec672b/input.json) · [Audit responses](queries/q25-27/7f7aa2ec672b/answer.json)

### 25. Braintree Extend OAuth Shared Vault (Node.js)

[braintree-extend-oauth](../../../../wiki/concepts/braintree-extend-oauth.md) → [source-braintree-extend-oauth-shared-vault-node](../../../../wiki/sources/braintree/source-braintree-extend-oauth-shared-vault-node.md)

**PASS**  Where can I find the December Braintree guide for Extend OAuth Shared Vault (Node.js) and which task or decision does it cover?

[[braintree-index]] → [[source-braintree-extend-oauth-shared-vault-node]], also via [[braintree-extend-oauth]]. The December 26 Extend OAuth Shared Vault Node.js guide at https://developer.paypal.com/braintree/docs/guides/extend/oauth/shared-vault/node explains how a platform owner uses its own Vault tokens and IDs with shared_vault_transactions to create transactions for connected merchants. OAuth is described as closed beta in production and open beta in sandbox.

**PASS**  What does the new warning say about settlement submission on a Shared Vault transaction?

September documented shared_vault_transactions for transaction creation without a settlement warning. December adds that using options.submitForSettlement or partial settlement requires both shared_vault_transactions and transaction:manage_settlement on the OAuth app. Without transaction:manage_settlement, the request fails with a 403 Braintree\Exception\Authorization error. The warning establishes an authorization requirement, not guaranteed settlement.

[node-2026-12-26.md](../../../../raw/braintree/docs/guides/extend/oauth/shared-vault/node-2026-12-26.md#L1) lines 1, 2, 7, 17, 19, 24, 27, 28, 31, 32, 34 · [node-2026-09-16.md](../../../../raw/braintree/docs/guides/extend/oauth/shared-vault/node-2026-09-16.md#L19) lines 19, 24, 28, 29, 31

### 26. Braintree Local Payment Methods Custom Client-Side Implementation for iOS v7

[braintree-ios-sdk](../../../../wiki/concepts/braintree-ios-sdk.md) · [braintree-payment-methods](../../../../wiki/concepts/braintree-payment-methods.md) → [source-braintree-local-payment-methods-client-side-custom-ios-v7](../../../../wiki/sources/braintree/source-braintree-local-payment-methods-client-side-custom-ios-v7.md)

**PASS**  Where can I find the December Braintree guide for Local Payment Methods Custom Client-Side Implementation for iOS v7 and which task or decision does it cover?

[[braintree-index]] → [[source-braintree-local-payment-methods-client-side-custom-ios-v7]], also via [[braintree-ios-sdk]] or [[braintree-payment-methods]]. The December 26 custom iOS v7 guide at https://developer.paypal.com/braintree/docs/guides/local-payment-methods/client-side-custom/ios/v7 covers selecting one merchant account throughout the transaction, installing SDK frameworks, constructing method-specific BTLocalPaymentRequest objects and starting the custom payment flow. It requires Braintree webhooks for acceptance.

**PASS**  Which SDK installation route does the guide describe following the CocoaPods change?

September included CocoaPods using pod 'Braintree/LocalPayment'. December recommends Swift Package Manager with BraintreeLocalPayment and BraintreeDataCollector. Carthage remains supported with BraintreeCore, BraintreeLocalPayment, BraintreeDataCollector and PPRiskMagnes. Braintree stopped CocoaPods publishing November 1, 2026, with final supported releases iOS SDK 7.13.1 and PopupBridge 3.2.0. Existing published pods remain buildable, but future releases, features, bug fixes and security patches require migration.

[v7-2026-12-26.md](../../../../raw/braintree/docs/guides/local-payment-methods/client-side-custom/ios/v7-2026-12-26.md#L1) lines 1, 2, 7, 18, 20, 23, 24, 25, 27, 43, 45, 48, 51, 53, 56, 58, 63, 65, 81, 95, 121, 134, 146 · [v7-2026-09-16.md](../../../../raw/braintree/docs/guides/local-payment-methods/client-side-custom/ios/v7-2026-09-16.md#L33) lines 33, 36, 38, 43, 46, 48, 51, 53

### 27. Braintree Orchestration: Fat Zebra Integration Guide

[braintree-payment-platform](../../../../wiki/concepts/braintree-payment-platform.md) → [source-braintree-orchestration-fatzebra](../../../../wiki/sources/braintree/source-braintree-orchestration-fatzebra.md)

**PASS**  Where can I find the December Braintree guide for Orchestration: Fat Zebra Integration Guide and which task or decision does it cover?

[[braintree-index]] → [[source-braintree-orchestration-fatzebra]], also via [[braintree-payment-platform]]. The December 26 Fat Zebra Integration Guide at https://developer.paypal.com/braintree/docs/guides/orchestration/fatzebra covers integrating an existing Braintree implementation with PayPal Orchestration Platform for Australia and New Zealand only. It covers setup, transaction operations through Braintree, reconciliation and retry decisions. Settlement, chargebacks, reporting and reconciliation use the Fat Zebra portal.

**PASS**  How does the latest list classify 09, 99 and 91 compared with the prior one?

September listed 09 and 99 as retryable system errors and did not explicitly list 91 as retryable. December lists 09 and 99 as system errors and explicitly lists 91 as retryable. All three retain Braintree mapping 3000 (Processor Network Unavailable – Try Again). The classification change does not establish a universal retry prohibition for 09 or 99 or automatic retry behavior. The guide still warns against duplicate capture or refund retries while SETTLING despite success: true, requires Find or Search before repeating an uncertain create, and directs merchants to their TAM to configure FAILED retries.

[fatzebra-2026-12-26.md](../../../../raw/braintree/docs/guides/orchestration/fatzebra-2026-12-26.md#L1) lines 1, 2, 7, 16, 18, 112, 113, 123, 129, 274, 275, 276, 277, 326, 331, 332, 333, 427, 428, 431 · [fatzebra-2026-09-16.md](../../../../raw/braintree/docs/guides/orchestration/fatzebra-2026-09-16.md#L274) lines 274, 275, 276, 277, 326, 331, 332, 426, 427, 430

## Positions 28–30

[Route and search evidence](queries/q28-30/49790ab2d2e1/input.json) · [Audit responses](queries/q28-30/49790ab2d2e1/answer.json)

### 28. Braintree PayPal Commerce iOS Launch Checklist

[braintree-ios-sdk](../../../../wiki/concepts/braintree-ios-sdk.md) → [source-braintree-docs-guides-paypal-commerce-ios-launch-checklist](../../../../wiki/sources/braintree/source-braintree-docs-guides-paypal-commerce-ios-launch-checklist.md)

**PASS**  Where can I find the December Braintree guide for PayPal Commerce iOS Launch Checklist and which task or decision does it cover?

[[source-braintree-docs-guides-paypal-commerce-ios-launch-checklist]] via [[braintree-index]] or [[braintree-ios-sdk]]. https://developer.paypal.com/braintree/docs/guides/paypal-commerce-ios/launch-checklist — The December 26 unversioned PayPal Commerce iOS guide distinguishes required setup, recommended features, optional features and multiple-app OAuth requirements.

**PASS**  Which client integration step is in the launch checklist and what does completing the list establish?

Add the PayPal Commerce SDK, reference its acknowledgements, configure it in the app delegate, obfuscate the client ID and secret, configure a custom URL scheme, present the store, enable Spotlight indexing, update Info.plist and implement 3D Touch. Push notifications and Facebook login are recommended but optional. Product cards and UPC/QR scanning are entirely optional. Multiple apps sharing one store require separate OAuth clients to preserve email verification, each providing a URL scheme and its own credentials. Completion establishes readiness for the documented basics only. It does not establish production approval, merchant eligibility, runtime success or payment execution. September offered CocoaPods or direct download. December links only to installation without CocoaPods, which alone does not establish discontinued support.

[launch-checklist-2026-12-26.md](../../../../raw/braintree/docs/guides/paypal-commerce-ios/launch-checklist-2026-12-26.md#L1) lines 1, 2, 14, 16, 17, 19, 21, 23, 24, 26, 27, 29, 30, 32 · [launch-checklist-2026-09-16.md](../../../../raw/braintree/docs/guides/paypal-commerce-ios/launch-checklist-2026-09-16.md#L20) lines 20

### 29. Braintree PayPal Client-Side Implementation for iOS v7

[braintree-ios-sdk](../../../../wiki/concepts/braintree-ios-sdk.md) → [source-braintree-docs-guides-paypal-client-side-ios-v7](../../../../wiki/sources/braintree/source-braintree-docs-guides-paypal-client-side-ios-v7.md)

**PASS**  Where can I find the December Braintree guide for PayPal Client-Side Implementation for iOS v7 and which task or decision does it cover?

[[source-braintree-docs-guides-paypal-client-side-ios-v7]] via [[braintree-index]] or [[braintree-ios-sdk]]. https://developer.paypal.com/braintree/docs/guides/paypal/client-side/ios/v7 — The December 26 iOS v7 guide covers integrating the Braintree iOS SDK, creating, verifying and linking a PayPal account in the Control Panel, and using SDK buttons for authentication through ASWebAuthenticationSession and tokenization. The app handles the resulting nonce or error. It also directs merchants to one-time, vaulted or recurring payment configuration.

**PASS**  Which installation warning appears in December and how does the earlier certificate notice compare?

September included a Braintree CocoaPods installation example. December replaces it with a warning that Braintree stopped publishing all iOS SDK modules and PopupBridge to CocoaPods on November 1, 2026, ahead of the announced December 2 Trunk read-only date. Final CocoaPods releases were Braintree iOS SDK 7.13.1 and PopupBridge 3.2.0. Existing apps can build against published pods, but future versions, features, fixes and security patches require Swift Package Manager (recommended) or Carthage. Both captures retain the separate March 30, 2026 SSL certificate warning. Published app versions with older certificates had to be retired or force-upgraded to iOS SDK 6.17.0+ by that date or 100% of affected customer traffic would fail. Both also mention Android 4.45.0+ or 5.0.0+. The retained notice does not establish present certificate status.

[v7-2026-12-26.md](../../../../raw/braintree/docs/guides/paypal/client-side/ios/v7-2026-12-26.md#L1) lines 1, 2, 7, 14, 18, 20, 23, 24, 25, 27, 33, 37, 42, 47, 48, 54, 56, 57, 59, 62, 65, 67, 82, 83, 85, 124, 126, 134, 135, 136 · [v7-2026-09-16.md](../../../../raw/braintree/docs/guides/paypal/client-side/ios/v7-2026-09-16.md#L18) lines 18, 22, 39, 44, 47, 49, 50, 52, 117, 119

### 30. Braintree PayPal Pay Later Messaging for iOS v7

[braintree-ios-sdk](../../../../wiki/concepts/braintree-ios-sdk.md) → [source-braintree-docs-guides-paypal-messaging-ios-v7](../../../../wiki/sources/braintree/source-braintree-docs-guides-paypal-messaging-ios-v7.md)

**PASS**  Where can I find the December Braintree guide for PayPal Pay Later Messaging for iOS v7 and which task or decision does it cover?

[[source-braintree-docs-guides-paypal-messaging-ios-v7]] via [[braintree-index]] or [[braintree-ios-sdk]]. https://developer.paypal.com/braintree/docs/guides/paypal/messaging/ios/v7 — The December 26 iOS v7 guide covers eligibility and displaying customized Pay Later offers with BTPayPalMessagingView and BTPayPalMessagingRequest using a client token or tokenization key. It requires a current Braintree merchant in the US, GB, DE, FR, IT, ES or AU, the latest integration and native SDKs, and one-time payments with Pay Later available through PayPal checkout. Drop-in is excluded. Merchants must follow PayPal’s Acceptable Use Policy and cannot add promotional material to messages. Real Money Gaming and potentially other excluded categories cannot promote offers.

**PASS**  What changed about installation of the iOS messaging dependencies?

September listed CocoaPods dependencies Braintree/Core and Braintree/PayPalMessaging alongside Swift Package Manager and Carthage. December removes the Podfile instructions and retains BraintreeCore and BraintreePayPalMessaging for both Swift Package Manager (recommended) and Carthage. The new notice says Braintree stopped CocoaPods publishing on November 1, 2026, ahead of the announced December 2 Trunk read-only date. Final CocoaPods releases were Braintree iOS SDK 7.13.1 and PopupBridge 3.2.0. Previously published pods remain buildable for existing apps, but receiving future releases, features, bug fixes or security patches requires migration. These installation instructions do not establish exact-release runtime compatibility.

[v7-2026-12-26.md](../../../../raw/braintree/docs/guides/paypal/messaging/ios/v7-2026-12-26.md#L1) lines 1, 2, 7, 14, 18, 20, 23, 24, 25, 27, 33, 37, 42, 43, 44, 45, 46, 47, 49, 53, 56, 59, 61, 64, 66, 71, 83, 84, 106, 151 · [v7-2026-09-16.md](../../../../raw/braintree/docs/guides/paypal/messaging/ios/v7-2026-09-16.md#L41) lines 41, 44, 46, 51, 52, 55, 57, 60, 62

## Positions 31–33

[Route and search evidence](queries/q31-33/71a2d718e943/input.json) · [Audit responses](queries/q31-33/71a2d718e943/answer.json)

### 31. Braintree PayPal Mobile Checkout - iOS v7 Route

[braintree-ios-sdk](../../../../wiki/concepts/braintree-ios-sdk.md) → [source-braintree-docs-guides-paypal-mobile-checkout-ios-v7](../../../../wiki/sources/braintree/source-braintree-docs-guides-paypal-mobile-checkout-ios-v7.md)

**PASS**  Where can I find the December Braintree guide for PayPal Mobile Checkout - iOS v7 Route and which task or decision does it cover?

[[source-braintree-docs-guides-paypal-mobile-checkout-ios-v7]] — https://developer.paypal.com/braintree/docs/guides/paypal/mobile-checkout/ios/v7. The December 26, 2026 guide covers cross-platform PayPal Mobile Checkout eligibility and regional fallback. It provides no iOS v7-specific implementation instructions.

**PASS**  Which merchants, platforms and integration types are eligible according to this snapshot?

Eligible merchants must use a custom client-side integration on Android v4.13+ or iOS v5.11+. Drop-in UI and JavaScript are excluded. Both merchants and customers must be in the US, Canada, Europe or the UK for Mobile Checkout. Customers elsewhere can still pay with PayPal through the standard web experience.

[v7-2026-12-26.md](../../../../raw/braintree/docs/guides/paypal/mobile-checkout/ios/v7-2026-12-26.md#L1) lines 1, 2, 7, 14, 17, 18, 23, 24, 27, 28, 30

### 32. Braintree PayPal Pay Later Offers for Android v5

[braintree-android-sdk](../../../../wiki/concepts/braintree-android-sdk.md) → [source-braintree-docs-guides-paypal-pay-later-offers-android-v5](../../../../wiki/sources/braintree/source-braintree-docs-guides-paypal-pay-later-offers-android-v5.md)

**PASS**  Where can I find the December Braintree guide for PayPal Pay Later Offers for Android v5 and which task or decision does it cover?

[[source-braintree-docs-guides-paypal-pay-later-offers-android-v5]] — https://developer.paypal.com/braintree/docs/guides/paypal/pay-later-offers/android/v5. The December 26, 2026 guide covers eligibility and presenting Pay Later through an Android XML or Compose button or a manual checkout request.

**PASS**  What does the Android Pay Later button handle and which responsibilities remain with the app?

PayLaterButton accepts only PayPalCheckoutRequest, sets shouldOfferPayLater=true, manages loading and disabled states, launches checkout, tokenizes the result and returns a nonce on success. The app must complete PayPal client integration, include paypal and ui-components 5.35.0+, declare a manifest URL scheme, supply authorization, an App Link and the request, handle success, cancellation and failure, and send the nonce to its server. XML requires handling launch failures, persisting the pending request, calling handleReturnToApp in onResume or onNewIntent for singleTop, then clearing pending state and intent data. Compose manages pending storage and return handling automatically. Use only one integration per screen. The fallback scheme is required for Compose and optional for XML. It must match the manifest and contain only letters, digits, hyphens and periods, without ://, path, query or fragment. Without the button, set the flag manually for eligible buyers after login. Offers depend on buyer country and merchant location and integration. Additional promotional messaging is unavailable and merchants should not create it. A nonce does not establish payment completion.

[v5-2026-12-26.md](../../../../raw/braintree/docs/guides/paypal/pay-later-offers/android/v5-2026-12-26.md#L1) lines 1, 2, 7, 14, 18, 31, 40, 43, 45, 50, 56, 57, 63, 80, 91, 93, 94, 95, 97, 98, 100, 101, 103, 104, 111, 113, 115, 117, 118, 120, 123, 129, 131, 136, 150, 157, 159, 164, 168, 183, 191, 192, 193, 194, 196, 197, 200, 202, 212

### 33. Braintree PayPal Pay Later Offers for iOS v7

[paypal-braintree-integration](../../../../wiki/concepts/paypal-braintree-integration.md) → [source-braintree-docs-guides-paypal-pay-later-offers-ios-v7](../../../../wiki/sources/braintree/source-braintree-docs-guides-paypal-pay-later-offers-ios-v7.md)

**PASS**  Where can I find the December Braintree guide for PayPal Pay Later Offers for iOS v7 and which task or decision does it cover?

[[source-braintree-docs-guides-paypal-pay-later-offers-ios-v7]] — https://developer.paypal.com/braintree/docs/guides/paypal/pay-later-offers/ios/v7. The December 26, 2026 guide covers presenting eligibility-dependent Pay Later offers through PayPalPayLaterButton or a manual iOS checkout request.

**PASS**  How does the new iOS button section relate to the previous offer instructions?

September instructed the app to set offerPayLater: true on BTPayPalCheckoutRequest for eligible customers after PayPal login. December retains that manual option under Offer Pay Later Without The Button and adds PayPalPayLaterButton as an alternative. Include BraintreeUIComponents and BraintreePayPal, supply authorization, a Universal Link, the checkout request and a completion handler. The button sets the same flag automatically, manages loading and disabled states, launches checkout, tokenizes and returns a nonce or error. Width is 158–300 points, default 300. Buyer-country and merchant-location/integration eligibility still apply. Neither path guarantees an offer or completed payment. Additional promotional messaging remains unavailable, and merchants should not create it. The prerequisite still links to JavaScript v3 and does not establish iOS setup instructions.

[v7-2026-12-26.md](../../../../raw/braintree/docs/guides/paypal/pay-later-offers/ios/v7-2026-12-26.md#L1) lines 1, 2, 7, 14, 16, 27, 28, 35, 38, 40, 43, 46, 52, 54, 55, 56, 57, 60, 61, 63, 95, 96, 97, 99, 100, 103, 105, 108, 110, 115 · [v7-2026-09-16.md](../../../../raw/braintree/docs/guides/paypal/pay-later-offers/ios/v7-2026-09-16.md#L1) lines 1, 2, 7, 16, 27, 28, 35, 38, 40, 43, 45, 49, 50

## Positions 34–36

[Route and search evidence](queries/q34-36/67d5ab970580/input.json) · [Audit responses](queries/q34-36/67d5ab970580/answer.json)

### 34. Braintree Premium Fraud Management Tools Client-Side Implementation (iOS v7)

[braintree-fraud-tools](../../../../wiki/concepts/braintree-fraud-tools.md) → [source-braintree-premium-fraud-management-tools-client-side-ios-v7](../../../../wiki/sources/braintree/source-braintree-premium-fraud-management-tools-client-side-ios-v7.md)

**PASS**  Where can I find the December Braintree guide for Premium Fraud Management Tools Client-Side Implementation (iOS v7) and which task or decision does it cover?

[[braintree-index]] → [[braintree-fraud-tools]] → [[source-braintree-premium-fraud-management-tools-client-side-ios-v7]]. The December 26 Premium Fraud Management Tools Client-Side Implementation guide at /braintree/docs/guides/premium-fraud-management-tools/client-side/ios/v7 covers collecting device data before contacting the merchant server and forwarding it with transaction or verification data for gateway submission.

**PASS**  Which data collection component is involved and what installation change is documented?

Use BraintreeDataCollector through BTDataCollector.collectDeviceData. September included the Braintree/DataCollector pod. December replaces those instructions with migration guidance. Braintree stopped CocoaPods publishing November 1, 2026, with final releases iOS SDK 7.13.1 and PopupBridge 3.2.0. Existing pods remain buildable, but future releases, fixes and security patches require migration to Swift Package Manager (recommended, BraintreeDataCollector) or Carthage (BraintreeDataCollector and PPRiskMagnes). PayPal Vault requires collection. Automatically vaulted new payment methods are verified without device data, although subsequent transactions can include it.

[v7-2026-12-26.md](../../../../raw/braintree/docs/guides/premium-fraud-management-tools/client-side/ios/v7-2026-12-26.md#L1) lines 1, 2, 7, 18, 20, 23, 24, 25, 42, 48, 50, 53, 55, 60, 63, 70, 72, 78, 82, 89 · [v7-2026-09-16.md](../../../../raw/braintree/docs/guides/premium-fraud-management-tools/client-side/ios/v7-2026-09-16.md#L33) lines 33, 35, 42, 46, 48, 51, 53

### 35. Braintree Premium Fraud Management Tools Client-Side Implementation (JavaScript v3)

[braintree-fraud-tools](../../../../wiki/concepts/braintree-fraud-tools.md) → [source-braintree-premium-fraud-management-tools-client-side-javascript-v3](../../../../wiki/sources/braintree/source-braintree-premium-fraud-management-tools-client-side-javascript-v3.md)

**PASS**  Where can I find the December Braintree guide for Premium Fraud Management Tools Client-Side Implementation (JavaScript v3) and which task or decision does it cover?

[[braintree-index]] → [[braintree-fraud-tools]] → [[source-braintree-premium-fraud-management-tools-client-side-javascript-v3]]. The December 26 Premium Fraud Management Tools Client-Side Implementation guide at /braintree/docs/guides/premium-fraud-management-tools/client-side/javascript/v3 covers checkout device-data collection using braintree.dataCollector.create, sending deviceData to the merchant server and optionally using cb1 to wait for FraudNet initialization before using a client metadata ID.

**PASS**  What changed about the Drop-in instructions and what can be inferred about support?

September explicitly documented Drop-in with dataCollector: true and requestPaymentMethod returning deviceData alongside the nonce for server handoff. December omits the Drop-in navigation, instructions and examples while retaining the standalone collector flow. It also omits September’s warning that automatic-vault verifications lack device data while subsequent transactions can include it. These omissions establish neither a change in Drop-in support nor a change in verification behavior. Current SDK support remains unestablished by these captures.

[v3-2026-12-26.md](../../../../raw/braintree/docs/guides/premium-fraud-management-tools/client-side/javascript/v3-2026-12-26.md#L1) lines 1, 2, 7, 17, 19, 21, 27, 28, 31, 41, 50, 73, 124, 126, 128, 131, 133, 135 · [v3-2026-09-16.md](../../../../raw/braintree/docs/guides/premium-fraud-management-tools/client-side/javascript/v3-2026-09-16.md#L21) lines 21, 24, 136, 138, 143, 146, 154, 155, 166, 169, 170, 177, 227, 228, 232, 234, 235, 240

### 36. Braintree SEPA Direct Debit Client-Side Implementation (iOS v7)

[braintree-payment-methods](../../../../wiki/concepts/braintree-payment-methods.md) → [source-braintree-docs-guides-sepa-direct-debit-client-side-ios-v7](../../../../wiki/sources/braintree/source-braintree-docs-guides-sepa-direct-debit-client-side-ios-v7.md)

**PASS**  Where can I find the December Braintree guide for SEPA Direct Debit Client-Side Implementation (iOS v7) and which task or decision does it cover?

[[braintree-index]] → [[braintree-payment-methods]] → [[source-braintree-docs-guides-sepa-direct-debit-client-side-ios-v7]]. The December 26 SEPA Direct Debit Client-Side Implementation guide at /braintree/docs/guides/sepa-direct-debit/client-side/ios/v7 covers collecting account-holder name, IBAN, billing address and merchant customer ID, creating and displaying a mandate, tokenizing the payment method and sending the resulting nonce to the server. It specifies eligible merchants, custom integration, iOS v5.11+ availability, no Drop-in and separate Sandbox or Production enablement through Braintree.

**PASS**  What is the installation guidance for this iOS payment method after November 1?

September included the Braintree/SEPADirectDebit pod. December replaces that setup with migration guidance following Braintree’s November 1, 2026 CocoaPods publishing cutoff. Use Swift Package Manager (recommended) with BraintreeSEPADirectDebit, or Carthage with BraintreeCore and BraintreeSEPADirectDebit. The final CocoaPods releases were iOS SDK 7.13.1 and PopupBridge 3.2.0. Existing applications can continue building with published pods, but future versions, features, bug fixes and security patches require migration.

[v7-2026-12-26.md](../../../../raw/braintree/docs/guides/sepa-direct-debit/client-side/ios/v7-2026-12-26.md#L1) lines 1, 2, 7, 18, 20, 23, 24, 25, 27, 33, 35, 43, 46, 48, 49, 51, 55, 56, 59, 60, 65, 91, 94, 96, 97 · [v7-2026-09-16.md](../../../../raw/braintree/docs/guides/sepa-direct-debit/client-side/ios/v7-2026-09-16.md#L31) lines 31, 33, 37, 40, 42, 43, 45

## Positions 37–39

[Route and search evidence](queries/q37-39/bcab5738ee8c/input.json) · [Audit responses](queries/q37-39/bcab5738ee8c/answer.json)

### 37. Braintree Venmo Client-Side Implementation for iOS v7

[braintree-ios-sdk](../../../../wiki/concepts/braintree-ios-sdk.md) → [source-braintree-docs-guides-venmo-client-side-ios-v7](../../../../wiki/sources/braintree/source-braintree-docs-guides-venmo-client-side-ios-v7.md)

**PASS**  Where can I find the December Braintree guide for Venmo Client-Side Implementation for iOS v7 and which task or decision does it cover?

[[braintree-index]] → [[braintree-ios-sdk]] → [[source-braintree-docs-guides-venmo-client-side-ios-v7]]. December 26, 2026 guide: https://developer.paypal.com/braintree/docs/guides/venmo/client-side/ios/v7. Covers choosing the Venmo payment button or custom iOS v7 tokenization, button eligibility and Sandbox enablement, app returns, vaulting and device-data handoff to the server.

**PASS**  Which iOS installation route is described and what are the limits of the CocoaPods announcement?

September showed CocoaPods Podfile examples for Braintree/Venmo and Braintree/DataCollector alongside Swift Package Manager and Carthage. December replaces those examples with migration guidance. Recommended SPM uses BraintreeVenmo and DataCollector. Carthage uses BraintreeCore plus BraintreeVenmo, and DataCollector plus PPRiskMagnes. Braintree stopped publishing all iOS SDK modules and PopupBridge to CocoaPods on November 1, 2026. Final supported releases were iOS SDK 7.13.1 and PopupBridge 3.2.0. CocoaPods Trunk's announced permanent read-only date was December 2, 2026. Existing apps can still build against published pods, but future versions, features, fixes and security patches require migration. Buildability does not establish runtime compatibility. Separate certificate notices conflict on the iOS upgrade threshold, 7.0.0+ versus 6.17.0+.

[v7-2026-12-26.md](../../../../raw/braintree/docs/guides/venmo/client-side/ios/v7-2026-12-26.md#L1) lines 1, 2, 7, 18, 20, 23, 24, 25, 27, 33, 37, 48, 50, 53, 55, 160, 162, 169, 177, 178, 229, 246, 278, 301, 302, 337, 372, 378, 380, 383, 385, 400 · [v7-2026-09-16.md](../../../../raw/braintree/docs/guides/venmo/client-side/ios/v7-2026-09-16.md#L33) lines 33, 35, 42, 45, 47, 50, 52, 375, 377, 383, 386, 388, 391, 393

### 38. Braintree Forward API Forward Request Reference

[braintree-forward-api](../../../../wiki/concepts/braintree-forward-api.md) → [source-braintree-reference-forward-api-forward](../../../../wiki/sources/braintree/source-braintree-reference-forward-api-forward.md)

**PASS**  Where can I find the December Braintree guide for Forward API Forward Request Reference and which task or decision does it cover?

[[braintree-index]] → [[braintree-forward-api]] → [[source-braintree-reference-forward-api-forward]]. December 26, 2026 reference: https://developer.paypal.com/braintree/docs/reference/forward-api/forward. Covers incoming Forward API requests, the sandbox POST endpoint https://forwarding.sandbox.braintreegateway.com/, production eligibility and optional Trace-Id correlation across request logs.

**PASS**  How does the available request-key detail differ between versions and where does the newer page point?

September defined request keys, including required merchant_id and method, production-required name, sandbox-only client_cert, client_key, config, configs and debug_transformations, and the sensitive_data logging exception. Debug mode sends nothing to the destination. December ends at an empty Parameters heading, so it cannot confirm, revise or establish removal of those rules. It links to the Forward API overview and directs production eligibility inquiries to an Account Manager or Braintree Business Development. It provides no replacement parameter specification.

[forward-2026-12-26.md](../../../../raw/braintree/docs/reference/forward-api/forward-2026-12-26.md#L1) lines 1, 2, 7, 14, 18, 20, 21, 23, 26, 28, 31, 32 · [forward-2026-09-16.md](../../../../raw/braintree/docs/reference/forward-api/forward-2026-09-16.md#L31) lines 31, 33, 35, 37, 39, 43, 49, 51, 53, 55, 59, 61, 65, 67, 75, 79, 81, 83, 85, 87

### 39. Braintree Forward API Server Errors

[braintree-forward-api](../../../../wiki/concepts/braintree-forward-api.md) → [source-braintree-reference-forward-api-server-errors](../../../../wiki/sources/braintree/source-braintree-reference-forward-api-server-errors.md)

**PASS**  Where can I find the December Braintree guide for Forward API Server Errors and which task or decision does it cover?

[[braintree-index]] → [[braintree-forward-api]] → [[source-braintree-reference-forward-api-server-errors]]. December 26, 2026 reference: https://developer.paypal.com/braintree/docs/reference/forward-api/server-errors. Covers diagnosing Forward API failures, including HTTP 504 timeouts, HTTP 502 destination TLS failures, HTTP 403 direct-tokenization denial and destination 5xx errors carried in an HTTP 200 response body's status field.

**PASS**  What does the direct-tokenization authorization error indicate and who should be contacted?

HTTP 403 indicates direct tokenization is not enabled for that merchant. Contact Braintree to request access or whitelisting. September omitted this error from its table, while December explicitly documents it. This establishes a documentation addition only. General production Forward API eligibility remains a separate inquiry for an Account Manager or Braintree Business Development.

[server-errors-2026-12-26.md](../../../../raw/braintree/docs/reference/forward-api/server-errors-2026-12-26.md#L1) lines 1, 2, 7, 14, 17, 19, 32, 34, 35, 36, 37, 38, 40, 41 · [server-errors-2026-09-16.md](../../../../raw/braintree/docs/reference/forward-api/server-errors-2026-09-16.md#L17) lines 17, 32, 34, 35, 36, 37, 39, 40

## Positions 40–42

[Route and search evidence](queries/q40-42/5f548835eb04/input.json) · [Audit responses](queries/q40-42/5f548835eb04/answer.json)

### 40. Braintree Forward API Tokenization Errors Reference

[braintree-forward-api](../../../../wiki/concepts/braintree-forward-api.md) → [source-braintree-reference-forward-api-tokenization-errors](../../../../wiki/sources/braintree/source-braintree-reference-forward-api-tokenization-errors.md)

**PASS**  Where can I find the December Braintree guide for Forward API Tokenization Errors Reference and which task or decision does it cover?

[[braintree-index]] → [[braintree-forward-api]] → [[source-braintree-reference-forward-api-tokenization-errors]]. The December 26 Forward API Tokenization Errors Reference at https://developer.paypal.com/braintree/docs/reference/forward-api/tokenization-errors covers diagnosing tokenization failures from JSON responses, HTTP statuses and sandbox negative tests. Production use is subject to eligibility.

**PASS**  What does the network PAN not enabled error describe and which party has not enabled it?

December specifies that the card network has not enabled this particular card number (PAN) for tokenization. September listed generic possible causes such as invalid input, unsupported data format or internal processing errors. Both versions return HTTP 422.

[tokenization-errors-2026-12-26.md](../../../../raw/braintree/docs/reference/forward-api/tokenization-errors-2026-12-26.md#L1) lines 1, 2, 14, 18, 22, 33, 50, 51, 59, 61, 72, 74 · [tokenization-errors-2026-09-16.md](../../../../raw/braintree/docs/reference/forward-api/tokenization-errors-2026-09-16.md#L50) lines 50, 51

### 41. Braintree Forward API Transformation Errors

[braintree-forward-api](../../../../wiki/concepts/braintree-forward-api.md) → [source-braintree-reference-forward-api-transformation-errors](../../../../wiki/sources/braintree/source-braintree-reference-forward-api-transformation-errors.md)

**PASS**  Where can I find the December Braintree guide for Forward API Transformation Errors and which task or decision does it cover?

[[braintree-index]] → [[braintree-forward-api]] → [[source-braintree-reference-forward-api-transformation-errors]]. The December 26 Forward API Transformation Errors reference at https://developer.paypal.com/braintree/docs/reference/forward-api/transformation-errors covers diagnosing transformation failures, including function arguments, type checks, cryptographic operations and write-path restrictions. Production use is subject to eligibility.

**PASS**  What is the unsupported charset error about and which function argument does it involve?

The unsupported charset error means the first argument (index 0) of the encode function, charset, is not a valid character encoding. The additional message.charset field reports the supplied value.

[transformation-errors-2026-12-26.md](../../../../raw/braintree/docs/reference/forward-api/transformation-errors-2026-12-26.md#L1) lines 1, 2, 14, 18, 22, 35, 41, 44, 53, 58, 65

### 42. Braintree Forward API Validation Errors

[braintree-forward-api](../../../../wiki/concepts/braintree-forward-api.md) → [source-braintree-reference-forward-api-validation-errors](../../../../wiki/sources/braintree/source-braintree-reference-forward-api-validation-errors.md)

**PASS**  Where can I find the December Braintree guide for Forward API Validation Errors and which task or decision does it cover?

[[braintree-index]] → [[braintree-forward-api]] → [[source-braintree-reference-forward-api-validation-errors]]. The December 26 Forward API Validation Errors reference at https://developer.paypal.com/braintree/docs/reference/forward-api/validation-errors covers diagnosing request and configuration validation failures, including tokenization restrictions. All validation errors include "validation_error?": true in message. Production requires eligibility and submitted, approved configurations.

**PASS**  Which card network and cryptogram type are tied to the added validation error?

The December catalog adds a validation error stating that Discover network tokenization does not support long-form cryptograms. September did not list this error, so the captures establish a documentation addition without establishing when the underlying restriction began.

[validation-errors-2026-12-26.md](../../../../raw/braintree/docs/reference/forward-api/validation-errors-2026-12-26.md#L1) lines 1, 2, 14, 18, 22, 34, 37, 38, 39, 40 · [validation-errors-2026-09-16.md](../../../../raw/braintree/docs/reference/forward-api/validation-errors-2026-09-16.md#L34) lines 34, 36, 37, 38, 39, 68, 69

## Positions 43–45

[Route and search evidence](queries/q43-45/1acef95da634/input.json) · [Audit responses](queries/q43-45/1acef95da634/answer.json)

### 43. Braintree Best Practices (Node.js)

[braintree-server-sdk](../../../../wiki/concepts/braintree-server-sdk.md) → [source-braintree-best-practices-node](../../../../wiki/sources/braintree/source-braintree-best-practices-node.md)

**PASS**  Where can I find the December Braintree guide for Best Practices (Node.js) and which task or decision does it cover?

Find Braintree Best Practices (Node.js) through [[braintree-index]] or [[braintree-server-sdk]] → [[source-braintree-best-practices-node]]. The December 26 guide at https://developer.paypal.com/braintree/docs/reference/general/best-practices/node covers response-code handling, SDK versions, timeout recovery, TLS and browser testing.

**PASS**  What can trigger Quirks Mode in the guide and what does the example establish?

Invalid HTML syntax can trigger Internet Explorer Quirks Mode, an unreliable legacy parsing mode unsupported by the JavaScript SDK. Use W3C-compliant DOCTYPE declarations and review HTML syntax. September gave Drop-in UI failing to appear as a possible consequence. December removes that example while retaining the warning and prevention guidance. The omission establishes no change in Drop-in behavior or support.

[node-2026-12-26.md](../../../../raw/braintree/docs/reference/general/best-practices/node-2026-12-26.md#L1) lines 1, 2, 7, 29, 42, 45, 47, 50, 62, 110, 112, 114, 135, 137, 176, 178 · [node-2026-09-16.md](../../../../raw/braintree/docs/reference/general/best-practices/node-2026-09-16.md#L45) lines 45, 47

### 44. Braintree Level 2 and 3 Required Fields (Node.js)

[braintree-server-sdk](../../../../wiki/concepts/braintree-server-sdk.md) → [source-braintree-docs-reference-general-level-2-and-3-processing-required-fields-node](../../../../wiki/sources/braintree/source-braintree-docs-reference-general-level-2-and-3-processing-required-fields-node.md)

**PASS**  Where can I find the December Braintree guide for Level 2 and 3 Required Fields (Node.js) and which task or decision does it cover?

Find Braintree Level 2 and 3 Required Fields (Node.js) through [[braintree-index]] or [[braintree-server-sdk]] → [[source-braintree-docs-reference-general-level-2-and-3-processing-required-fields-node]]. The December 26 guide at https://developer.paypal.com/braintree/docs/reference/general/level-2-and-3-processing/required-fields/node covers supplying and validating transaction data. Level 3 requires Level 2 data, additional fields and line items. Settlement-time submission requires internal approval, replaces all sale-time Level 2 and 3 data, and is recommended as an alternative to sale-time submission. Blank field lists prevent establishing a complete field contract.

**PASS**  How do processors check line item totals and what does the page say about discrepancies?

Each processor checks that line-item totals reconcile with the root transaction amount. A discrepancy may cause a decline. September showed a discounted line-total formula in US Visa CEDP guidance. December explicitly says Visa line totals should equal quantity × unit amount minus item discount, with the transaction total equal to summed line totals plus tax, shipping and shipping tax minus transaction discount. December adds that Mastercard line totals can equal quantity × unit amount alone. EU and UK transactions with nonzero shipping and zero shipping tax may be rejected. Separately, the guide limits Level 3 or line-item validation errors to out-of-bounds format or length.

[node-2026-12-26.md](../../../../raw/braintree/docs/reference/general/level-2-and-3-processing/required-fields/node-2026-12-26.md#L1) lines 1, 2, 7, 19, 22, 23, 36, 39, 40, 58, 63, 64, 65, 75, 84, 100, 102, 104, 106, 108, 110, 112, 242, 244, 246, 251, 325 · [node-2026-09-16.md](../../../../raw/braintree/docs/reference/general/level-2-and-3-processing/required-fields/node-2026-09-16.md#L100) lines 100, 102, 104, 106

### 45. Braintree Drop-in UI Overview

[braintree-web-drop-in](../../../../wiki/concepts/braintree-web-drop-in.md) → [source-braintree-docs-start-drop-in](../../../../wiki/sources/braintree/source-braintree-docs-start-drop-in.md)

**PASS**  Where can I find the December Braintree guide for Drop-in UI Overview and which task or decision does it cover?

Find Braintree Drop-in UI Overview through [[braintree-index]] or [[braintree-web-drop-in]] → [[source-braintree-docs-start-drop-in]]. The December 26 landing page at https://developer.paypal.com/braintree/docs/start/drop-in covers choosing and integrating a customizable checkout UI, client SDK collection of payment details, server SDK gateway requests, alternatives and migration planning.

**PASS**  How has the list of SDK migration destinations changed and what lifecycle warning accompanies it?

September 16 directed migration only to the Braintree iOS SDK. December 26 retains iOS and adds Android and JavaScript. Both website captures warn that Drop-in becomes deprecated October 1, 2026, with no further features, improvements or bug fixes. Payment processing remains supported until October 1, 2027, when the SDK becomes unsupported, Braintree assistance ends and processing may be suspended at any time. The guide urges prompt migration for continued processing, updates, security fixes and support. These dates describe the website notices only.

[drop-in-2026-12-26.md](../../../../raw/braintree/docs/start/drop-in-2026-12-26.md#L1) lines 1, 2, 7, 14, 17, 18, 20, 22, 26, 31, 36, 41, 59, 61, 63, 72, 73, 76 · [drop-in-2026-09-16.md](../../../../raw/braintree/docs/start/drop-in-2026-09-16.md#L17) lines 17, 18, 20, 22
