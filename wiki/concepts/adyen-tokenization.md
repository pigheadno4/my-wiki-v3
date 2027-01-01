---
title: "Adyen Tokenization"
type: concept
category: technology
tags: [adyen, tokenization, recurring-payments, stored-payment-methods]
---

## Definition

Adyen tokenization replaces sensitive payment details with a token. The 2026-09-15 guide calls Tokenize an Adyen Uplift module. With shopper consent, Adyen stores the details in the Adyen Vault; the merchant uses the token for later one-click, subscription, or non-fixed-schedule payments. Sessions and Advanced are distinct server-side implementation routes, and a Sessions integration still uses `/payments` for shopper-not-present token payments. [[source-adyen-docs-online-payments-tokenization]]

## Scope boundaries

A token must be associated with a shopper-unique reference. References and tokens are limited to one merchant account by default; cross-merchant-account sharing requires Support-enabled Token Groups. Collecting raw card data requires full PCI DSS compliance. The documentation snapshot does not prove current eligibility, enablement, compliance status, payment-method availability, or successful execution.

## December 27, 2026 guide revisions

> [!warning] Contradiction
> For recurring contracts imported from another provider, the September 15 guide required a PayPal `BillingAgreementId`. The December 27 table accepts `PaypalVaultId` as an alternative. Supply each when the other is absent. The separate third-party payout instructions still call for all listed PayPal fields, leaving their interaction with the conditional entries unresolved. [[source-adyen-docs-development-resources-migrating-payment-data-import-payment-details-for-recurring-payments]]

> [!warning] Contradiction
> **Wallet scope.** September did not address these wallets in the reuse guide. December excludes one-click payments with Apple Pay, Google Pay and Samsung Pay using Adyen-stored tokens. The tokens remain usable for subscriptions and unscheduled card-on-file charges through `/payments`, even when created through `/sessions`. [[source-adyen-docs-online-payments-tokenization-make-token-payments]]
>
> **SDK and method scope.** In the Android Advanced Card Component, the instructions say to display the storage switch with `setShowStorePaymentField(true)` while the Kotlin example hides it with `false`. For BLIK One Click on Web Components, contact BLIK for certification and enablement before implementation. Initial consent and returning use are distinct steps. [[source-adyen-docs-payment-methods-cards-android-component]] [[source-adyen-docs-payment-methods-blik-web-component]]
>
> **Deletion.** December adds `POST /storedPaymentMethods/batchDelete` from Checkout API v72 for all tokens for one shopper. List the stored methods again later for a pending result. After deletion, remove remaining shopper details from merchant servers. [[source-adyen-docs-online-payments-tokenization-managing-tokens]]

> [!warning] Contradiction
> **Stored Canadian PAD accounts in Web Drop-in.** December requires a disclaimer linking to the PAD agreement in both Sessions and Advanced, including for stored accounts. The form can work without the disclaimer and a checkbox-only example omits it. The optional save-details checkbox does not satisfy that requirement. September’s Sessions instructions required no PAD-specific configuration. [[source-adyen-docs-payment-methods-pad-web-drop-in]]

> [!warning] Contradiction
> **GoPay API-only subscriptions.** September’s Java and C# examples use GoPay wallet details and IDR. In December the latest Java and C# examples reference ACH, even though curl and Python still use `gopay_wallet` and IDR. The examples do not demonstrate a switch to ACH. [[source-adyen-docs-payment-methods-gopay-api-only]]

**From an in-person payment to a later Checkout charge.** Obtain the shopper’s consent for the intended future payments. For the initial Terminal API payment, both captures prohibit personal information in the case-sensitive `shopperReference`. Where PSD2 applies, the guide requires initial authentication. Its usual PIN step has specific exceptions for wallets with built-in password or biometric authentication and contactless payments below the CVM limit. The earlier wiki summary described those exceptions too broadly.

Keep the payment-method token with its original shopper reference. `PaymentToken.TokenValue` is a recognition alias. For the later charge, the merchant sends Checkout `POST /payments` directly to Adyen’s back end with an API key, the saved payment-method token and the original shopper reference. This bypasses the terminal and its cloud endpoint. December explicitly covers recurring and card-on-file charges and adds a receipt instruction. After confirming that `resultCode` is `Authorised`, the merchant sends the shopper a receipt because the terminal does not print one for this charge, even at the point of sale. September’s wording alone cannot date the start of support. See [[source-adyen-docs-point-of-sale-recurring-payments]].

> [!warning] Contradiction
> **Forwarding.** The wiki found a change in the Checkout v72 TEST `POST /forward` reference. September 15 required `shopperReference` unconditionally. December 27 marks the field optional but requires it unless forwarding a PAN with `options.tokenize` set to false, the documented default. The earlier wiki also described the test dry run too broadly. On both dates `options.dryRun=true` in test returns a copy of Adyen’s outgoing third-party request and masks sensitive information in the response. [[source-adyen-api-explorer-checkout-latest-post-forward]]
>
> **Node `32.3.0` still types `shopperReference` as required** even for that REST exception. Its `RecurringApi.forward` result can report `accountUpdate.result` (pilot in the December guide) and `networkToken.swapped`: true means a network token, false means PAN fallback, and absence proves neither. These are outcomes, not options that guarantee a swap. [[source-github-adyen-node-api-library]]

**Node payment tokens.** In `32.3.0`, `opi.includeTransToken` requests an OPI transaction token when the payment creates a stored method. Do not substitute it for `storedPaymentMethodId`. For UPI, `TokenMandate.previousMandateId` preserves the prior mandate number after a move. `purposeCode` distinguishes the registering provider only (`14`) from any provider (`AZ`). [[adyen-node-api-library]] · [[source-github-adyen-node-api-library]]
>
> **Listing stored methods.** Both introductions refer to a shopper identifier in the path. The wiki found no placeholder in `GET /storedPaymentMethods` and the table lists `shopperReference` as a query parameter. An optional `billingAddress` still requires `stateOrProvince` for the US and Canada despite the field’s optional marker. [[source-adyen-api-explorer-checkout-latest-get-storedpaymentmethods]]
>
> **Creating stored methods.** The October wiki implied a single resource. Both POST 201 descriptions allow one or more new resources and mark `id` optional. The wiki found that the table describes two digits for `expiryYear` while the examples show 2030. Both GET and POST tables describe `holderName` as a payment method code despite examples showing a person’s name. The examples do not resolve these discrepancies. [[source-adyen-api-explorer-checkout-latest-post-storedpaymentmethods]] [[source-adyen-api-explorer-checkout-latest-get-storedpaymentmethods]]

The December GET and POST references for `/storedPaymentMethods` explicitly require the **API tokenise payment details** role. September did not specify that role. This does not date a permissions change. [[source-adyen-api-explorer-checkout-latest-get-storedpaymentmethods]] [[source-adyen-api-explorer-checkout-latest-post-storedpaymentmethods]]

## Sources

- [[source-adyen-api-explorer-checkout-latest-delete-storedpaymentmethods-storedpaymentmethodid]] — 2026-11-02-captured Checkout API v72 test-server reference for deleting one stored-payment-method token by ID, with merchant/shopper query identity, required credential role and HTTP `204` request status.


- [[source-adyen-api-explorer-tokenization-webhooks-latest-post-recurring-token-disabled]] — 2026-09-15-captured `recurring.token.disabled` incoming token lifecycle event, with merchant/shopper/stored-method identity and 2xx receiver acceptance; disablement can follow stored-detail deletion or third-party action.


- [[source-adyen-api-explorer-tokenization-webhooks-latest-post-recurring-token-updated]] — 2026-09-15-captured stored-token update webhook reference, including merchant/shopper/token and event identities, network-origin possibility and any-2xx receiver acceptance; it is not a payment-result contract.


- [[source-adyen-api-explorer-tokenization-webhooks-latest-post-recurring-token-created]] — 2026-09-15-captured incoming `recurring.token.created` event contract for stored-method token, shopper/merchant and event identifiers, with any-`2xx` receiver acceptance separate from later token use or payment outcome.


- [[source-adyen-api-explorer-tokenization-webhooks-latest-post-recurring-token-alreadyexisting]] — 2026-09-15-captured Tokenization webhook reference for an attempted create/update whose details match an existing token, including token/event identifiers and receiver acceptance.


- [[source-adyen-api-explorer-tokenization-webhooks-latest-overview]] — 2026-09-15-captured Tokenization webhooks v1 endpoint directory for four token lifecycle event names; payload and delivery rules are outside this overview.


- [[source-adyen-api-explorer-webhooks-latest-post-recurring-contract]] — 2026-09-15-captured `Webhooks/latest` RECURRING_CONTRACT creation event: Customer Area enablement, `originalPsp` for the initial payment versus token-valued `pspReference`, and HTTP receipt separate from later recurring payment outcome.


- [[source-adyen-api-explorer-recurring-latest-post-disable]] — 2026-09-15-captured inactive Classic Recurring API v68 test-server disable reference for shopper-scoped specific-detail versus all-details selection and response; its source flags the linked guide's contradictory all-details example.


- [[source-adyen-api-explorer-recurring-latest-post-scheduleaccountupdater]] — 2026-09-15-captured Recurring API TEST v68 `POST /scheduleAccountUpdater` scheduling contract for card data or shopper and recurring-detail references; the source flags conflicting card-field requiredness and separates scheduling from completed updates.


- [[source-adyen-api-explorer-recurring-latest-post-notifyshopper]] — 2026-09-15 Recurring API v68 POST /notifyShopper reference for India local-acquiring pre-debit notification request, shopper/token identifiers and downstream request reference; notification response is not payment outcome.


- [[source-adyen-api-explorer-recurring-latest-post-listrecurringdetails]] — 2026-09-15-captured Recurring API v68 test-server reference for shopper-scoped legacy recurring-detail lookup, optional contract matching and returned recurring-detail identifiers; lookup is separate from authorization.


- [[source-adyen-api-explorer-recurring-latest-post-disablepermit]] — 2026-09-15-captured Recurring API v68 `POST /disablePermit` reference for a permit linked to a recurring-detail reference; response fields describe the disable request without specifying propagation or payment outcome.


- [[source-adyen-api-explorer-recurring-latest-post-createpermit]] — 2026-09-15-captured Recurring API v68 POST /createPermit reference for permits linked to a recurring contract, optional partner/shared models and restrictions, and optional permit-token results.


- [[source-adyen-api-explorer-recurring-latest-overview]] — Captured legacy Recurring API v68 overview for token management, authentication, test/live URL patterns and endpoint directory; it recommends Checkout recurring endpoints when possible (2026-09-15).


- [[source-adyen-api-explorer-checkout-latest-post-forward]] — 2026-12-27 · The 2026-12-27 Checkout API Explorer documents POST /forward on the v72 test server for merchants asking Adyen to forward stored card details or network tokens to a specified third-party API and return its reply.


- [[source-adyen-api-explorer-checkout-latest-post-storedpaymentmethods]] — 2026-12-27 · The December 27, 2026 Adyen Checkout API Explorer documents the v72 test-server POST /storedPaymentMethods request and 201 response for creating a shopper’s stored payment method token.


- [[source-adyen-api-explorer-checkout-latest-get-storedpaymentmethods]] — 2026-12-27 · The 2026-12-27 Checkout API v72 test-server reference documents GET /storedPaymentMethods for merchants retrieving a shopper’s available stored-payment tokens and summaries.


- [[source-adyen-docs-payment-methods-eps-react-native-component]] — EPS React Native Components guide's SEPA Direct Debit recurring-token path after initial settlement, with permission recommendation and later stored-ID/ContAuth fields (2026-09-15).


- [[source-adyen-docs-payment-methods-eps-flutter-drop-in]] — EPS Flutter Drop-in guide's SEPA Direct Debit recurring-token path after initial settlement, with permission recommendation and later stored-ID/ContAuth fields (2026-09-15).


- [[source-adyen-docs-payment-methods-eps-web-component]] — EPS Web Component guide's SEPA Direct Debit recurring-token path after initial settlement, with shopper-permission recommendation and later stored-ID/ContAuth fields (2026-09-15).


- [[source-adyen-docs-payment-methods-bancontact-bancontact-card-ios-drop-in]] — WIP-gated Bancontact card iOS Drop-in recurring, with token-created webhook after settlement and later stored-ID/ContAuth server payments (2026-09-15).


- [[source-adyen-docs-payment-methods-bancontact-bancontact-card-android-component-earlier-versions]] — Bancontact WIP-only recurring token creation after initial settlement and later stored-ID/ContAuth use; requires signup, eligibility and amount limits (2026-09-15 v4 guide).


- [[source-adyen-docs-payment-methods-bancontact-bancontact-mobile-android-drop-in-earlier-versions]] — Bancontact mobile WIP-gated recurring: initial SCA/consent, token webhook after settlement and later `bcmc_mobile` stored-ID/ContAuth payments, subject to signup/limits (v4 guide).


- [[source-adyen-docs-payment-methods-pad-web-drop-in]] — 2026-12-27 · The 2026-12-27 Pre-Authorized Debit Canada Web Drop-in guide covers agreement display and recurring payments in Sessions and Advanced flows.


- [[source-adyen-docs-payment-methods-pad-api-only]] — 2026-09-15 PAD initial-payment token fields, conditional token response, mandatory shopper agreement and later recurring-token route; initial `Authorised` remains bank-pending.


- [[source-adyen-docs-payment-methods-bacs-api-only]] — 2026-09-15 BACS API-only `/payments` shopper-reference/storage-flag token step, conditional `recurring.token.created` receipt and later `ContAuth` reuse; notice and funds outcomes remain source-qualified.


- [[source-adyen-docs-payment-methods-ach-direct-debit-verification-with-giact]] — 2026-12-27 · Adyen’s 2026-12-27 ACH Direct Debit giact gVERIFY guide describes configured zero amount validation regardless of shopperInteraction or SEC code without explicitly confirming Drop-in or Components eligibility.


- [[source-adyen-docs-payment-methods-bacs-ios-drop-in]] — 2026-09-15 BACS iOS Drop-in initial `/payments` token fields, `recurring.token.created` ID and later stored-method `ContAuth` reuse; notice and `Received` limitations stay in source.


- [[source-adyen-docs-payment-methods-bacs-react-native-drop-in]] — 2026-09-15 BACS React Native Drop-in `/payments` token creation with shopper reference/storage flag, `recurring.token.created` ID and later `ContAuth` reuse; notice and webhook outcome remain source-qualified.


- [[source-adyen-docs-payment-methods-bacs-flutter-drop-in]] — BACS Flutter Drop-in initial `/payments` tokenization and recurring reuse; explicit permission is strongly recommended and changed date/amount requires advance notice per captured guide (2026-09-15).


- [[source-adyen-docs-payment-methods-bacs-web-component]] — BACS Web Component recurring-token creation/reuse through `/payments`; explicit permission is strongly recommended and changed collection date/amount requires advance notice per captured guide (2026-09-15).


- [[source-adyen-docs-payment-methods-sepa-direct-debit-ios-drop-in]] — 2026-09-15 iOS Drop-in guide for SEPA token-creation webhook and shopper-absent Subscription/UnscheduledCardOnFile `/payments` reuse; consent and mandate are separately qualified.


- [[source-adyen-docs-payment-methods-bacs-ios-component]] — 2026-09-15 BACS iOS Components initial `/payments` token fields, `recurring.token.created` ID and later stored-method `ContAuth` reuse; notice and Received limitations remain in source.


- [[source-adyen-docs-payment-methods-sepa-direct-debit-api-only]] — 2026-09-15 API-only SEPA token-creation webhook and shopper-absent Subscription/UnscheduledCardOnFile stored-method `/payments` reuse; permission recommendation and mandate duties are source-qualified.


- [[source-adyen-docs-payment-methods-sepa-direct-debit-web-component]] — 2026-09-15 Web Components guide for SEPA token creation webhook and shopper-absent Subscription/UnscheduledCardOnFile `/payments` reuse; source qualifies consent advice and mandate requirements.


- [[source-adyen-docs-payment-methods-sepa-direct-debit-react-native-drop-in]] — 2026-09-15 React Native Drop-in SEPA token-creation webhook and shopper-absent Subscription/UnscheduledCardOnFile `/payments` reuse; explicit permission is recommended here, while mandate requirements are in the method overview.


- [[source-adyen-docs-payment-methods-sepa-direct-debit-flutter-drop-in]] — Flutter Drop-in SEPA token creation through standard fields, lifecycle webhook and shopper-absent Subscription/UnscheduledCardOnFile reuse; explicit permission is strongly recommended, with sample limits in source (2026-09-15).


- [[source-adyen-docs-payment-methods-sepa-direct-debit-web-drop-in]] — Web Drop-in SEPA token creation and shopper-absent Subscription/UnscheduledCardOnFile stored-method reuse, with explicit-permission recommendation (2026-09-15 capture).


- [[source-adyen-docs-payment-methods-sepa-direct-debit-ios-component]] — iOS Components SEPA token creation via standard `/sessions` or `/payments` fields, lifecycle webhook, and shopper-absent Subscription/UnscheduledCardOnFile reuse; explicit permission is strongly recommended, not an asserted mandate rule here.


- [[source-adyen-docs-payment-methods-twint-flutter-component]] — TWINT Flutter Components `/payments` token-creation fields, `recurring.token.created` webhook and Subscription/UnscheduledCardOnFile `ContAuth` reuse; consent/outcome proof remains outside this guide.


- [[source-adyen-docs-payment-methods-twint-ios-drop-in]] — 2026-12-27 · The 2026-12-27 TWINT iOS Drop-in guide covers callback configuration and recurring payments for existing Sessions and Advanced integrations.


- [[source-adyen-docs-payment-methods-twint-ios-component]] — 2026-12-27 · The 2026-12-27 Adyen guide covers adding TWINT to iOS Components with Sessions or Advanced flow, including callback configuration and recurring payments.


- [[source-adyen-docs-payment-methods-pay-by-bank-us-ios-drop-in]] — iOS Drop-in guide notes recurring tokenization and strongly recommends explicit shopper permission; creation and reuse steps are delegated to the general guide (2026-09-15 capture).


- [[source-adyen-docs-payment-methods-pay-by-bank-us-web-drop-in]] — 2026-12-27 · The 2026-12-27 Pay by Bank (US) Web Drop-in guide covers Sessions and Advanced integration and the payment-terms disclaimer for new and stored bank accounts.


- [[source-adyen-docs-payment-methods-pay-by-bank-us-web-component]] — 2026-12-27 · The 2026-12-27 Pay by Bank (US) Web Component guide covers Sessions and Advanced integration, including payment terms for new and stored bank accounts.


- [[source-adyen-docs-payment-methods-twint-android-drop-in]] — TWINT Android Drop-in token-creation webhook and Subscription/UnscheduledCardOnFile `ContAuth` reuse, plus distinct Sessions/Advanced stored-method UI steps; source preserves `storedPaymentMethodMode` spelling caveat.


- [[source-adyen-docs-payment-methods-twint-android-component]] — TWINT Android Components token creation, recurring.token.created lifecycle and Subscription/UnscheduledCardOnFile ContAuth reuse with separate stored-method display paths; source flags a Sessions field spelling (2026-09-15).


- [[source-adyen-docs-payment-methods-blik-ios-drop-in]] — BLIK iOS guide's OneClick consent fields and `recurring.token.created` notification for later no-code use; the source does not provide a complete reuse request and the BLIK overview marks recurring unsupported.


- [[source-adyen-docs-payment-methods-blik-web-component]] — 2026-12-27 · The December 27, 2026 BLIK Web Component guide covers code payments and One Click enrollment, saved-account checkout and token removal.


- [[source-adyen-docs-payment-methods-gopay-api-only]] — 2026-12-27 · The 2026-12-27 GoPay API-only Advanced guide covers Indonesian redirect payments, recurring payments and integration testing.


- [[source-adyen-docs-payment-methods-ideal-ios-drop-in]] — iDEAL | Wero iOS Drop-in guide routes recurring payments through SEPA Direct Debit `recurring.token.created` and shopper-absent Subscription or UnscheduledCardOnFile reuse; `Received` requires webhook outcome tracking.


- [[source-adyen-docs-payment-methods-ideal-flutter-component]] — Flutter iDEAL | Wero guide's separate SEPA Direct Debit token route for shopper-absent Subscription or UnscheduledCardOnFile payments, with webhook-qualified result (2026-09-15 snapshot).


- [[source-adyen-docs-payment-methods-ideal-react-native-drop-in]] — 2026-09-15 React Native Drop-in guide's SEPA Direct Debit token route for shopper-absent Subscription or UnscheduledCardOnFile payments; `Received` and request-example limits remain in the source.


- [[source-adyen-docs-payment-methods-ideal-web-drop-in]] — 2026-09-15 iDEAL | Wero Web Drop-in recurring route through SEPA Direct Debit token creation and shopper-absent stored-method payments; sample-field caveat in source.


- [[source-adyen-docs-payment-methods-gopay-android-drop-in]] — GoPay Android Drop-in token route: initial `/payments` fields, token webhook after settlement, then separate Subscription and shopper-PIN CardOnFile flows (2026-09-15 snapshot).


- [[source-adyen-docs-payment-methods-gopay-flutter-component]] — 2026-09-15 GoPay Flutter Components guide for post-settlement token webhook, later Subscription ContAuth and shopper-PIN CardOnFile redirect/details route; sample limitations remain in source.


- [[source-adyen-docs-payment-methods-gopay-react-native-drop-in]] — 2026-09-15 GoPay React Native Drop-in guide for post-settlement token webhook, later Subscription ContAuth and shopper-PIN CardOnFile redirect/details route; request examples need source-qualified reading.


- [[source-adyen-docs-payment-methods-ideal-web-component]] — 2026-09-15 Web Components iDEAL | Wero recurring route through SEPA Direct Debit token creation and shopper-absent stored-method payments.


- [[source-adyen-docs-payment-methods-gopay-android-component]] — GoPay Android Components token path: initial-payment settlement precedes `recurring.token.created`; later Subscription token payments differ from CardOnFile PIN-challenge redirects.


- [[source-adyen-docs-payment-methods-gopay-web-component]] — GoPay Web Components token route: initial `/payments` fields, token webhook after settlement, and separate later Subscription and PIN-redirect CardOnFile flows (2026-09-15 snapshot).


- [[source-adyen-docs-payment-methods-ideal-ios-component]] — 2026-09-15 iDEAL | Wero iOS guide's separate SEPA Direct Debit token route for shopper-absent Subscription or UnscheduledCardOnFile payments; token/result and sample boundaries remain in the source.


- [[source-adyen-docs-payment-methods-ideal-android-component]] — 2026-09-15 Android Components guide for iDEAL | Wero recurring through SEPA Direct Debit token creation and shopper-absent Subscription/UnscheduledCardOnFile payments; `Received` still needs webhook outcome.


- [[source-adyen-docs-payment-methods-gcash-api-only]] — 2026-12-27 · The 2026-12-27 Adyen GCash API-only Advanced guide covers redirect payments, recurring tokens and the distinction between simulated and direct testing.


- [[source-adyen-docs-payment-methods-dana-flutter-component]] — DANA Flutter Components recurring route: initial settlement precedes recurring.token.created, then stored-method ContAuth and interval-specific processing-model requests; base no-extra-fields wording excludes recurring.


- [[source-adyen-docs-payment-methods-gcash-web-drop-in]] — GCash Web Drop-in guide for `/payments` token fields, settlement-gated recurring-token webhook and subsequent stored-method requests (2026-09-15 snapshot).


- [[source-adyen-docs-payment-methods-momo-wallet-ios-drop-in]] — MoMo iOS Drop-in recurring-token creation, settlement-gated lifecycle webhook and later ContAuth token payment route (2026-09-15 snapshot).


- [[source-adyen-docs-payment-methods-dana-web-component]] — DANA Web Component recurring route: settled initial payment precedes recurring.token.created, then specified stored-method ContAuth requests; base no-extra-fields claim excludes recurring.


- [[source-adyen-docs-payment-methods-gcash-ios-component]] — GCash iOS Components Sessions/Advanced guide with `/payments` token-creation fields, settlement-gated `recurring.token.created` webhook and subsequent stored-method requests (2026-09-15 snapshot).


- [[source-adyen-docs-payment-methods-dana-android-component]] — DANA Android Component recurring route: token ID arrives by recurring.token.created after initial settlement, then specified ContAuth Subscription or UnscheduledCardOnFile payments; examples vary.


- [[source-adyen-docs-payment-methods-upi-upi-autopay-web]] — 2026-09-15 UPI Autopay Web signup and mandate-display guide for Web SDK v6.22.0, Sessions/Advanced mandate fields, Collect/QR/Intent and test/live gates; full recurring backend remains in the API-only guide and examples omit prose-listed fields.


- [[source-adyen-docs-payment-methods-kakaopay-android-component]] — KakaoPay Android Component recurring route: shopper confirms, token ID arrives in recurring.token.created after initial settlement, then specified ContAuth token payments; request examples vary.


- [[source-adyen-docs-payment-methods-upi-upi-autopay-api-only]] — 2026-12-27 · The 2026-12-27 Adyen UPI Autopay API-only guide covers shopper-approved mandates and recurring payments using stored payment details.


- [[source-adyen-docs-payment-methods-cards-cards-recurring-india]] — 2021-modified India locally acquired recurring-card guide for issuer mandate, pre-debit notification and later token charge; mixed v66/v72 examples, later 48-hour cooling guidance and broad /disable omission effect are qualified in the source.


- [[source-adyen-docs-payment-methods-cards-flutter-drop-in]] — 2026-09-15 Flutter card Drop-in Sessions/Advanced token creation and one-click, subscription and unscheduled examples; explicit-permission advice and storage-setting/mode conflicts remain source-qualified.


- [[source-adyen-docs-payment-methods-cards-android-component]] — 2026-12-27 · The December 27, 2026 Adyen Android Card Component v5.0.0+ guide covers Sessions and Advanced card acceptance and tokenization.


- [[source-adyen-docs-standard-integration-drop-in-tokenization]] — 2026-09-15 Standard Drop-in shopper-consented token creation and one-click CardOnFile reuse via Sessions/webhooks, with recurring-role/method gates, zero-value limits and unresolved Ecommerce-versus-ContAuth one-click example.


- [[source-adyen-docs-standard-integration-hosted-checkout-tokenization]] — 2026-09-15 Standard Hosted Checkout CardOnFile token creation and shopper-initiated reuse guide, including consent, lifecycle-webhook token receipt, zero-value limits and an unresolved Ecommerce-versus-ContAuth one-click example conflict.


- [[source-adyen-docs-development-resources-migrating-payment-data]] — 2026-09-15 capture of a 2019-modified, provider-assisted old-PSP data/card migration overview covering shopper-reference mapping, encrypted transfer and staged recurring-charge cutover.


- [[source-adyen-docs-development-resources-data-protection-api]] — 2026-09-15 Data Protection API guide for payment-reference-scoped shopper erasure requests, asynchronous acceptance and recurring-transaction force flag; separate from Checkout stored-token deletion.


- [[source-adyen-docs-online-payments-classic-integrations-classic-api-integration-tokenization-authorise-using-details-stored-with-a-third-party]] — inactive Classic authorisation guide for initial and subsequent card payments using details stored by a third party, with Ecommerce/ContAuth and fixed-schedule distinctions (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-online-payments-classic-integrations-classic-api-integration-tokenization-disable-stored-details]] — inactive Classic `/disable` guide for one stored detail versus all shopper details, with an all-details example that conflicts with its selector prose (2026-09-15 webpage snapshot).


- [[source-adyen-docs-online-payments-classic-integrations-classic-api-integration-tokenization]] — 2019-modified Classic recurring-contract overview for shopper/merchant identity, 16-character detail references, one-click versus subscription descriptions, cross-account qualification, and inactive endpoint scope (2026-09-15 snapshot).


- [[source-adyen-docs-online-payments-classic-integrations-classic-api-integration-tokenization-retrieve-stored-details]] — inactive Classic Recurring API `/listRecurringDetails` guide for shopper-scoped stored-detail lookup and `recurringDetailReference` response cases (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-online-payments-classic-integrations-classic-api-integration-tokenization-update-stored-details]] — 2026-09-15 inactive Classic API guide for updating stored credit-card details on a successful recurring `/authorise`, with old-reference invalidation and separate retrieval of the new reference.


- [[source-adyen-docs-online-payments-classic-integrations-classic-api-integration-tokenization-authorise-a-recurring-payment]] — inactive Classic `/authorise` guide for subsequent stored-detail one-click `CardOnFile` versus recurring `Subscription` requests (2026-09-15 webpage snapshot).


- [[source-adyen-docs-online-payments-classic-integrations-classic-api-integration-tokenization-store-payment-details]] — inactive Classic `/authorise` guide for storing a shopper-linked recurring detail after successful payment and selecting it for later use (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-point-of-sale-recurring-payments]] — 2026-12-27 · Adyen’s December 27, 2026 guide covers consented Terminal API point-of-sale tokenization and subsequent online Checkout charges using the saved payment method.


- [[source-adyen-docs-online-payments-account-updater-batch-account-updater]] — Adyen Batch Account Updater guide (webpage snapshot, 2026-09-15) for SFTP or scheduled single-card requests, encrypted batch result files, and follow-up stored-card actions.


- [[source-adyen-docs-online-payments-account-updater-real-time-account-updater]] — Adyen Real Time Account Updater guide for eligible in-processing card updates and retry, optional response data, statuses, and test scenarios (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-development-resources-migrating-payment-data-import-payment-details-for-recurring-payments]] — 2026-12-27 · Adyen’s 2026-12-27 guide covers encrypted CSV imports of recurring payment details from another provider and interpretation of migration results.


- [[source-adyen-docs-online-payments-tokenization-forward-payment-details]] — 2026-09-15 Adyen webpage guide to Checkout API v70-or-later forwarding of stored card details or network tokens to a PCI-compliant third party, including setup and fallback conditions.


- [[source-adyen-docs-online-payments-account-updater]] — 2026-09-15 Adyen webpage overview of Account Updater as a tokenization extension, distinguishing synchronous Real Time payment processing from asynchronous merchant-file Batch updates.


- [[source-adyen-docs-development-resources-testing-tokenization]] — 2026-09-15 pre-live test guide for one-off CardOnFile and optional Subscription token storage/reuse, stored-detail update and removal routes, and Real Time Account Updater fixtures; preserves the Step 4 one-off/subscription wording conflict and PCI/encrypted-test credential boundary

- [[source-adyen-docs-online-payments-tokenization-managing-tokens]] — 2026-12-27 · Adyen’s December 27, 2026 Checkout API guide covers online payment token management, including single-token deletion and shopper-wide deletion on v72 or later.

- [[source-adyen-docs-online-payments-tokenization-make-token-payments]] — 2026-12-27 · Adyen’s online payments guide covers stored-token reuse for eligible shopper-initiated one-click checkout and merchant-initiated subscription or unscheduled card-on-file payments.

- [[source-adyen-docs-online-payments-tokenization-create-tokens]] — Adyen guide to creating online-payment tokens, including consent, endpoint and API-version choices, authorization and webhook timing, SCA, and import conditions (webpage snapshot, 2026-09-15)

- [[source-adyen-docs-online-payments-tokenization]] — 2026-12-27 · Adyen’s 2026-12-27 online payments tokenization guide covers recurring payments through Sessions and Advanced, including wallet restrictions on one-click checkout.
