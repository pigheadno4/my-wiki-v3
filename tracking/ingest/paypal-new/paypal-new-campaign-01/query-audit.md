# P01 retrieval audit

Each group received up to three assigned guides and both dated versions with two fixed questions per capture. The audit used the installed pages and verified evidence. It measures assisted retrieval on the named documents.

All routes start at [the root index](../../../../wiki/index.md) and continue through [the PayPal index](../../../../wiki/paypal-index.md). For a curated guide the next steps are the reciprocal concept and source. Direct references lead straight to the raw file. For every page the coordinator checked the SDK, URL, hash and sibling filenames. The input records list related sources and additional evidence. The primary December 26 capture was read in full, with representative line numbers recorded for each pair.

## Positions 1–3

[Route and search evidence](queries/q01-03/6812cfcce070/input.json) · [Audit responses](queries/q01-03/6812cfcce070/answer.json)

### 1. PayPal developer portal · Save cards with the Orders API

[paypal-vault](../../../../wiki/concepts/paypal-vault.md) → [source-paypal-portal-api-orders-v2-save-with-purchase-cards](../../../../wiki/sources/paypal/source-paypal-portal-api-orders-v2-save-with-purchase-cards.md)

**PASS**  Which December 26 PayPal developer portal route covers Save cards with the Orders API and what is its scope?

[[paypal-vault]] → [[source-paypal-portal-api-orders-v2-save-with-purchase-cards]] → https://developer.paypal.com/api/orders-v2/save-with-purchase/cards. The December 26, 2026 guide covers saving credit or debit cards during checkout through Orders v2 for subsequent or recurring payments in 35 listed markets. Orders supports saving PayPal and cards only. Merchants need an existing Expanded Checkout integration and PayPal approval for card processing. Direct card submission requires PCI SAQ D despite the opening SAQ A wording. The eligibility review described concerns PayPal Wallets and Venmo. Enable vaulting for sandbox and production, although this guide provides detailed dashboard instructions only for sandbox.

**PASS**  How does the card become reusable and what proves vaulting is complete?

When the payer elects to save the card, PayPal creates a customer record for a first-time payer, encrypts the payment information and stores it in a vault accessible only to the billing agreement holder. Retain the PayPal customer ID and include the payment source, customer ID and save instruction in the Orders flow. Request payment_source.card.attributes.vault.store_in_vault = ON_SUCCESS. For 3D Secure, use payment_source.card.attributes.verification.method with SCA_ALWAYS or SCA_WHEN_REQUIRED and handle PAYER_ACTION_REQUIRED when triggered. Orders v2 interacts with Vault v3 during authorization or capture. A vault.status of VAULTED with payment_source.card.attributes.vault.id confirms completion. Store that ID as the reusable payment method token. A successful payment or COMPLETED order alone does not establish vaulting. If vault.status is APPROVED, saving continues asynchronously without requiring the payer to remain present. Subscribe to VAULT.PAYMENT-TOKEN.CREATED and obtain the completed vault ID from resource.id. The separate resource.customer.id identifies the PayPal customer. Use the saved token in subsequent Orders requests.

[cards-2026-12-26.md](../../../../raw/paypal-new/api/orders-v2/save-with-purchase/cards-2026-12-26.md#L10) lines 10, 14, 16, 18, 70, 74, 75, 77, 81, 84, 85, 86, 87, 96, 101, 103, 109, 110, 114, 116, 143, 146, 164, 166, 171, 178, 180, 182, 268, 270, 274, 276, 297, 299, 301, 328, 363, 367 · [July version](../../../../raw/paypal-new/api/orders-v2/save-with-purchase/cards-2026-07-15.md) · [Related save-payment-methods-2026-12-26.md](../../../../raw/paypal-new/api/save-with-purchase/save-payment-methods-2026-12-26.md)

### 2. PayPal developer portal · Save cards with the Payment Method Tokens API

[paypal-vault](../../../../wiki/concepts/paypal-vault.md) → [source-paypal-portal-api-payment-tokens-save-without-purchase-cards](../../../../wiki/sources/paypal/source-paypal-portal-api-payment-tokens-save-without-purchase-cards.md)

**PASS**  Which December 26 PayPal developer portal route covers Save cards with the Payment Method Tokens API and what is its scope?

[[paypal-vault]] → [[source-paypal-portal-api-payment-tokens-save-without-purchase-cards]] → https://developer.paypal.com/api/payment-tokens/save-without-purchase/cards. The December 26, 2026 guide covers server-side Payment Method Tokens REST API v3 card vaulting without a purchase in 35 listed markets. Merchants can charge later through Orders v2, including when the payer is absent, such as after a free trial. The API also supports PayPal Wallets, while this guide specifically addresses cards.

**PASS**  What responsibilities apply when submitting card data and how are setup and payment tokens used?

Merchants submitting card data need an existing Advanced Credit and Debit Card Payments integration, PayPal approval of their business account for that service and PCI SAQ D compliance. Obtain sandbox login information and an access token, configure sandbox and live accounts for vaulting, and complete production onboarding and switch credentials and API URLs before going live. POST /v3/vault/setup-tokens with the card and a unique request ID. Retain the returned setup token ID and first-time payer's customer.id, or supply an existing PayPal customer.id to link another source. No verification checks formatting only. Smart authorization uses zero value where supported, otherwise a minimal local-currency authorization that creates a temporary hold and is not automatically voided. For 3D Secure, December specifies payment_source.card.verification_method on the setup token request, using SCA_WHEN_REQUIRED or SCA_ALWAYS. When the setup token reports PAYER_ACTION_REQUIRED, direct the payer to approve and retrieve verification results through self. An issuer may authorize despite failed AVS and CVV checks. Review processor results and eci_flag for incomplete 3D Secure. The merchant decides whether to convert an APPROVED setup token or reject the card by withholding conversion. Exchange an accepted setup token through POST /v3/vault/payment-tokens using payment_source.token.id and type SETUP_TOKEN. Some confirm examples inconsistently use singular payment-token, but the explicit conversion request uses plural payment-tokens. Store the resulting payment token ID or retrieve it using the PayPal-generated customer ID. Use the payment token ID as payment_source.card.vault_id in Orders v2 for subsequent purchases and capture, including on behalf of an absent payer. The setup token itself is not the reusable payment token.

[cards-2026-12-26.md](../../../../raw/paypal-new/api/payment-tokens/save-without-purchase/cards-2026-12-26.md#L11) lines 11, 15, 17, 69, 73, 74, 75, 77, 79, 80, 84, 88, 89, 99, 101, 109, 114, 147, 154, 160, 170, 209, 211, 213, 254, 263, 303, 367, 372, 390, 416, 417, 424, 429, 430, 431, 458, 473, 475, 491, 496, 497, 536, 551, 553, 555, 556, 564, 569, 576, 577, 596, 647, 651, 658, 674, 685, 765, 769, 778, 787, 873, 888, 889 · [July version](../../../../raw/paypal-new/api/payment-tokens/save-without-purchase/cards-2026-07-15.md)

### 3. PayPal developer portal · Save cards and PayPal with the Payment Method Tokens API

[paypal-vault](../../../../wiki/concepts/paypal-vault.md) → [source-paypal-portal-api-save-with-purchase-save-payment-methods](../../../../wiki/sources/paypal/source-paypal-portal-api-save-with-purchase-save-payment-methods.md)

**PASS**  Which December 26 PayPal developer portal route covers Save cards and PayPal with the Payment Method Tokens API and what is its scope?

[[paypal-vault]] → [[source-paypal-portal-api-save-with-purchase-save-payment-methods]] → https://developer.paypal.com/api/save-with-purchase/save-payment-methods. Despite the save-with-purchase URL, the December 26, 2026 guide explicitly covers Payment Method Tokens v3 saving without a required transaction in 35 listed markets. Merchants exchange a temporary setup token for a permanent payment token and use it later through Orders v2 for subscriptions, free trials, faster checkout or payments when the payer is absent.

**PASS**  Which payment methods and prerequisites does this guide cover, and which flow saves during checkout?

The documented saving options are credit and debit cards, PayPal Wallets or both. Obtain business sandbox login credentials and exchange the app client ID and secret for an OAuth access token. Cards require Expanded Checkout and PCI SAQ D compliance. Submit business profile details for PayPal and Venmo eligibility review, which can return Success, Need more information or Denied. Sandbox testing may continue during review. Enable vaulting before integration in both environments. In sandbox, select Accept payments and Vault. In production, enable Save payment methods and additionally enable PayPal and Venmo for those options. Existing Billing Agreements API users should contact PayPal support. PayPal Wallet saving requires login and one-time billing agreement approval. The guide inconsistently places approval before setup token creation and also describes setup creation triggering approval. Its response flow uses PAYER_ACTION_REQUIRED and approve, with a three-day PayPal setup token lifetime and conversion after approval. Cards support format-only checks, smart authorization or 3D Secure. The general statement that cards require no payer interaction has a 3D Secure exception requiring cardholder authentication. Exchange an approved setup token for a permanent payment token and use its ID as vault_id under card or paypal in a later Orders v2 request. Every customer-initiated transaction using PayPal or Venmo payment tokens requires Risk Data Acquisition through FraudNet and Magnes. Missing risk data makes declines likely. Venmo appears in eligibility, configuration and risk requirements, but this guide does not demonstrate a separate Venmo setup-token flow. Saving a card during checkout belongs to the separate Orders v2 route /api/orders-v2/save-with-purchase/cards, which requests ON_SUCCESS vaulting. The Orders example in this combined guide uses an already saved token.

[save-payment-methods-2026-12-26.md](../../../../raw/paypal-new/api/save-with-purchase/save-payment-methods-2026-12-26.md#L14) lines 14, 18, 20, 22, 26, 27, 28, 29, 32, 34, 86, 92, 93, 97, 98, 102, 105, 107, 109, 110, 111, 115, 123, 124, 133, 138, 141, 143, 149, 153, 157, 161, 163, 164, 168, 181, 232, 233, 238, 239, 242, 248, 249, 250, 252, 257, 306, 311, 312, 317, 326, 331, 350, 360, 362, 368, 374, 375, 398, 413, 423 · [July version](../../../../raw/paypal-new/api/save-with-purchase/save-payment-methods-2026-07-15.md)

## Positions 4–6

[Route and search evidence](queries/q04-06/9cf4cd315843/input.json) · [Audit responses](queries/q04-06/9cf4cd315843/answer.json)

### 4. PayPal developer portal · PayPal Expanded Checkout best practices

[paypal-expanded-checkout](../../../../wiki/concepts/paypal-expanded-checkout.md) → [source-paypal-portal-expanded-best-practices](../../../../wiki/sources/paypal/source-paypal-portal-expanded-best-practices.md)

**PASS**  Which December 26 PayPal developer portal route covers PayPal Expanded Checkout best practices and what is its scope?

[[paypal-expanded-checkout]] → [[source-paypal-portal-expanded-best-practices]] → https://developer.paypal.com/expanded/best-practices. The December 26, 2026 guide covers Expanded Checkout card authorization, fraud risk, liability, data quality, 3D Secure, stored credentials, retries, security and production monitoring for payments and backend engineers. It specifies no SDK version, step-by-step integration flow or account eligibility criteria.

**PASS**  What placement or checkout design recommendations does PayPal give for card payments?

The guide gives no visual placement, button ordering or card-form layout recommendations. Its checkout design guidance concerns payment behavior. Collect accurate cardholder and billing details, send supplementary risk data, and prompt customers to recheck mismatched billing addresses before declining. Include CVV for customer-initiated transactions. The explicit merchant-initiated transaction exemption qualifies the general AVS/CVV checklist. Use 3D Secure for EU/EEA transactions and consider it for high-risk, high-value and cross-border payments. Supply sufficient customer and transaction data to reduce authentication challenges. Authenticate the first customer-initiated transaction when saving credentials and retain its reference for later automated charges. Give actionable, nontechnical decline messages and alternative payment options without revealing fraud checks. Retry recoverable declines only, reuse the same idempotency key for technical retries within 24 hours, and fulfill production orders on PAYMENT.CAPTURE.COMPLETED through mandatory webhooks.

[best-practices-2026-12-26.md](../../../../raw/paypal-new/expanded/best-practices-2026-12-26.md#L12) lines 12, 16, 18, 22, 26, 35, 41, 47, 49, 53, 59, 64, 66, 67, 77, 81, 96, 97, 98, 99, 103, 111, 113, 118, 132, 135, 150, 151, 154, 155, 164, 175, 188, 200, 201, 202, 206, 207, 211, 223, 301, 348, 361 · [July version](../../../../raw/paypal-new/expanded/best-practices-2026-07-15.md) · [Related cards-2026-12-26.md](../../../../raw/paypal-new/api/orders-v2/save-with-purchase/cards-2026-12-26.md)

### 5. PayPal developer portal · Save cards for purchase later with the Android SDK

[paypal-android-sdk](../../../../wiki/concepts/paypal-android-sdk.md) → [source-paypal-portal-sdk-android-save-without-purchase-cards](../../../../wiki/sources/paypal/source-paypal-portal-sdk-android-save-without-purchase-cards.md)

**PASS**  Which December 26 PayPal developer portal route covers Save cards for purchase later with the Android SDK and what is its scope?

[[paypal-android-sdk]] → [[source-paypal-portal-sdk-android-save-without-purchase-cards]] → https://developer.paypal.com/sdk/android/save-without-purchase/cards. The December 26, 2026 Android SDK guide covers saving credit or debit cards without a purchase for later charges without the payer present. It lists 35 markets and supports American Express, Discover, Mastercard and Visa. Merchants need unique payer identification, sandbox credentials, an existing Advanced Credit and Debit Card Payments integration, PayPal business account approval and Vault enabled for the relevant accounts. The SDK dependency is unversioned, so the listener example does not establish Android SDK v3 compatibility.

**PASS**  How does the app save a card for later and which work belongs on the server?

Add CardPayments and a Save Card button. The server creates a setup token through POST /v3/vault/setup-tokens with an empty card payment source, with or without 3D Secure verification. Store the PayPal-generated customer ID for a new payer and include customer.id for a returning payer with saved methods. Android collects card details and preferably a billing address, builds CardVaultRequest with the setup token ID, and calls CardClient.vault() to attach the card and launch 3D Secure when needed. Handle failure. On approval, pass the returned setupTokenID to the server. This step does not charge the payer. The server exchanges the approved setup token through POST /v3/vault/payment-tokens using type SETUP_TOKEN and stores the reusable payment token. Retrieve saved methods server-side by customer ID, expose separate mapped identifiers to the app, and display the brand and last four digits. Keep payment token IDs off the client and use the selected vault ID server-side with the Orders API for a later payment. Verify subsequent capture in sandbox without repeating PayPal Web Checkout. The returning-payer JSON example omits a comma before customer.

[cards-2026-12-26.md](../../../../raw/paypal-new/sdk/android/save-without-purchase/cards-2026-12-26.md#L10) lines 10, 14, 18, 24, 28, 33, 60, 65, 74, 75, 77, 78, 79, 80, 81, 82, 83, 90, 91, 97, 101, 102, 106, 110, 116, 120, 128, 130, 131, 140, 143, 156, 166, 167, 200, 201, 202, 206, 210, 211, 235, 239, 250, 255, 257, 258, 259, 261, 270, 277, 285, 291, 299, 301, 312, 321, 323, 339, 340 · [July version](../../../../raw/paypal-new/sdk/android/save-without-purchase/cards-2026-07-15.md)

### 6. PayPal developer portal · Save PayPal for purchase later with the Android SDK

[paypal-android-sdk](../../../../wiki/concepts/paypal-android-sdk.md) → [source-paypal-portal-sdk-android-save-without-purchase-paypal](../../../../wiki/sources/paypal/source-paypal-portal-sdk-android-save-without-purchase-paypal.md)

**PASS**  Which December 26 PayPal developer portal route covers Save PayPal for purchase later with the Android SDK and what is its scope?

[[paypal-android-sdk]] → [[source-paypal-portal-sdk-android-save-without-purchase-paypal]] → https://developer.paypal.com/sdk/android/save-without-purchase/paypal. The December 26, 2026 Android SDK guide covers saving a PayPal Wallet without a purchase for later charges, including trials and pay-after-use scenarios, without requiring the payer to return for checkout. It lists 35 markets. The PayPalWebPayments dependency has no pinned SDK version, so the example does not establish Android SDK v3 compatibility.

**PASS**  What buyer approval and server steps are needed to save PayPal on Android?

Uniquely identify payers, obtain a Developer account and sandbox credentials, and submit the business profile for PayPal eligibility review. The outcomes are Success, Need more information or Denied. Enable Accept payments and Vault in sandbox. Live use requires vetting and separate activation of Save payment methods and PayPal and Venmo on the live REST app. Add PayPalWebPayments and a PayPal button. The server creates a PayPal setup token through POST /v3/vault/setup-tokens. Include the required return_url and cancel_url in experience_context even though the later backend sample omits them. The sample response has PAYER_ACTION_REQUIRED and an approval link. Android obtains setupTokenId from the server helper, builds PayPalWebVaultRequest, and calls PayPalWebCheckoutClient.vault() with the configured client ID and custom return scheme. Handle buyer approval, failure and cancellation separately. Only after approval should the app pass the updated setup token ID to the server for exchange through POST /v3/vault/payment-tokens using type SETUP_TOKEN. Store the resulting payment token and PayPal customer ID for later use. Verify subsequent capture in sandbox without another PayPal Web Checkout. PayPal requires Risk Data Acquisition through FraudNet and Magnes for all customer-initiated payments using PayPal or Venmo tokens. Missing risk data makes declines likely.

[paypal-2026-12-26.md](../../../../raw/paypal-new/sdk/android/save-without-purchase/paypal-2026-12-26.md#L10) lines 10, 14, 28, 34, 38, 43, 70, 75, 84, 85, 91, 92, 94, 95, 96, 103, 104, 113, 114, 115, 116, 120, 128, 129, 131, 133, 142, 147, 150, 152, 154, 158, 160, 164, 170, 182, 188, 204, 206, 207, 208, 209, 215, 216, 218, 220, 222, 226, 230, 239, 247, 254, 255, 256, 257, 272, 303, 304, 314, 318, 321, 329, 335, 358, 393, 394, 395, 418, 419, 421, 422 · [July version](../../../../raw/paypal-new/sdk/android/save-without-purchase/paypal-2026-07-15.md)

## Positions 7–9

[Route and search evidence](queries/q07-09/94eea2222baf/input.json) · [Audit responses](queries/q07-09/94eea2222baf/answer.json)

### 7. PayPal developer portal · JavaScript SDK v6 reference

[paypal-web-sdk](../../../../wiki/concepts/paypal-web-sdk.md) → [source-paypal-portal-sdk-js-reference](../../../../wiki/sources/paypal/source-paypal-portal-sdk-js-reference.md)

**PASS**  Which December 26 PayPal developer portal route covers JavaScript SDK v6 reference and what is its scope?

[[paypal-index]] → [[paypal-web-sdk]] → [[source-paypal-portal-sdk-js-reference]] → https://developer.paypal.com/sdk/js/reference. The December 26, 2026 JavaScript SDK v6 reference covers web payment eligibility, payment sessions, callbacks and web components, including PayPal, Venmo, financing, wallets, inline card fields and guest checkout. React v6 and SDK initialization have separate guides.

**PASS**  How do I check eligibility and use the result before starting checkout?

Check browser support before initialization. Before displaying buttons, await sdkInstance.findEligibleMethods(options). Eligibility depends on buyer location, currency, merchant configuration and transaction amount. Optional inputs are currencyCode (ISO 4217, default USD), countryCode (ISO alpha-2, automatically detected if omitted) and amount (string, relevant to financing thresholds). The resolved EligiblePaymentMethods object exposes isEligible(method) and getDetails(method). Display only eligible methods. December lists paypal, venmo, paylater, credit, card, advanced_cards, applepay and googlepay. Venmo and PayPal Credit are US-only in this reference. Use getDetails('paylater') for productCode and countryCode and getDetails('credit') for countryCode. The wallet sections also demonstrate getDetails for Apple Pay and Google Pay. Google Pay additionally checks isReadyToPay. Inline fields require card-fields and advanced_cards eligibility. Guest checkout uses paypal-guest-payments and checks card. December documents only auto for guest presentation without establishing rejection of other modes. Create the appropriate session and start checkout on buyer selection. For one-time PayPal checkout, supply an order promise resolving to {orderId} and capture or authorize server-side after approval. Eligibility alone does not establish payment approval or capture.

[reference-2026-12-26.md](../../../../raw/paypal-new/sdk/js/reference-2026-12-26.md#L13) lines 13, 17, 19, 21, 25, 29, 39, 46, 48, 56, 58, 65, 69, 73, 74, 92, 96, 120, 122, 124, 126, 128, 130, 132, 134, 136, 140, 175, 177, 179, 209, 210, 211, 239, 243, 488, 592, 658, 659, 696, 702, 726, 729, 808, 810, 1095, 1101, 1527, 1533, 1611, 1630, 1631, 1829, 1897, 1995, 2024 · [July version](../../../../raw/paypal-new/sdk/js/reference-2026-07-15.md)

### 8. PayPal developer portal · Save Venmo with the JavaScript SDK

[paypal-vault](../../../../wiki/concepts/paypal-vault.md) → [source-paypal-portal-sdk-js-save-with-purchase-venmo](../../../../wiki/sources/paypal/source-paypal-portal-sdk-js-save-with-purchase-venmo.md)

**PASS**  Which December 26 PayPal developer portal route covers Save Venmo with the JavaScript SDK and what is its scope?

[[paypal-index]] → [[paypal-vault]] → [[source-paypal-portal-sdk-js-save-with-purchase-venmo]] → https://developer.paypal.com/sdk/js/save-with-purchase/venmo. The December 26, 2026 guide covers JavaScript SDK v6 vaulting of a US buyer’s Venmo account during a one-time purchase, followed by token retrieval after successful capture for faster returning-buyer checkout.

**PASS**  Which eligibility and consent requirements apply to saving Venmo with a purchase?

Venmo is available to US buyers only. The merchant needs a Developer Dashboard app with Save payment methods enabled, matching client ID and secret, sandbox Venmo buyer and seller accounts and an HTTPS-capable server. Initialize v6 with clientId and venmo-payments. The buyer selects Venmo, authenticates in the Venmo app and approves payment. December does not specify a separate merchant eligibility review or explicit save-consent procedure. July described PayPal reviewing the merchant’s business profile and the payer expressly agreeing in Venmo to save the account. Their omission in December establishes neither removal nor a consent waiver. The server creates a CAPTURE order with store_in_vault set to ON_SUCCESS, usage_type MERCHANT, customer_type CONSUMER and permit_multiple_payment_tokens false. Check capture success before retrieving the completed order through GET /v2/checkout/orders/:id and storing payment_source.venmo.attributes.vault.id against the customer ID server-side. Approval alone is insufficient. The separate December sandbox guide supports one-time checkout and vault setup but excludes subsequent vaulted purchases and self-service test account creation. July’s broader sandbox warnings should not override that dated testing scope.

[venmo-2026-12-26.md](../../../../raw/paypal-new/sdk/js/save-with-purchase/venmo-2026-12-26.md#L10) lines 10, 14, 18, 19, 20, 26, 27, 35, 41, 42, 43, 44, 48, 55, 56, 58, 59, 60, 61, 82, 107, 111, 113, 123, 129, 130, 140, 178, 212, 236, 251, 262, 263, 264, 265, 286, 309, 316, 337, 338, 343, 347, 348 · [July version](../../../../raw/paypal-new/sdk/js/save-with-purchase/venmo-2026-07-15.md) · [Related test-2026-12-26.md](../../../../raw/paypal-new/venmo/test-2026-12-26.md)

### 9. PayPal developer portal · JavaScript SDK v5 script configuration

[paypal-web-sdk](../../../../wiki/concepts/paypal-web-sdk.md) → [source-paypal-portal-sdk-js-v5-configuration](../../../../wiki/sources/paypal/source-paypal-portal-sdk-js-v5-configuration.md)

**PASS**  Which December 26 PayPal developer portal route covers JavaScript SDK v5 script configuration and what is its scope?

[[paypal-index]] → [[paypal-web-sdk]] → [[source-paypal-portal-sdk-js-v5-configuration]] → https://developer.paypal.com/sdk/js/v5/configuration. The December 26, 2026 guide covers JavaScript SDK v5 with CardFields, configuring the PayPal-hosted script through URL query parameters and script attributes to select components, funding sources and checkout behavior. Load the SDK directly from PayPal without bundling or self-hosting. The portal’s package-root import examples are version-dependent. The supplemental package documentation places v5 exports under /sdk-v5 for core v12 and React v11.

**PASS**  Which script options identify a merchant and set currency, intent and vaulting?

Use the script URL query parameters client-id, merchant-id, currency, intent and vault. client-id identifies the REST account setting up and finalizing transactions and receiving settlement by default. It has no default value, with sb available as a sandbox shortcut. Standalone merchants pass their own client ID and omit merchant-id. Partners and marketplaces pass their own client ID plus the facilitated merchant’s PayPal merchant ID. Email addresses are invalid. Carts using each merchant’s client ID omit merchant-id and pass integration-date in YYYY-MM-DD format to preserve compatibility as IDs change. currency sets the transaction or subscription-plan currency and defaults to USD. intent must match the API call. capture is the default for immediate capture, authorize permits later reauthorization or capture, subscription requires vault=true, and tokenize requires vault=true with createBillingAgreement for billing without purchase. Older APIs separately allow sale and order. vault defaults to false, showing all otherwise eligible funding sources. Set it to true for billing agreements, reference transactions, subscriptions or recurring payments, restricting displayed sources to those usable for saving or the requested agreement. Some methods cannot be saved. The separate commit option must also match the API, defaults to true for Pay Now and uses false for Continue when the final amount may change. It does not apply to subscriptions.

[configuration-2026-12-26.md](../../../../raw/paypal-new/sdk/js/v5/configuration-2026-12-26.md#L14) lines 14, 18, 20, 28, 30, 42, 43, 48, 61, 71, 85, 90, 104, 108, 119, 132, 137, 141, 150, 157, 170, 174, 312, 323, 324, 325, 337, 339, 343, 344, 345, 346, 354, 358, 359, 360, 583, 585, 587, 599, 600, 601, 605, 607, 609, 617, 618 · [July version](../../../../raw/paypal-new/sdk/js/v5/configuration-2026-07-15.md) · [Related README.md](../../../../raw/github/paypal/paypal-js/snapshots/2026-12-17-9ff5746/files/packages/paypal-js/README.md) · [Related README-PAYPAL-JS-SDK-V5.md](../../../../raw/github/paypal/paypal-js/snapshots/2026-12-17-9ff5746/files/packages/react-paypal-js/README-PAYPAL-JS-SDK-V5.md)

## Positions 10–12

[Route and search evidence](queries/q10-12/d58e44982c90/input.json) · [Audit responses](queries/q10-12/d58e44982c90/answer.json)

### 10. PayPal developer portal · Save PayPal with the JavaScript SDK v5

[paypal-vault](../../../../wiki/concepts/paypal-vault.md) → [source-paypal-portal-sdk-js-v5-save-with-purchase-paypal](../../../../wiki/sources/paypal/source-paypal-portal-sdk-js-v5-save-with-purchase-paypal.md)

**PASS**  Which December 26 PayPal developer portal route covers Save PayPal with the JavaScript SDK v5 and what is its scope?

[[paypal-index]] → [[paypal-vault]] → [[source-paypal-portal-sdk-js-v5-save-with-purchase-paypal]] → https://developer.paypal.com/sdk/js/v5/save-with-purchase/paypal. The December 26 JavaScript SDK v5 guide covers saving a PayPal Wallet with a purchase for faster returning-payer checkout. It requires a supported market, an identifiable payer who logs in, purchases and stays on site during payment, a Developer account, an existing standard or Advanced Credit and Debit Card Payments integration with server-side capture or authorization and capture, vault enablement and live vetting. The guide explicitly warns against saving during purchase despite documenting that flow.

**PASS**  What does the v5 guide require for approval and which response identifies the saved method?

PayPal reviews the seller’s eligibility and can return Success, Need more information or Denied. Enable vaulting and the applicable payment methods. Risk Data Acquisition is mandatory for customer-initiated PayPal or Venmo payment-token transactions, with missing data likely to cause declines. The server generates a short-lived id_token for the SDK, using PayPal’s stored customer ID as target_customer_id for returning payers. Create the Orders v2 order with payment_source.paypal.attributes.vault.store_in_vault set to ON_SUCCESS and provide return and cancel URLs. Return the order ID for PayPal Checkout when approval is required. The payer approves the payment and billing agreement. After onApprove, the server captures or authorizes according to intent. The authorize or capture response identifies the saved method through vault.id when VAULTED, alongside the customer ID, vault status and token links. A COMPLETED capture confirms payment separately. If vault status is APPROVED, no vault ID is available yet. Saving continues asynchronously without requiring the payer’s presence. Subscribe to VAULT.PAYMENT-TOKEN.CREATED and read resource.id for the vault ID and resource.customer.id for the PayPal customer ID. The capture example uses singular attribute while the pending example uses attributes.

[paypal-2026-12-26.md](../../../../raw/paypal-new/sdk/js/v5/save-with-purchase/paypal-2026-12-26.md#L6) lines 6, 10, 14, 16, 28, 30, 68, 72, 73, 74, 75, 89, 91, 116, 117, 121, 130, 132, 148, 151, 153, 161, 189, 194, 233, 239, 263, 290, 314, 316, 349, 351, 356, 376, 380, 382, 383, 409, 411, 413, 414, 415, 416, 426, 428, 432, 537, 539, 542, 556, 558, 616, 625 · [July version](../../../../raw/paypal-new/sdk/js/v5/save-with-purchase/paypal-2026-07-15.md)

### 11. PayPal developer portal · React SDK v6 reference

[paypal-web-sdk](../../../../wiki/concepts/paypal-web-sdk.md) → [source-paypal-portal-sdk-react-reference](../../../../wiki/sources/paypal/source-paypal-portal-sdk-react-reference.md)

**PASS**  Which December 26 PayPal developer portal route covers React SDK v6 reference and what is its scope?

[[paypal-index]] → [[paypal-web-sdk]] → [[source-paypal-portal-sdk-react-reference]] → https://developer.paypal.com/sdk/react/reference. The December 26 React SDK v6 reference covers @paypal/react-paypal-js/sdk-v6, including the context provider, SDK and eligibility hooks, payment sessions, checkout and vault buttons, subscriptions, card fields, server-side eligibility utilities, callback types and integration patterns. Venmo one-time payments are US only. Subscription redirect support remains inconsistent between the note and props table.

**PASS**  How does the provider initialize the SDK and expose its loading state to components?

PayPalProvider initializes the SDK and supplies payment functionality through React context. Place it at the app root for earlier rendering. Authenticate with exactly one of clientId or clientToken, supplied as a string or promise. The token example memoizes the promise to avoid repeated fetching. Set environment to sandbox or production and specify the components to load. The portal marks components required while documenting a default of ["paypal-payments"]. Its server-prefetch example omits both environment and components on the provider. The separate December 17 React package v11 README treats components as optional and uses the package root for v6. The portal also accepts eligibleMethodsResponse from server-side useFetchEligibleMethods. Descendants must call usePayPal() inside PayPalProvider. It exposes loadingStatus, error, sdkInstance, eligiblePaymentMethods and isHydrated. Compare loadingStatus with INSTANCE_LOADING_STATE.PENDING while loading, RESOLVED when ready and REJECTED on initialization failure. Show loading UI, payment controls or the initialization error accordingly. Payment session hooks expose isPending for SDK loading, while useEligibleMethods().isLoading tracks eligibility fetching.

[reference-2026-12-26.md](../../../../raw/paypal-new/sdk/react/reference-2026-12-26.md#L6) lines 6, 13, 17, 24, 26, 38, 40, 45, 47, 49, 54, 56, 60, 62, 66, 67, 68, 70, 74, 76, 77, 135, 141, 160, 167, 172, 177, 180, 196, 197, 201, 218, 228, 230, 236, 242, 248, 254, 271, 273, 277, 281, 340, 344, 486, 490, 844, 1101, 1102, 1165, 1166, 1336, 1737, 1784, 1796, 1797, 1798, 1799, 1800, 1802, 2187, 2193, 2195, 2197, 2199, 2201, 2203 · [July version](../../../../raw/paypal-new/sdk/react/reference-2026-07-15.md) · [Related README.md](../../../../raw/github/paypal/paypal-js/snapshots/2026-12-17-9ff5746/files/packages/react-paypal-js/README.md)

### 12. PayPal developer portal · Save PayPal without a purchase using the SDK

[paypal-vault](../../../../wiki/concepts/paypal-vault.md) → [source-paypal-portal-sdk-save-without-purchase-paypal](../../../../wiki/sources/paypal/source-paypal-portal-sdk-save-without-purchase-paypal.md)

**PASS**  Which December 26 PayPal developer portal route covers Save PayPal without a purchase using the SDK and what is its scope?

[[paypal-index]] → [[paypal-vault]] → [[source-paypal-portal-sdk-save-without-purchase-paypal]] → https://developer.paypal.com/sdk/save-without-purchase/paypal. The December 26 JavaScript SDK v6 guide covers VAULT_WITHOUT_PAYMENT, allowing customers to save PayPal securely for future transactions without an immediate charge, such as billing after a free trial. It explicitly excludes VAULT_WITH_PAYMENT. December adds explicit sandbox setup and requires vaulting in both sandbox and production before integration.

**PASS**  What happens before and after buyer approval when saving PayPal without an immediate purchase?

Before approval, enable Accept payments and confirm Vault under sandbox Advanced options. In production enable Save payment methods and PayPal and Venmo. The server issues a browser-safe client token. The browser initializes the SDK with paypal-payments, checks findEligibleMethods for VAULT_WITHOUT_PAYMENT and reveals the button only when isEligible("paypal") succeeds. Create a PayPal save payment session with approval, cancellation and error callbacks. On click, request a temporary setup token from the server and pass its promise directly to session.start without awaiting it first, preserving transient user activation. The sample configures merchant usage, return and cancel URLs and OnPayerApproval. After approval, onApprove sends data.vaultSetupToken to the server, which exchanges it for a long-lived payment token through createPaymentToken. Approval alone does not establish successful conversion. Check for the returned payment-token ID, store it securely in the database as recommended and never pass it to the browser. The example returns a success or error status and leaves actual database persistence as a placeholder. Cancellation and errors are handled separately. No immediate payment is taken. Risk Data Acquisition is mandatory for customer-initiated transactions using PayPal or Venmo payment tokens, and missing risk data makes declines likely.

[paypal-2026-12-26.md](../../../../raw/paypal-new/sdk/save-without-purchase/paypal-2026-12-26.md#L6) lines 6, 14, 18, 22, 23, 24, 28, 36, 37, 49, 52, 63, 69, 70, 71, 75, 76, 87, 88, 89, 90, 91, 92, 139, 145, 148, 150, 155, 157, 161, 164, 190, 195, 196, 202, 209, 215, 221, 226, 241, 247, 253, 255, 258, 262, 279, 330, 356, 408, 410, 432, 433, 434, 436, 449, 475, 482, 483, 488, 491, 492, 494, 500, 506, 516, 521, 522, 546, 549, 551 · [July version](../../../../raw/paypal-new/sdk/save-without-purchase/paypal-2026-07-15.md)

## Positions 13–15

[Route and search evidence](queries/q13-15/dec8e1caa2c3/input.json) · [Audit responses](queries/q13-15/dec8e1caa2c3/answer.json)

### 13. PayPal developer portal · Checkout v5 shipping module

[paypal-checkout](../../../../wiki/concepts/paypal-checkout.md) → [source-paypal-portal-v5-checkout-add-shipping](../../../../wiki/sources/paypal/source-paypal-portal-v5-checkout-add-shipping.md)

**PASS**  Which December 26 PayPal developer portal route covers Checkout v5 shipping module and what is its scope?

[[paypal-index]] → [[paypal-checkout]] → [[source-paypal-portal-v5-checkout-add-shipping]] → https://developer.paypal.com/v5/checkout/add-shipping. The Checkout v5 Shipping module guide covers configuring Orders v2 Create Order server-side callbacks for PayPal and Venmo to validate shipping availability and update addresses, delivery options, cart items and order amounts during checkout. PayPal recommends server-side callbacks. JS SDK client-side shipping callbacks are incompatible with Venmo.

**PASS**  Which callback handles a changed address and what should happen if shipping is unavailable?

With the default GET_FROM_FILE shipping preference, SHIPPING_ADDRESS fires on initial review-page load and whenever the buyer changes their address. PayPal recommends subscribing only to this event and returning all shipping options and calculated amounts initially. The initial request omits shipping_option. Subscribe to SHIPPING_OPTIONS separately when selection changes require notification or recalculation, and return the updated total. If shipping is unavailable, decline the callback with HTTP 422 UNPROCESSABLE_ENTITY and the appropriate issue in details[].issue. Use ADDRESS_ERROR, COUNTRY_ERROR, STATE_ERROR or ZIP_ERROR for unsupported destinations. Use METHOD_UNAVAILABLE for an unavailable delivery method, prompting another selection, or STORE_UNAVAILABLE when part of the order is unavailable at the selected store.

[add-shipping-2026-12-26.md](../../../../raw/paypal-new/v5/checkout/add-shipping-2026-12-26.md#L12) lines 12, 18, 19, 23, 25, 30, 31, 32, 33, 35, 58, 63, 64, 66, 68, 74, 76, 78, 79, 83, 242, 307, 316, 400, 404, 408, 409, 410, 411, 412, 413, 415, 419, 421 · [July version](../../../../raw/paypal-new/v5/checkout/add-shipping-2026-07-15.md)

### 14. PayPal developer portal · Pay with PayPal for vaulted payments

[paypal-vault](../../../../wiki/concepts/paypal-vault.md) → [source-paypal-portal-v5-checkout-best-practice-vaulted](../../../../wiki/sources/paypal/source-paypal-portal-v5-checkout-best-practice-vaulted.md)

**PASS**  Which December 26 PayPal developer portal route covers Pay with PayPal for vaulted payments and what is its scope?

[[paypal-index]] → [[paypal-vault]] → [[source-paypal-portal-v5-checkout-best-practice-vaulted]] → https://developer.paypal.com/v5/checkout/best-practice/vaulted. The Checkout v5 guide covers storing PayPal for frequent, low-value repeat purchases in mobile-first online-to-offline services, including onboarding and frictionless login. It recommends vaulted payments for businesses averaging less than $40 per transaction and one-time payments for customer-initiated, nonrecurring purchases.

**PASS**  What should a returning buyer see and how should they be able to change the payment method?

The December guide does not specify what returning buyers should see or how they should switch payment methods. It recommends current PayPal branding and, during onboarding, using PayPal APIs to identify customers with a valid payment method in their PayPal wallet and preselecting PayPal for those customers. It describes saving, managing and using PayPal as a general objective but establishes no specific returning-buyer display, change control or switching procedure.

[vaulted-2026-12-26.md](../../../../raw/paypal-new/v5/checkout/best-practice/vaulted-2026-12-26.md#L9) lines 9, 17, 19, 23, 25, 29, 33, 35, 37, 39, 40, 41, 42, 46, 48, 50, 51, 52, 54 · [July version](../../../../raw/paypal-new/v5/checkout/best-practice/vaulted-2026-07-15.md) · [Related info-security-guidelines-2026-12-26.md](../../../../raw/paypal-new/reference/guidelines/info-security-guidelines-2026-12-26.md)

### 15. PayPal developer portal · Checkout v5 uncaptured payments

[paypal-checkout](../../../../wiki/concepts/paypal-checkout.md) → [source-paypal-portal-v5-checkout-uncaptured-payments](../../../../wiki/sources/paypal/source-paypal-portal-v5-checkout-uncaptured-payments.md)

**PASS**  Which December 26 PayPal developer portal route covers Checkout v5 uncaptured payments and what is its scope?

[[paypal-index]] → [[paypal-checkout]] → [[source-paypal-portal-v5-checkout-uncaptured-payments]] → https://developer.paypal.com/v5/checkout/uncaptured-payments. The Checkout v5 Handle uncaptured payments guide covers missed capture deadlines after buyer approval, server-side reversal webhook handling and buyer cancellation notifications.

**PASS**  What happens to an uncaptured payment and which action should the merchant take?

The merchant controls the capture window, which defaults to three hours after buyer approval. If the merchant fails to capture in time, PayPal sends CHECKOUT.PAYMENT-APPROVAL.REVERSED, cancels the order and refunds the buyer’s account. The merchant should subscribe to that event, configure a server-side handler to listen for it, notify the buyer of the cancellation and possible next steps such as contacting support, and update internal order records if needed. PayPal performs the cancellation and refund.

[uncaptured-payments-2026-12-26.md](../../../../raw/paypal-new/v5/checkout/uncaptured-payments-2026-12-26.md#L11) lines 11, 15, 17, 19, 30, 34, 36, 42, 72, 74 · [July version](../../../../raw/paypal-new/v5/checkout/uncaptured-payments-2026-07-15.md)

## Positions 16–18

[Route and search evidence](queries/q16-18/e88fb8ce8811/input.json) · [Audit responses](queries/q16-18/e88fb8ce8811/answer.json)

### 16. PayPal developer portal · Fastlane v5 reference

[paypal-fastlane](../../../../wiki/concepts/paypal-fastlane.md) → [source-paypal-portal-v5-fastlane-reference](../../../../wiki/sources/paypal/source-paypal-portal-v5-fastlane-reference.md)

**PASS**  Which December 26 PayPal developer portal route covers Fastlane v5 reference and what is its scope?

[[paypal-index]] → [[paypal-fastlane]] → [[source-paypal-portal-v5-fastlane-reference]] → https://developer.paypal.com/v5/fastlane/reference. The December 26 Fastlane reference on the v5 route covers troubleshooting, authentication, session restoration, token and vaulting rules, checkout best practices, SDK configuration, component interfaces, accessibility and card assets.

**PASS**  Which steps identify a customer and obtain a payment token?

Load the SDK at checkout onload and collect email first. Call identity.lookupCustomerByEmail(email) to obtain customerContextId, then pass it to identity.triggerAuthenticationFlow(). Check authenticationState for succeeded, failed, canceled or not_found. Successful authentication returns profileData containing the name, shipping address and card. The payment token is profileData.card.id, or selectedCard.id after a changed card selection. For new card collection, render FastlaneCardComponent and call getPaymentToken() with correctly formatted billingAddress and cardholderName. The returned PaymentToken.id is single-use and valid for three hours from issuance. On every checkout reload, repeat authentication so the SDK can restore the session or require another OTP and return a fresh token. An authenticated member needs no additional OTP for the same merchant during the same session, but must reauthenticate after expiry. Dashboard-disabled Fastlane falls back to guest checkout without profile creation. The reference omits July's US-only testing FAQ, which alone does not establish expanded availability.

[reference-2026-12-26.md](../../../../raw/paypal-new/v5/fastlane/reference-2026-12-26.md#L11) lines 11, 23, 31, 35, 37, 45, 47, 51, 59, 63, 83, 111, 119, 133, 195, 196, 211, 215, 237, 238, 243, 270, 294, 317, 331, 332, 410, 429 · [July version](../../../../raw/paypal-new/v5/fastlane/reference-2026-07-15.md) · [Related integrate-2026-12-26.md](../../../../raw/paypal-new/platforms/checkout/fastlane/integrate-2026-12-26.md)

### 17. PayPal developer portal · Upgrade to Fastlane on the v5 route

[paypal-fastlane](../../../../wiki/concepts/paypal-fastlane.md) → [source-paypal-portal-v5-fastlane-upgrade](../../../../wiki/sources/paypal/source-paypal-portal-v5-fastlane-upgrade.md)

**PASS**  Which December 26 PayPal developer portal route covers Upgrade to Fastlane on the v5 route and what is its scope?

[[paypal-index]] → [[paypal-fastlane]] → [[source-paypal-portal-v5-fastlane-upgrade]] → https://developer.paypal.com/v5/fastlane/upgrade. The December 26 BETA JavaScript SDK v5 guide covers adding Fastlane to an existing PayPal or card integration using Orders v2, through client changes, server integration, sandbox testing and production eligibility.

**PASS**  What changes during the upgrade and what can an existing integration retain?

Obtain sandbox credentials and accounts, use a sandbox business account and verify that Fastlane and Vault are enabled. The PayPal example changes components=buttons to buttons,fastlane. The card example changes buttons,card-fields to buttons,fastlane. Both add data-sdk-client-token and data-client-metadata-id. Keep PayPal displayed upstream in the PayPal flow. Collect email, look up customerContextId and trigger authentication when present. Fastlane members must authenticate by OTP sent to their registered mobile number before saved details are retrieved. Success enables card and shipping prefill through FastlanePaymentComponent, with address selection or an address form when needed. Missing profiles and failed or canceled authentication lead to guest checkout. PayPal integrations use quickstart for guest payment and billing collection. Card integrations retain their existing guest card collection flow, although the updated script example omits card-fields. Both retain Orders v2 and adapt the server request to pass payment, billing and shipping information, client metadata and the client's single-use token under payment_source.card.single_use_token with CAPTURE intent. Test in sandbox before moving to production, which requires an eligible business account.

[upgrade-2026-12-26.md](../../../../raw/paypal-new/v5/fastlane/upgrade-2026-12-26.md#L11) lines 11, 13, 16, 20, 30, 31, 39, 44, 46, 57, 64, 65, 66, 72, 77, 82, 95, 96, 104, 108, 124, 132, 141, 172, 180, 188, 190, 238, 246, 249, 253, 255, 258, 320, 326, 337, 344, 345, 346, 362, 377, 389, 393, 410, 460, 469, 478, 482, 485, 489, 491, 494, 556, 562 · [July version](../../../../raw/paypal-new/v5/fastlane/upgrade-2026-07-15.md)

### 18. PayPal developer portal · Test Venmo in sandbox

[paypal-checkout](../../../../wiki/concepts/paypal-checkout.md) → [source-paypal-portal-venmo-test](../../../../wiki/sources/paypal/source-paypal-portal-venmo-test.md)

**PASS**  Which December 26 PayPal developer portal route covers Test Venmo in sandbox and what is its scope?

[[paypal-index]] → [[paypal-checkout]] → [[source-paypal-portal-venmo-test]] → https://developer.paypal.com/venmo/test. The December 26 Test Venmo in sandbox guide covers pre-production Pay with Venmo button simulation, browser and app-switch checkout, supported sandbox features and simulated errors. It does not specify a JavaScript SDK major version.

**PASS**  Which environment and device conditions govern the Venmo test?

Follow PayPal's sandbox setup and use sandbox endpoints and sandbox account details for every API request. Add buyer-country=US to the JavaScript SDK code to simulate the Venmo button. Venmo is US-only, although developers outside the US can test web login. Desktop sandbox uses web login. Live desktop QR checkout cannot be tested in sandbox. Mobile web switches to the Venmo app when installed and uses web login otherwise. Sandbox supports one-time checkout, vault setup and amount-triggered risk errors, with other amounts returning SUCCESS. It excludes subsequent vault purchases, self-service test account creation, post-purchase feed and ledger, settlement and disbursement, disputes and merchant reporting. The separate SDK v6 save-with-purchase guide does not establish sandbox support for subsequent purchases.

[test-2026-12-26.md](../../../../raw/paypal-new/venmo/test-2026-12-26.md#L6) lines 6, 11, 15, 19, 20, 21, 23, 27, 29, 30, 31, 33, 51, 52, 53, 54, 55, 63, 67, 72, 78, 79, 80, 81, 82, 83 · [July version](../../../../raw/paypal-new/venmo/test-2026-07-15.md) · [Related venmo-2026-12-26.md](../../../../raw/paypal-new/sdk/js/save-with-purchase/venmo-2026-12-26.md)

## Positions 19–21

[Route and search evidence](queries/q19-21/7b732c2a8b20/input.json) · [Audit responses](queries/q19-21/7b732c2a8b20/answer.json)

### 19. PayPal developer portal · Platforms · Alternative payment methods

[paypal-apm](../../../../wiki/concepts/paypal-apm.md) → [source-paypal-portal-platforms-checkout-apm](../../../../wiki/sources/paypal/source-paypal-portal-platforms-checkout-apm.md)

**PASS**  Which December 26 PayPal developer portal route covers Platforms · Alternative payment methods and what is its scope?

The December 26, 2026 route is [[paypal-index]] → [[paypal-apm]] → [[source-paypal-portal-platforms-checkout-apm]] at https://developer.paypal.com/platforms/checkout/apm. This JavaScript SDK v5 Platforms guide covers adding country-specific bank, wallet and local payment methods to existing client-side checkout for select partners. PayPal handles currency conversion and shows conversion information to buyers. The guide covers automatic display, compatible settings, checkout completion, webhook recovery and sandbox testing. December explicitly identifies SDK v5, whereas July lacked that badge.

**PASS**  What prerequisites and checkout steps apply to a partner offering local payment methods?

Select partners need existing client-side checkout, developer credentials, an access token, the JavaScript SDK, Webhooks Management API and Orders v2 API. Check country support. Adding funding sources accepts the Alternative Payment Methods Agreement alongside the applicable business-country user agreement. Disclose PayPal processing through the prescribed checkout notice with a privacy link or a privacy notice shown before payment. Eligible buyers automatically see applicable methods with unchanged defaults of style.layout=vertical, intent=capture, commit=true and vault=false. Delayed capture, subscriptions, vaulting and shipping-change callbacks are incompatible. Use disable-funding to opt out. The buyer selects a method, supplies purchase details, follows PayPal's redirect to the provider, approves payment and returns to finalize checkout. The merchant initiates completion and PayPal transfers funds to the merchant. PayPal recommends subscribing to CHECKOUT.ORDER.APPROVED through the dashboard or Webhooks API. The server checks each approval against completed database transactions. For authorized but unfinished purchases, capture using the event's order ID, partner attribution and a unique PayPal-Request-Id to prevent duplicate captures. HTTP 201 and a COMPLETED order do not guarantee completed capture. The example capture is PENDING because receiving preferences require manual action. Test with sandbox currency, locale and buyer-country settings, simulate successful and failed authorizations, verify merchant receipts net of fees and check webhook delivery or handler behavior. The retained giropay example is obsolete. December confirms support ended June 30, 2024.

[apm-2026-12-26.md](../../../../raw/paypal-new/platforms/checkout/apm-2026-12-26.md#L12) lines 12, 15, 21, 23, 25, 27, 28, 36, 37, 38, 39, 40, 41, 43, 49, 53, 54, 64, 65, 66, 76, 78, 79, 80, 81, 82, 83, 89, 93, 94, 95, 96, 98, 100, 104, 106, 113, 132, 133, 174, 186, 195, 207, 208, 209, 215, 239, 241, 292, 298, 301, 302, 303, 314, 316, 322, 327, 329, 331, 332, 333 · [July version](../../../../raw/paypal-new/platforms/checkout/apm-2026-07-15.md)

### 20. PayPal developer portal · Platforms · Pay Upon Invoice with Ratepay

[paypal-apm](../../../../wiki/concepts/paypal-apm.md) → [source-paypal-portal-platforms-checkout-apm-pay-upon-invoice](../../../../wiki/sources/paypal/source-paypal-portal-platforms-checkout-apm-pay-upon-invoice.md)

**PASS**  Which December 26 PayPal developer portal route covers Platforms · Pay Upon Invoice with Ratepay and what is its scope?

The December 26, 2026 route is [[paypal-index]] → [[paypal-apm]] → [[source-paypal-portal-platforms-checkout-apm-pay-upon-invoice]] at https://developer.paypal.com/platforms/checkout/apm/pay-upon-invoice. This Platforms guide covers Germany's deferred-payment product Rechnungskauf mit Ratepay, including eligibility, business-size-dependent payment terms, buyer risk assessment, merchant funding, invoicing, shipment and disputes. Buyers receive and inspect goods before paying Ratepay by bank transfer without needing a PayPal account. The named guide specifies no SDK version or separate authorization API sequence. The general APM guide's v5 scope and webhook recovery procedure cannot establish those requirements for Ratepay.

**PASS**  Which seller or buyer eligibility requirements and authorization steps apply to Pay Upon Invoice?

Only eligible German partners and merchants serving German buyers qualify. Accept the Ratepay terms incorporated into the PayPal User Agreement and onboard merchants before accepting payments. Progressive Onboarding is unsupported. Transactions range from €5 to €2,500, with refunds within 180 days. July described a general 30-day term. December retains 30 days for SMEs and orders placed before November 20, 2026. From that date, large enterprises can continue only with a PayPal-enabled 14-day term. The guide treats any annual revenue above €50 million, assets above €43 million or employee count above 250 as disqualifying SME status. Assess the entire business, including offline operations and applicable linked or partner enterprises. Large enterprises and uncertain businesses were directed to contact PayPal before November 20 for configuration. PayPal and Ratepay update invoices and payment instructions. Merchants must update all buyer-facing terms and communications to match. Incorrect SME classification breaches applicable law and the PayPal agreement, risks customer liability and entails indemnification of PayPal. At selection, show deferred-payment benefits and the applicable deadline. Collect full name, email, delivery and billing addresses, birth date and phone number. Display prescribed legal text near Buy Now before sending information to PayPal. PayPal forwards buyer data to Ratepay for risk assessment. Ratepay supplies payment instructions or rejects the transaction. Display the prescribed decline error when rejected. Successful checkout funds the merchant immediately. Show transaction details and advise the buyer to await Ratepay's email. Invoice using transaction-specific instructions and the returned payment reference. The buyer pays Ratepay directly by bank transfer. Ratepay handles collection and charges overdue buyers a dunning fee. Simplified integrations require shipment within seven calendar days. Supply carrier and tracking details promptly, using notify_buyer=false with the tracking API. Respond to disputes with evidence within 10 business days and retain shipment and delivery proof for at least 180 days from order placement. Missing the deadline or failing to supply requested proof triggers automatic reversal of disputed funds.

[pay-upon-invoice-2026-12-26.md](../../../../raw/paypal-new/platforms/checkout/apm/pay-upon-invoice-2026-12-26.md#L6) lines 6, 11, 15, 17, 21, 25, 29, 31, 32, 33, 37, 41, 43, 44, 45, 47, 51, 53, 55, 57, 58, 59, 60, 61, 63, 67, 69, 71, 77, 78, 79, 80, 81, 85, 88, 91, 94, 97, 104, 105, 109, 113, 114, 116, 118, 122, 124, 125 · [July version](../../../../raw/paypal-new/platforms/checkout/apm/pay-upon-invoice-2026-07-15.md) · [Related apm-2026-12-26.md](../../../../raw/paypal-new/platforms/checkout/apm-2026-12-26.md)

### 21. PayPal developer portal · Platforms · Delay disbursement to sellers

[paypal-platforms](../../../../wiki/concepts/paypal-platforms.md) → [source-paypal-portal-platforms-checkout-delayed-disbursement](../../../../wiki/sources/paypal/source-paypal-portal-platforms-checkout-delayed-disbursement.md)

**PASS**  Which December 26 PayPal developer portal route covers Platforms · Delay disbursement to sellers and what is its scope?

The December 26, 2026 route is [[paypal-index]] → [[paypal-platforms]] → [[source-paypal-portal-platforms-checkout-delayed-disbursement]] at https://developer.paypal.com/platforms/checkout/delayed-disbursement. This server-side Orders v2 Platforms guide covers approved partners holding buyer funds for additional vetting before seller disbursement. It supports authorization or immediate capture, followed by separate seller release. December explicitly names the AUTHORIZE and CAPTURE intents and corrects July's truncated capture-ID field path. The 28-day automatic release rule is unchanged.

**PASS**  What enables delayed disbursement and when are funds released to the seller?

The partner must be approved, have an access token, onboard sellers beforehand with DELAY_FUNDS_DISBURSEMENT in the Developer Dashboard and explain Seller Protection exclusions, including shipment to an address different from the transaction confirmation. Generate PayPal-Auth-Assertion using the platform client ID and receiving seller's payer ID, preferably, or PayPal account email. Supply partner attribution and the required request headers. Create the order with the seller in purchase_units/payee and purchase_units/payment_instruction/disbursement_mode set to DELAYED. Optional platform_fees require separate PARTNER_FEE onboarding. AUTHORIZE places funds on hold after buyer payment. CAPTURE captures immediately after payment while seller disbursement remains delayed. The illustrated capture requires an APPROVED order after buyer checkout. Once PayPal captures the funds, the partner can initiate release by retrieving purchase_units/payments/captures/id from order details and submitting that capture ID as reference_id with reference_type=TRANSACTION_ID to POST /v1/payments/referenced-payouts-items. Otherwise PayPal automatically disburses after 28 days and deducts fees from the seller's funds. The guide does not explicitly define the starting timestamp for that period. Its CREATED order example contains no capture ID, the examples mix sandbox and live hosts, and the final Node example retrieves order details. Its HTTP 200 description therefore does not demonstrate successful payout.

[delayed-disbursement-2026-12-26.md](../../../../raw/paypal-new/platforms/checkout/delayed-disbursement-2026-12-26.md#L11) lines 11, 15, 17, 19, 20, 22, 28, 29, 30, 31, 35, 39, 50, 73, 74, 139, 141, 142, 143, 144, 145, 150, 156, 166, 227, 238, 253, 272, 276, 287, 323, 328, 332, 357, 362, 372, 373, 378, 379, 388, 391, 411 · [July version](../../../../raw/paypal-new/platforms/checkout/delayed-disbursement-2026-07-15.md)

## Positions 22–24

[Route and search evidence](queries/q22-24/2542a8d7012a/input.json) · [Audit responses](queries/q22-24/2542a8d7012a/answer.json)

### 22. PayPal developer portal · Platforms · 3D Secure for Fastlane

[paypal-fastlane](../../../../wiki/concepts/paypal-fastlane.md) → [source-paypal-portal-platforms-checkout-fastlane-3d-secure](../../../../wiki/sources/paypal/source-paypal-portal-platforms-checkout-fastlane-3d-secure.md)

**PASS**  Which December 26 PayPal developer portal route covers Platforms · 3D Secure for Fastlane and what is its scope?

[[paypal-fastlane]] → [[source-paypal-portal-platforms-checkout-fastlane-3d-secure]] → https://developer.paypal.com/platforms/checkout/fastlane/3d-secure. The December 26, 2026 Platforms guide covers Fastlane cardholder authentication through the PayPal JavaScript SDK v5 3DS component or server-side Orders v2, including eligibility, challenges, authentication results, payment completion, vaulting and sandbox testing.

**PASS**  Which party performs 3D Secure and how should the result affect checkout?

The merchant initiates 3DS through PayPal's SDK or Orders v2. The card issuer authenticates the buyer, who completes any required challenge. Authentication applies when required by the issuer or local regulations. The SDK checks eligibility after receiving the payment token and order amount. Orders v2 checks after token generation and order placement, redirects the buyer through the payer-action link before authorization or capture, and verifies the result through GET /v2/checkout/orders/{id} after return. Orders v2 permits one 3DS attempt per transaction. After modal closure or failed authentication, the merchant can process payment, request another card or use the SDK for another verification. Missing SDK results allow retry, another card or Orders v2 processing. For authorization, POSSIBLE means continue because liability might shift to the issuer, NO means stop because liability remains with the merchant, and UNKNOWN means stop and request a retry. Authentication success alone does not establish liability shift. Only Orders v2 exposes enrollment status, where Y means authenticate, N means do not authenticate, U means retry and B means proceed with the order. After successful or unnecessary authentication, process the payment or save the payment method. Fulfill only on COMPLETED capture, request another payment method on DECLINED, hold shipment on PENDING and investigate FAILED before retrying if appropriate.

[3d-secure-2026-12-26.md](../../../../raw/paypal-new/platforms/checkout/fastlane/3d-secure-2026-12-26.md#L6) lines 6, 8, 11, 14, 18, 20, 22, 23, 32, 34, 106, 113, 141, 148, 149, 153, 155, 168, 169, 170, 175, 179, 181, 269, 273, 291, 295, 312, 313, 314, 321, 322, 323, 324, 340, 351, 357, 358, 362, 364, 365, 418, 419, 420, 421, 598 · [July version](../../../../raw/paypal-new/platforms/checkout/fastlane/3d-secure-2026-07-15.md)

### 23. PayPal developer portal · Platforms · Get started with Fastlane

[paypal-fastlane](../../../../wiki/concepts/paypal-fastlane.md) → [source-paypal-portal-platforms-checkout-fastlane-getstarted](../../../../wiki/sources/paypal/source-paypal-portal-platforms-checkout-fastlane-getstarted.md)

**PASS**  Which December 26 PayPal developer portal route covers Platforms · Get started with Fastlane and what is its scope?

[[paypal-fastlane]] → [[source-paypal-portal-platforms-checkout-fastlane-getstarted]] → https://developer.paypal.com/platforms/checkout/fastlane/getstarted. The December 26, 2026 Platforms guide explains optional guest enrollment, returning-member verification by one-time code, prefilled payment and shipping information, and preparation of the sandbox REST app, credentials and development environment. It requires Orders v2 for existing integrations but does not explicitly designate a JavaScript SDK version.

**PASS**  Which prerequisites apply before integrating Fastlane on behalf of sellers?

Use a sandbox business account, which PayPal usually configures for Fastlane automatically. Select an existing REST app or choose Partner when creating one. Verify that both Fastlane and Vault are enabled under Features > Accept Payments and save any changes. Contact the PayPal account representative if an existing app lacks either option. Obtain the app's client ID and secret, configure the documented PayPal and Braintree CSP directives, and generate the SDK client token server-side through POST /v1/oauth2/token using client credentials, response_type=client_token and intent=sdk_init. For seller context, the examples supply PayPal-Auth-Assertion with the platform client ID as iss and the seller merchant ID as payer_id when configured. Supply root domains only, excluding subdomains, wildcards and protocols. Pass the resulting client token to the SDK and retain the secret server-side despite the ambiguous credential wording. Upgrade an existing integration to Orders v2 before integrating Fastlane. Test in sandbox before going live. This guide does not specify separate seller onboarding or production approval requirements.

[getstarted-2026-12-26.md](../../../../raw/paypal-new/platforms/checkout/fastlane/getstarted-2026-12-26.md#L6) lines 6, 7, 8, 11, 15, 19, 25, 29, 30, 31, 32, 44, 45, 52, 54, 61, 63, 64, 65, 66, 68, 72, 73, 74, 75, 79, 83, 92, 93, 94, 95, 96, 97, 102, 107, 108, 110, 111, 112, 113, 114, 151, 153, 195, 196, 348, 353, 354, 367, 368, 369, 381, 382, 383, 384, 385, 402, 406, 408 · [July version](../../../../raw/paypal-new/platforms/checkout/fastlane/getstarted-2026-07-15.md)

### 24. PayPal developer portal · Platforms · Integrate Fastlane

[paypal-fastlane](../../../../wiki/concepts/paypal-fastlane.md) → [source-paypal-portal-platforms-checkout-fastlane-integrate](../../../../wiki/sources/paypal/source-paypal-portal-platforms-checkout-fastlane-integrate.md)

**PASS**  Which December 26 PayPal developer portal route covers Platforms · Integrate Fastlane and what is its scope?

[[paypal-fastlane]] → [[source-paypal-portal-platforms-checkout-fastlane-integrate]] → https://developer.paypal.com/platforms/checkout/fastlane/integrate. The December 26, 2026 Platforms guide covers JavaScript SDK v5 Fastlane checkout on desktop and mobile web across the listed markets, including quick start and flexible integrations, email lookup, member OTP authentication before saved-data retrieval, guest fallback, server-side Orders v2 creation, testing and production onboarding. December expands the documented availability beyond July's US-only scope. Omission of July's separate US merchant shipping restriction does not establish that the restriction was removed.

**PASS**  Where does the platform identify the seller and how does it submit the payment token?

The server-side create-order example carries seller context through PayPal-Auth-Assertion and identifies the platform separately through PayPal-Partner-Attribution-ID using its BN code. The guide does not define the assertion payload or show a separate seller ID or purchase-unit payee field. SDK initialization requires client-id and data-sdk-client-token. Quick start obtains the payment token ID through FastlanePaymentComponent.getPaymentToken(). Flexible checkout uses the selected stored card's ID or FastlaneCardComponent.getPaymentToken() for a new card, supplying billing address and cardholder name even when the name field is disabled. Send the token ID and previously collected device data to the server. The server calls POST /v2/checkout/orders with intent CAPTURE and places the token in payment_source.card.single_use_token alongside item and shipping details, including any newly added address. The example also sends bearer authorization, a unique request ID and PayPal-Client-Metadata-Id. Prerequisites include completing Fastlane setup, migrating legacy APIs to Orders v2, processing cards with PayPal, displaying PayPal alongside the initial email field and collecting billing addresses. Production requires an eligible business account, production onboarding and Advanced Credit and Debit Card Payments, with merchant enrollment following Partner Referral API onboarding.

[integrate-2026-12-26.md](../../../../raw/paypal-new/platforms/checkout/fastlane/integrate-2026-12-26.md#L6) lines 6, 7, 8, 9, 12, 15, 25, 31, 36, 45, 78, 83, 90, 91, 92, 93, 94, 113, 115, 116, 156, 166, 188, 190, 213, 216, 218, 223, 233, 261, 265, 322, 324, 329, 346, 355, 361, 363, 364, 366, 368, 415, 432, 434, 445, 523, 533, 534, 535, 536, 537, 539, 541, 542, 543, 544, 547, 563, 582, 615, 750, 754, 755, 757 · [July version](../../../../raw/paypal-new/platforms/checkout/fastlane/integrate-2026-07-15.md)

## Positions 25–27

[Route and search evidence](queries/q25-27/b805b95cda50/input.json) · [Audit responses](queries/q25-27/b805b95cda50/answer.json)

### 25. PayPal developer portal · Platforms · Fastlane reference

[paypal-fastlane](../../../../wiki/concepts/paypal-fastlane.md) → [source-paypal-portal-platforms-checkout-fastlane-reference](../../../../wiki/sources/paypal/source-paypal-portal-platforms-checkout-fastlane-reference.md)

**PASS**  Which December 26 PayPal developer portal route covers Platforms · Fastlane reference and what is its scope?

[[paypal-fastlane]] → [[source-paypal-portal-platforms-checkout-fastlane-reference]] → https://developer.paypal.com/platforms/checkout/fastlane/reference. The December 26 reference is unversioned and covers Fastlane troubleshooting, FAQs, authentication, vaulting, checkout practices, SDK methods, component configuration, styling and card assets. The separate integration guide explicitly covers JavaScript SDK v5.

**PASS**  Which reference functions identify a shopper and generate a payment token for this integration?

Collect email first. Call identity.lookupCustomerByEmail(email) to obtain customerContextId, then identity.triggerAuthenticationFlow(customerContextId, options) for a recognized shopper. Check authenticationState before using profileData.card.id as the stored-card payment token. Failed, canceled or unmatched authentication requires guest handling. For hosted card fields, call FastlaneCardComponent.getPaymentToken({billingAddress, cardholderName}) with correctly formatted inputs and use the returned PaymentToken.id. The separate v5 quick-start guide also demonstrates FastlanePaymentComponent.getPaymentToken(). Tokens are single-use and expire three hours after issuance. Repeat authentication on every checkout reload so the SDK restores the session or requests another OTP and issues a fresh token. New cards or addresses take effect only after server-side submission of the token and address information through /v2/checkout/orders.

[reference-2026-12-26.md](../../../../raw/paypal-new/platforms/checkout/fastlane/reference-2026-12-26.md#L6) lines 6, 7, 8, 11, 31, 51, 59, 63, 83, 115, 119, 199, 204, 205, 220, 224, 245, 246, 251, 277, 278, 308, 325, 338, 339, 340 · [July version](../../../../raw/paypal-new/platforms/checkout/fastlane/reference-2026-07-15.md) · [Related integrate-2026-12-26.md](../../../../raw/paypal-new/platforms/checkout/fastlane/integrate-2026-12-26.md)

### 26. PayPal developer portal · Platforms · Capture payments immediately

[paypal-platforms](../../../../wiki/concepts/paypal-platforms.md) → [source-paypal-portal-platforms-checkout-immediate-capture](../../../../wiki/sources/paypal/source-paypal-portal-platforms-checkout-immediate-capture.md)

**PASS**  Which December 26 PayPal developer portal route covers Platforms · Capture payments immediately and what is its scope?

[[paypal-platforms]] → [[source-paypal-portal-platforms-checkout-immediate-capture]] → https://developer.paypal.com/platforms/checkout/immediate-capture. The December 26 guide covers server-side Orders v2 order creation, immediate capture, instant seller disbursement and order retrieval. Approved partners must first onboard sellers, obtain an access token and explain Seller Protection exclusions.

**PASS**  How is the recipient identified and when are funds captured and disbursed?

Identify the receiving seller in PayPal-Auth-Assertion using the platform client ID as iss and the seller’s PayPal payer_id preferentially, or the seller’s PayPal account email instead. Specify the ultimate recipient in purchase_units/payee. Create the order with intent CAPTURE and purchase_units/payment_instruction/disbursement_mode set to INSTANT. Platform fees require prior seller onboarding with PARTNER_FEE. Buyer checkout must first cause PayPal to set the order to APPROVED. The partner then calls POST /v2/checkout/orders/{id}/capture to capture the buyer’s funds for immediate disbursement to the seller. Creation and approval alone do not capture funds. Both create examples omit the documented payee and PayPal-Request-ID. December corrects July’s conflicting DELAYED instruction to INSTANT, matching the examples.

[immediate-capture-2026-12-26.md](../../../../raw/paypal-new/platforms/checkout/immediate-capture-2026-12-26.md#L11) lines 11, 15, 21, 22, 23, 24, 28, 32, 43, 44, 52, 53, 66, 67, 136, 137, 138, 143, 148, 156, 185, 192, 217, 228, 243, 262, 266 · [July version](../../../../raw/paypal-new/platforms/checkout/immediate-capture-2026-07-15.md)

### 27. PayPal developer portal · Platforms · Supported payment methods

[paypal-platforms](../../../../wiki/concepts/paypal-platforms.md) → [source-paypal-portal-platforms-checkout-payment-methods](../../../../wiki/sources/paypal/source-paypal-portal-platforms-checkout-payment-methods.md)

**PASS**  Which December 26 PayPal developer portal route covers Platforms · Supported payment methods and what is its scope?

[[paypal-platforms]] → [[source-paypal-portal-platforms-checkout-payment-methods]] → https://developer.paypal.com/platforms/checkout/payment-methods. The December 26 unversioned Platforms checkout table identifies payment methods, payment types, country availability and refund eligibility.

**PASS**  Which method availability or regional restrictions are stated in this table?

PayPal links to its country-support list. Pay Later lists Australia, France, Germany, Italy, Spain, the United Kingdom and the United States. PayPal Credit lists the United States and United Kingdom. Venmo lists the United States only. American Express, Discover, Mastercard and Visa link separately to PayPal Checkout and Advanced Credit and Debit Card Payments country coverage. All these rows support refunds without specifying a window. The bank redirects restrict buyers to Belgium for Bancontact, Poland for BLIK and Przelewy24, Austria for EPS, the Netherlands for iDEAL and Italy for MyBank. All six permit sellers in PayPal-supported countries except Brazil, Russia and Japan, with refunds within 180 days. Pay upon Invoice lists German buyers and refunds within 180 days, with no seller-country restriction specified in its row. July’s merchant-country wording became seller-country wording without changing those restrictions.

[payment-methods-2026-12-26.md](../../../../raw/paypal-new/platforms/checkout/payment-methods-2026-12-26.md#L11) lines 11, 15, 17, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33 · [July version](../../../../raw/paypal-new/platforms/checkout/payment-methods-2026-07-15.md)

## Positions 28–30

[Route and search evidence](queries/q28-30/36f25a9bc115/input.json) · [Audit responses](queries/q28-30/36f25a9bc115/answer.json)

### 28. PayPal developer portal · Platforms · Save payment methods for purchase later

[paypal-platforms](../../../../wiki/concepts/paypal-platforms.md) → [source-paypal-portal-platforms-checkout-save-payment-methods-purchase-later](../../../../wiki/sources/paypal/source-paypal-portal-platforms-checkout-save-payment-methods-purchase-later.md)

**PASS**  Which December 26 PayPal developer portal route covers Platforms · Save payment methods for purchase later and what is its scope?

[[paypal-index]] → [[paypal-platforms]] → [[source-paypal-portal-platforms-checkout-save-payment-methods-purchase-later]]. The December 26, 2026 guide at https://developer.paypal.com/platforms/checkout/save-payment-methods/purchase-later covers saving payment methods for future charges, such as after a free trial expires, without requiring the payer to be present or check out again.

**PASS**  Which flows allow a platform to save a payment method for subsequent purchases?

The JavaScript SDK supports client-side or server-side integration, while the Payment Method Tokens API is server-side. Both list PayPal, Venmo, and credit or debit cards. Client-only JavaScript SDK integrations can save only PayPal Wallets. PayPal recommends combining client-side and server-side integration to save additional methods. December adds Venmo to both descriptions compared with July, while retaining the client-only restriction.

[purchase-later-2026-12-26.md](../../../../raw/paypal-new/platforms/checkout/save-payment-methods/purchase-later-2026-12-26.md#L11) lines 11, 15, 17, 19, 21, 23, 25, 27, 31 · [July version](../../../../raw/paypal-new/platforms/checkout/save-payment-methods/purchase-later-2026-07-15.md)

### 29. PayPal developer portal · Platforms · Customize the Checkout experience

[Direct raw reference](../../../../raw/paypal-new/platforms/checkout/standard/customize-2026-12-26.md)

**PASS**  Which December 26 PayPal developer portal route covers Platforms · Customize the Checkout experience and what is its scope?

[[paypal-index]] → [[raw/paypal-new/platforms/checkout/standard/customize-2026-12-26]]. The December 26, 2026 route https://developer.paypal.com/platforms/checkout/standard/customize is the feature directory for extending Platforms Standard Checkout.

**PASS**  Which customization choices does the guide offer and what is the relevant checkout scope?

PayPal recommends starting with cancellation confirmation and user-input validation. Other choices cover authorization with later capture, button styling and placement, standalone buttons, messaging, funding-source display, custom card-form submission, contact and shipping modules, error and funding-failure handling, multiseller and recurring payments, overcharge reapproval, buyer identification, line-item and order details, Pay Now versus Continue, and single-page applications. The directory covers Standard Checkout. December adds custom card-form submission and omits July's App Switch entry. That omission alone does not establish that App Switch support ended.

[customize-2026-12-26.md](../../../../raw/paypal-new/platforms/checkout/standard/customize-2026-12-26.md#L9) lines 9, 12, 16, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42 · [July version](../../../../raw/paypal-new/platforms/checkout/standard/customize-2026-07-15.md)

### 30. PayPal developer portal · Platforms · Accept multiseller payments

[paypal-platforms](../../../../wiki/concepts/paypal-platforms.md) → [source-paypal-portal-platforms-checkout-standard-customize-multiseller-payments](../../../../wiki/sources/paypal/source-paypal-portal-platforms-checkout-standard-customize-multiseller-payments.md)

**PASS**  Which December 26 PayPal developer portal route covers Platforms · Accept multiseller payments and what is its scope?

[[paypal-index]] → [[paypal-platforms]] → [[source-paypal-portal-platforms-checkout-standard-customize-multiseller-payments]]. The December 26, 2026 route https://developer.paypal.com/platforms/checkout/standard/customize/multiseller-payments covers Platforms Standard Checkout using Orders v2. Buyers check out once across multiple sellers. Each seller receives a separately settled transaction, and the buyer sees separate transactions on the payment method used.

**PASS**  How does the order represent multiple sellers and what limits or partial outcomes should a platform handle?

Create an order with intent CAPTURE and up to 10 purchase units, specifying each seller's payee and amount. Each unit requires a reference_id when there are multiple units. An omitted payee defaults to the API caller. Platform fees are optional. JavaScript SDK integrations must supply both merchant-id and data-merchant-id. Direct PayPal buyers to the approval link and capture only after checkout sets the order to APPROVED. PayPal attempts every unit and captures as many as available funds cover. HTTP 201 means every unit was captured. HTTP 207 means PARTIALLY_COMPLETED, requiring inspection of each unit's capture status by reference_id for COMPLETED or DECLINED outcomes. HTTP 422 means none succeeded and includes per-unit errors. If processing exceeds 20 seconds, HTTP 504 requires retrieving the latest status with GET /v2/checkout/orders/{id}. A timeout does not establish capture failure.

[multiseller-payments-2026-12-26.md](../../../../raw/paypal-new/platforms/checkout/standard/customize/multiseller-payments-2026-12-26.md#L11) lines 11, 15, 17, 26, 31, 32, 34, 35, 39, 56, 57, 61, 142, 143, 144, 145, 151, 152, 153, 157, 199, 210, 211, 380, 382, 383, 385, 389, 391, 392, 537, 573, 576 · [July version](../../../../raw/paypal-new/platforms/checkout/standard/customize/multiseller-payments-2026-07-15.md)

## Positions 31–33

[Route and search evidence](queries/q31-33/b889e8ba538d/input.json) · [Audit responses](queries/q31-33/b889e8ba538d/answer.json)

### 31. PayPal developer portal · Configure your sandbox and live accounts

[paypal-platforms](../../../../wiki/concepts/paypal-platforms.md) → [source-paypal-portal-platforms-create-account](../../../../wiki/sources/paypal/source-paypal-portal-platforms-create-account.md)

**PASS**  Which December 26 PayPal developer portal route covers Configure your sandbox and live accounts and what is its scope?

[[paypal-index]] → [[paypal-platforms]] → [[source-paypal-portal-platforms-create-account]] → https://developer.paypal.com/platforms/create-account. The December 26, 2026 guide covers PayPal Complete Payments partner sandbox and live API caller accounts, REST credentials, OAuth access tokens, partner identification, approval and platform-fee settlement.

**PASS**  What accounts and credentials does a partner need for sandbox and production?

Sandbox testing is permitted before partner approval. Use an existing or new PayPal account to create a REST app in the developer dashboard. Select Platform for the automatically configured Platform Partner App sandbox account, or Merchant for embedded integration to choose the API caller account. Use personal and business sandbox accounts to simulate buyers and sellers respectively. Retrieve the app's client ID and secret, and use the sandbox email and generated password to inspect results. Production requires completed sandbox testing, partner approval through the platform information form, a confirmed PayPal Business account and live configuration with a PayPal representative. A personal account can be upgraded. Unapproved live platform API calls return 401 Unauthorized. Share each environment's client ID with the PayPal account manager. Select the correct environment and exchange its client ID and secret for a bearer token using the client credentials grant. Reuse it until expiry, then request another. A unique BN code supports revenue attribution and is required for reporting. Partners and sellers need separate PayPal accounts with distinct permanent merchant or payer IDs. The configured live account no longer holds a PayPal balance. PayPal recommends a new dedicated account. For platform fees, link and confirm a bank account, obtain PayPal feature configuration and include the permissions scope in Partner Referrals during seller onboarding to avoid repeat onboarding. Reserve the partner account for fees, keep its balance empty and use another account for seller or direct buyer payments to avoid automatic bank transfers.

[create-account-2026-12-26.md](../../../../raw/paypal-new/platforms/create-account-2026-12-26.md#L6) lines 6, 11, 15, 17, 21, 27, 29, 31, 39, 41, 49, 50, 54, 58, 59, 60, 61, 65, 66, 68, 72, 76, 86, 99, 101, 118, 122, 131, 137, 141, 147 · [July version](../../../../raw/paypal-new/platforms/create-account-2026-07-15.md) · [Related set-up-partner-account-2026-12-26.md](../../../../raw/paypal-new/platforms/embedded-integration/set-up-partner-account-2026-12-26.md)

### 32. PayPal developer portal · Accept and manage payments with embedded integration

[paypal-embedded-integration](../../../../wiki/concepts/paypal-embedded-integration.md) → [source-paypal-portal-platforms-embedded-integration-accept-manage-payments](../../../../wiki/sources/paypal/source-paypal-portal-platforms-embedded-integration-accept-manage-payments.md)

**PASS**  Which December 26 PayPal developer portal route covers Accept and manage payments with embedded integration and what is its scope?

[[paypal-index]] → [[paypal-embedded-integration]] → [[source-paypal-portal-platforms-embedded-integration-accept-manage-payments]] → https://developer.paypal.com/platforms/embedded-integration/accept-manage-payments. The December 26, 2026 guide directs platforms to resources for accepting and managing payments for merchants through embedded integration.

**PASS**  What can a seller do within the platform and which integration path is required?

The platform can integrate merchant payment methods and checkout flows, capture authorized payments and transfer money, process refunds at any stage through the Refunds API, implement customer dispute resolution and generate daily reports for reconciliation, revenue management and operational insights. Refund requests include PayPal-Partner-Attribution-Id for tracking and PayPal-Auth-Assertion containing a JWT for merchant authentication. The guide links to Standard Checkout for payment acceptance and Immediate Capture for capture and transfer. Fastlane is available by default with Expanded Checkout on embedded integration without additional enablement. The guide does not establish that sellers personally perform every operation within the platform or that Expanded Checkout is mandatory for all payment operations.

[accept-manage-payments-2026-12-26.md](../../../../raw/paypal-new/platforms/embedded-integration/accept-manage-payments-2026-12-26.md#L6) lines 6, 7, 8, 11, 15, 19, 21, 25, 29, 31, 35, 39 · [July version](../../../../raw/paypal-new/platforms/embedded-integration/accept-manage-payments-2026-07-15.md)

### 33. PayPal developer portal · Build merchant onboarding with the Partner SDK

[paypal-embedded-integration](../../../../wiki/concepts/paypal-embedded-integration.md) → [source-paypal-portal-platforms-embedded-integration-build-merchant-onboarding-flow](../../../../wiki/sources/paypal/source-paypal-portal-platforms-embedded-integration-build-merchant-onboarding-flow.md)

**PASS**  Which December 26 PayPal developer portal route covers Build merchant onboarding with the Partner SDK and what is its scope?

[[paypal-index]] → [[paypal-embedded-integration]] → [[source-paypal-portal-platforms-embedded-integration-build-merchant-onboarding-flow]] → https://developer.paypal.com/platforms/embedded-integration/build-merchant-onboarding-flow. The December 26, 2026 guide covers Partner SDK v1 embedded merchant onboarding, including loading, initialization, rendering, callbacks and merchant status verification. The v5 security guidance link does not change the SDK version.

**PASS**  How does the platform launch onboarding and determine the seller's result?

Obtain the merchant onboarding URL from Partner Referrals and a browser-safe OAuth client token. Load the v1 sandbox.partner.js script only for development and testing, switching to partner.js for live deployment. Initialize window.Paypal.onboard.initialize() with the client token as accessToken and referral URL as actionUrl, optionally supplying styling and callbacks. Render with window.Paypal.onboard.render() using a block-level container ID on a dedicated logged-in platform page. onComplete() runs immediately before the Done page and can mean successful provisioning, additional information needed, uploaded documents awaiting review or denied provisioning. It does not establish readiness. onError handles onboarding failures, including exhausted retries, while onSDKError handles SDK failures and retry behavior. Determine the result through server-side webhooks for account creation, verification-status changes and account updates, acknowledging receipt and verifying the notification source before acting, or poll with periodic GET requests using the referral tracking_id. Obtain polling endpoints from the PayPal account manager. Verify that each required capability is ACTIVE. RECEIVE_MONEY covers PayPal, Pay Later and Venmo, with separate capabilities for bank withdrawals, card fields, vaulting, Google Pay and Apple Pay. APPROVED means temporarily unavailable. PENDING, NEED_DATA and IN-REVIEW require additional data through PayPal. SUSPENDED, REVOKED, DENY and INACTIVE prevent use. The separate embedded integration overview limits eligibility to US partners.

[build-merchant-onboarding-flow-2026-12-26.md](../../../../raw/paypal-new/platforms/embedded-integration/build-merchant-onboarding-flow-2026-12-26.md#L6) lines 6, 11, 15, 21, 23, 25, 35, 36, 37, 41, 43, 44, 45, 46, 67, 68, 81, 82, 96, 100, 101, 102, 103, 120, 122, 137, 163, 168, 169, 170, 174, 175, 176, 177, 178, 184, 186, 190, 191, 192, 193, 194, 195, 199, 200, 201, 202 · [July version](../../../../raw/paypal-new/platforms/embedded-integration/build-merchant-onboarding-flow-2026-07-15.md) · [Related overview-2026-12-26.md](../../../../raw/paypal-new/platforms/embedded-integration/overview-2026-12-26.md)

## Positions 34–36

[Route and search evidence](queries/q34-36/e3a722feb233/input.json) · [Audit responses](queries/q34-36/e3a722feb233/answer.json)

### 34. PayPal developer portal · Create a partner referral URL and client token

[paypal-embedded-integration](../../../../wiki/concepts/paypal-embedded-integration.md) → [source-paypal-portal-platforms-embedded-integration-create-onboarding-credentials](../../../../wiki/sources/paypal/source-paypal-portal-platforms-embedded-integration-create-onboarding-credentials.md)

**PASS**  Which December 26 PayPal developer portal route covers Create a partner referral URL and client token and what is its scope?

The December 26, 2026 guide is https://developer.paypal.com/platforms/embedded-integration/create-onboarding-credentials, reached through [[paypal-embedded-integration]] → [[source-paypal-portal-platforms-embedded-integration-create-onboarding-credentials]]. It covers obtaining a partner referral URL through Partner Referrals v2 and a browser-safe client token through OAuth v1 to initialize the Partner SDK for embedded merchant onboarding.

**PASS**  Who creates the referral URL and client token and what must each request supply?

The partner platform requests both credentials from PayPal server-side. For the referral, POST JSON to `/v2/customer/partner-referrals` with a valid bearer access token. Supply `operations` with `API_INTEGRATION` and its required integration preferences, the SDK integration method and PayPal-provided organization, `products` containing `PPCP`, `legal_consents` reflecting merchant consent, and the partner's unique merchant `tracking_id`. December's prose requires `tracking_id` although the table leaves it unmarked. The sample uses `THIRD_PARTY`, `VERIFY_WITH_PAYPAL` and a legal country code. The table is explicitly nonexhaustive. Without `SHARE_DATA_CONSENT`, PayPal does not store customer data. HTTP 201 returns the single-use `action_url` needed by the SDK. The separate `self` link supports GET to reinitialize it, and refresh uses the Partner Payer ID or original `tracking_id`. For the client token, POST form-encoded data to `/v1/oauth2/token` with Basic authorization using Base64-encoded client ID and secret, `grant_type=client_credentials`, `response_type=client_token`, `intent=sdk_init` and `domains[]` containing root domains without subdomains, wildcards or protocols. After HTTP 200, verify that the returned `access_token` is a client token before passing it to the SDK. Standard access tokens must remain server-side. December specifies nine hours (32,400 seconds), resolving July's conflicting 15-minute prose and 32,400-second example.

[create-onboarding-credentials-2026-12-26.md](../../../../raw/paypal-new/platforms/embedded-integration/create-onboarding-credentials-2026-12-26.md#L11) lines 11, 15, 19, 24, 25, 26, 30, 31, 33, 34, 36, 37, 44, 48, 49, 52, 53, 64, 70, 86, 87, 88, 89, 90, 91, 92, 96, 100, 101, 103, 109, 111, 113, 116, 117, 118, 119, 123, 128, 129, 130, 145, 154, 156, 160, 161, 165, 166 · [July version](../../../../raw/paypal-new/platforms/embedded-integration/create-onboarding-credentials-2026-07-15.md)

### 35. PayPal developer portal · Manage merchant services for embedded integration (BETA)

[paypal-embedded-integration](../../../../wiki/concepts/paypal-embedded-integration.md) → [source-paypal-portal-platforms-embedded-integration-manage-merchant-services](../../../../wiki/sources/paypal/source-paypal-portal-platforms-embedded-integration-manage-merchant-services.md)

**PASS**  Which December 26 PayPal developer portal route covers Manage merchant services for embedded integration (BETA) and what is its scope?

The December 26, 2026 BETA guide is https://developer.paypal.com/platforms/embedded-integration/manage-merchant-services, reached through [[paypal-embedded-integration]] → [[source-paypal-portal-platforms-embedded-integration-manage-merchant-services]]. It covers partner-controlled merchant account servicing through co-branded and embedded experiences, including role-based action permissions.

**PASS**  Which services are available and how is access to the beta described?

Merchants can access their co-branded partner payments account by logging in directly through the partner platform or signing in to PayPal.com and switching profiles. Embedded action widgets provide important task alerts and action buttons, with follow-up flows also embedded in the partner platform. Partners control which experiences and services merchants can access and use role-based access control to determine permitted actions for each merchant role. The guide labels the offering BETA but specifies no beta eligibility criteria, enrollment process, invitation requirement or approval procedure. The documented login methods describe merchant account access, not admission to the beta.

[manage-merchant-services-2026-12-26.md](../../../../raw/paypal-new/platforms/embedded-integration/manage-merchant-services-2026-12-26.md#L6) lines 6, 7, 8, 11, 15, 17, 19, 21, 22, 24, 26 · [July version](../../../../raw/paypal-new/platforms/embedded-integration/manage-merchant-services-2026-07-15.md)

### 36. PayPal developer portal · Build action widgets for embedded integration

[paypal-embedded-integration](../../../../wiki/concepts/paypal-embedded-integration.md) → [source-paypal-portal-platforms-embedded-integration-manage-merchant-services-build-action-widgets](../../../../wiki/sources/paypal/source-paypal-portal-platforms-embedded-integration-manage-merchant-services-build-action-widgets.md)

**PASS**  Which December 26 PayPal developer portal route covers Build action widgets for embedded integration and what is its scope?

The December 26, 2026 guide is https://developer.paypal.com/platforms/embedded-integration/manage-merchant-services/build-action-widgets, reached through [[paypal-embedded-integration]] → [[source-paypal-portal-platforms-embedded-integration-manage-merchant-services-build-action-widgets]]. It covers loading, initializing and rendering the Partner SDK's v1 servicing script to embed merchant account action widgets.

**PASS**  What is required to initialize and show the action widgets?

Load `https://www.paypalobjects.com/sdk/v1/js/sandbox.servicing.js` for development and testing or `https://www.paypalobjects.com/sdk/v1/js/servicing.js` for live deployment, following the SDK security guidance. Call `window.PayPal.ACTION_WIDGETS.initialize()` with `payerId` identifying the merchant's spoke account, `partnerId` identifying the partner and `targetElementId` identifying a visible block-level HTML container in the platform's authenticated experience. `style` is optional. Render the initialized servicing experience in that container. The SDK prompts merchants to sign in with PayPal Business credentials in a pop-up. December calls this login temporary but does not specify a replacement. The guide does not require the onboarding referral URL or client token for widget initialization. Widgets appear according to merchant circumstances, including incomplete onboarding, pending disputes or a hold requiring action to release funds.

[build-action-widgets-2026-12-26.md](../../../../raw/paypal-new/platforms/embedded-integration/manage-merchant-services/build-action-widgets-2026-12-26.md#L11) lines 11, 15, 17, 19, 21, 22, 30, 36, 37, 38, 42, 44, 45, 46, 47, 49, 65, 67, 69, 70, 72, 74, 78, 80, 82, 90, 94, 98 · [July version](../../../../raw/paypal-new/platforms/embedded-integration/manage-merchant-services/build-action-widgets-2026-07-15.md)

## Positions 37–39

[Route and search evidence](queries/q37-39/6d3cfa2dab5a/input.json) · [Audit responses](queries/q37-39/6d3cfa2dab5a/answer.json)

### 37. PayPal developer portal · Configure role-based access control for embedded integration

[paypal-embedded-integration](../../../../wiki/concepts/paypal-embedded-integration.md) → [source-paypal-portal-platforms-embedded-integration-manage-merchant-services-configure-rbac](../../../../wiki/sources/paypal/source-paypal-portal-platforms-embedded-integration-manage-merchant-services-configure-rbac.md)

**PASS**  Which December 26 PayPal developer portal route covers Configure role-based access control for embedded integration and what is its scope?

The December 26, 2026 guide is Configure role-based access control for embedded integration at https://developer.paypal.com/platforms/embedded-integration/manage-merchant-services/configure-rbac. The wiki route is [[paypal-index]] → [[paypal-embedded-integration]] → [[source-paypal-portal-platforms-embedded-integration-manage-merchant-services-configure-rbac]]. It covers component-level access to merchants’ embedded experiences across transaction management, reporting, analytics management, money movement, disputes management and marketing.

**PASS**  Which permissions or roles control access and who configures them?

Partners define organization-specific roles such as PARTNER_MANAGED_US_ORG and work with their account manager to configure each role’s permissions. Permissions can allow transaction viewing while restricting refunds or limit access to particular reports. The merchant interface renders dynamically according to those permissions. The platform automatically assigns roles during PayPal Business account creation and maps existing page-level permissions during migration. Core money movement permissions, including View Balance and Add Funds, remain enabled by default. RBAC works with existing APIs and adds role management endpoints. The guide does not provide an exhaustive role or permission catalog.

[configure-rbac-2026-12-26.md](../../../../raw/paypal-new/platforms/embedded-integration/manage-merchant-services/configure-rbac-2026-12-26.md#L11) lines 11, 15, 17, 18, 19, 20, 21, 22, 24, 26, 28, 30, 32 · [July version](../../../../raw/paypal-new/platforms/embedded-integration/manage-merchant-services/configure-rbac-2026-07-15.md)

### 38. PayPal developer portal · Merchant onboarding flows for embedded integration

[paypal-embedded-integration](../../../../wiki/concepts/paypal-embedded-integration.md) → [source-paypal-portal-platforms-embedded-integration-merchant-onboarding-flows](../../../../wiki/sources/paypal/source-paypal-portal-platforms-embedded-integration-merchant-onboarding-flows.md)

**PASS**  Which December 26 PayPal developer portal route covers Merchant onboarding flows for embedded integration and what is its scope?

The December 26, 2026 guide is Merchant onboarding flows for embedded integration at https://developer.paypal.com/platforms/embedded-integration/merchant-onboarding-flows. The wiki route is [[paypal-index]] → [[paypal-embedded-integration]] → [[source-paypal-portal-platforms-embedded-integration-merchant-onboarding-flows]]. It covers merchant onboarding steps, verification outcomes and webhook events after Partner SDK integration.

**PASS**  Which merchant flows can the platform choose and when does each apply?

The guide documents two merchant flows determined by existing PayPal account status. It does not establish unrestricted platform selection. Existing merchants select Set up faster and easier, sign into a qualified PayPal business account and consent to data sharing. Verified accounts receive instant approval and can process payments immediately. Unverified accounts require additional profile information and verification documents, with payment capabilities enabled only after PayPal approval. Merchants without PayPal accounts select Add info on your own, create a primary business account, consent to data sharing and provide business and beneficial owner details. PayPal attempts instant verification or requests supporting documents. Failed instant verification triggers a document-upload status notification, and rejected documents generate no webhook in this flow. In both flows PayPal creates a partner delegated merchant account and sends CUSTOMER.MANAGED-ACCOUNT.ACCOUNT-CREATED with account_id. ACCOUNT-UPDATED reports submitted profile changes where applicable, and ACCOUNT-STATUS-CHANGED reports verification progress or completion. Account creation alone does not establish payment readiness.

[merchant-onboarding-flows-2026-12-26.md](../../../../raw/paypal-new/platforms/embedded-integration/merchant-onboarding-flows-2026-12-26.md#L11) lines 11, 15, 19, 23, 25, 26, 27, 28, 30, 32, 37, 39, 40, 41, 42, 44, 45, 46, 48, 49, 50, 55, 57, 58, 59, 60, 62, 63, 64, 66, 67, 68, 69, 70 · [July version](../../../../raw/paypal-new/platforms/embedded-integration/merchant-onboarding-flows-2026-07-15.md)

### 39. PayPal developer portal · Embedded integration overview

[paypal-embedded-integration](../../../../wiki/concepts/paypal-embedded-integration.md) → [source-paypal-portal-platforms-embedded-integration-overview](../../../../wiki/sources/paypal/source-paypal-portal-platforms-embedded-integration-overview.md)

**PASS**  Which December 26 PayPal developer portal route covers Embedded integration overview and what is its scope?

The December 26, 2026 guide is Embedded integration overview at https://developer.paypal.com/platforms/embedded-integration/overview. The wiki route is [[paypal-index]] → [[paypal-embedded-integration]] → [[source-paypal-portal-platforms-embedded-integration-overview]]. It covers embedded merchant onboarding, payments and servicing within the partner’s own branded platform, including eligibility and the end-to-end responsibilities of partners, merchants and PayPal. Availability is limited to US partners.

**PASS**  Which partner and merchant activities does the embedded flow cover?

The partner obtains a merchant signup referral URL through the Partner Referrals API, generates a client token, initializes the PayPal embedded onboarding SDK and embeds the onboarding flow in its platform. The merchant onboards to PayPal Complete Payments using an existing PayPal business account or creating one, supplies business details, consents to data sharing and completes required verification. PayPal creates the merchant account, sends webhooks and verification status changes to the partner, and returns account details when the partner queries the APIs. The broader embedded experience includes pre-built account and payout management interfaces, payment and payout components, and support for KYC and AML requirements.

[overview-2026-12-26.md](../../../../raw/paypal-new/platforms/embedded-integration/overview-2026-12-26.md#L11) lines 11, 15, 17, 23, 24, 25, 26, 27, 31, 35, 37, 38, 39, 41, 43, 44, 45, 47, 49, 50, 51, 53, 55, 57 · [July version](../../../../raw/paypal-new/platforms/embedded-integration/overview-2026-07-15.md)

## Positions 40–42

[Route and search evidence](queries/q40-42/da2f8e25c74c/input.json) · [Audit responses](queries/q40-42/da2f8e25c74c/answer.json)

### 40. PayPal developer portal · Soft descriptors and Partner SDK styles

[paypal-embedded-integration](../../../../wiki/concepts/paypal-embedded-integration.md) → [source-paypal-portal-platforms-embedded-integration-reference](../../../../wiki/sources/paypal/source-paypal-portal-platforms-embedded-integration-reference.md)

**PASS**  Which December 26 PayPal developer portal route covers Soft descriptors and Partner SDK styles and what is its scope?

The December 26, 2026 route is https://developer.paypal.com/platforms/embedded-integration/reference, reached through [[paypal-index]] → [[paypal-embedded-integration]] → [[source-paypal-portal-platforms-embedded-integration-reference]]. It covers merchant transaction soft descriptors for Orders v2 and delegated merchant accounts, plus Partner SDK appearance customization through PayPal theme tokens.

**PASS**  Which descriptor constraints and Partner SDK styling options are documented?

Soft descriptors identify purchases on customer statements and transaction histories. The limit is 22 characters, and PayPal trims merchant names as needed. The Orders v2 Create Order descriptor takes precedence, with PayPal adding any required prefix. If omitted, PayPal uses the descriptor assigned when the partner delegated merchant account was created. If neither exists, PayPal applies internal logic. Wallet transactions use PAYPAL*SOFT_DESCRIPTOR, unbranded American Express uses PP*SOFT_DESCRIPTOR, and unbranded Visa, Mastercard and Discover use SOFT_DESCRIPTOR without a prefix. During Partner SDK initialization, supply custom styles in PayPal theme token format. PayPal applies overrides over its default theme using vanilla-extract. Available token groups include size, spacing, elevation, motion, borders, typography, blur and color. The example overrides high-contrast text and primary header and button colors, including hover and active states. December explicitly identifies Orders v2 where July referred to the Orders API, with unchanged descriptor precedence, formats and styling example.

[reference-2026-12-26.md](../../../../raw/paypal-new/platforms/embedded-integration/reference-2026-12-26.md#L11) lines 11, 15, 19, 21, 23, 27, 28, 29, 33, 37, 41, 45, 46, 50, 54, 60, 63, 64, 65, 73, 77, 127, 156, 180, 240, 258, 792, 795, 1022 · [July version](../../../../raw/paypal-new/platforms/embedded-integration/reference-2026-07-15.md)

### 41. PayPal developer portal · Set up a partner account for embedded integration

[paypal-embedded-integration](../../../../wiki/concepts/paypal-embedded-integration.md) → [source-paypal-portal-platforms-embedded-integration-set-up-partner-account](../../../../wiki/sources/paypal/source-paypal-portal-platforms-embedded-integration-set-up-partner-account.md)

**PASS**  Which December 26 PayPal developer portal route covers Set up a partner account for embedded integration and what is its scope?

The December 26, 2026 route is https://developer.paypal.com/platforms/embedded-integration/set-up-partner-account, reached through [[paypal-index]] → [[paypal-embedded-integration]] → [[source-paypal-portal-platforms-embedded-integration-set-up-partner-account]]. It covers partner and merchant account relationships, platform approval, sandbox and live configuration, and branding assets for embedded merchant onboarding.

**PASS**  Which partner account settings or credentials are required before onboarding?

Submit the platform information form for PayPal review. PayPal Complete Payments requires partner approval for live use. Unapproved calls return 401 Unauthorized, with sandbox testing explicitly permitted before approval. The partner API caller account handles all API calls. Each partner-managed PDMA inherits its parent org account's billing details, fee structure, settlement type and pricing. Multiple org accounts are permitted. Each PDMA, the merchant's separate primary business account and any optional partner fee account require a confirmed bank account. The guide directs partners to create a Platform REST app through the sandbox API caller account, obtain API credentials and then configure the live account. The linked configuration guide specifically directs embedded integrations to select Merchant under Type to choose the API caller account. Obtain the environment-specific client ID and client secret, share the respective client IDs with the PayPal account manager for configuration, and exchange credentials for an access token for REST calls. Live setup requires an approved PayPal Business account. If collecting platform fees, arrange PayPal configuration and include the permissions scope in the Partner Referrals request during seller onboarding. Share horizontal and square monogram logo URLs with the account manager, preferably as SVG assets. December documents the account requirements without specifying that every merchant account must already exist before onboarding or repeating July's PDMA creation timing.

[set-up-partner-account-2026-12-26.md](../../../../raw/paypal-new/platforms/embedded-integration/set-up-partner-account-2026-12-26.md#L11) lines 11, 15, 19, 27, 28, 29, 37, 38, 42, 54, 55, 57, 58, 63, 67, 69, 73, 77, 81, 85, 86, 90, 91, 95 · [July version](../../../../raw/paypal-new/platforms/embedded-integration/set-up-partner-account-2026-07-15.md) · [Related create-account-2026-12-26.md](../../../../raw/paypal-new/platforms/create-account-2026-12-26.md)

### 42. PayPal developer portal · Test and go live with embedded integration

[paypal-embedded-integration](../../../../wiki/concepts/paypal-embedded-integration.md) → [source-paypal-portal-platforms-embedded-integration-test-go-live](../../../../wiki/sources/paypal/source-paypal-portal-platforms-embedded-integration-test-go-live.md)

**PASS**  Which December 26 PayPal developer portal route covers Test and go live with embedded integration and what is its scope?

The December 26, 2026 route is https://developer.paypal.com/platforms/embedded-integration/test-go-live, reached through [[paypal-index]] → [[paypal-embedded-integration]] → [[source-paypal-portal-platforms-embedded-integration-test-go-live]]. It covers Partner SDK v1 embedded merchant onboarding tests, sandbox verification failures and the transition to live operation.

**PASS**  What must the partner test or replace before enabling live usage?

Validate successful and unsuccessful onboarding flows in the sandbox. The customer identification program test values are case-sensitive. For individual merchant name, date of birth, Social Security number or address verification, enter DECLINED in the Primary Account User first name and expect code 310. For legal entity business address, identity or registration verification, enter DECLINED in both the business name and Primary Account User first name and expect 321, 322 or 323. For beneficial owner name, date of birth, Social Security number or address verification, enter DECLINED in the Primary Account User first name and expect 500, 501 or 502. For live operation, change the SDK script from https://www.paypalobjects.com/sdk/v1/js/sandbox.partner.js to https://www.paypalobjects.com/sdk/v1/js/partner.js and the API base from https://api-m.sandbox.paypal.com to https://api-m.paypal.com. Replace the sandbox client ID and client secret with their live equivalents, confirm that the live PayPal Business account is approved for embedded integration, then deploy and test the live integration. December retains July's scenarios, codes and approval requirements while correcting the sandbox SDK URL formatting.

[test-go-live-2026-12-26.md](../../../../raw/paypal-new/platforms/embedded-integration/test-go-live-2026-12-26.md#L11) lines 11, 15, 19, 21, 23, 27, 29, 33, 35, 39, 43, 49, 50, 56, 57, 59, 61 · [July version](../../../../raw/paypal-new/platforms/embedded-integration/test-go-live-2026-07-15.md)

## Positions 43–45

[Route and search evidence](queries/q43-45/32f248299fc9/input.json) · [Audit responses](queries/q43-45/32f248299fc9/answer.json)

### 43. PayPal developer portal · Integrate PayPal Complete Payments

[paypal-platforms](../../../../wiki/concepts/paypal-platforms.md) → [source-paypal-portal-platforms-get-started](../../../../wiki/sources/paypal/source-paypal-portal-platforms-get-started.md)

**PASS**  Which December 26 PayPal developer portal route covers Integrate PayPal Complete Payments and what is its scope?

The December 26, 2026 route is https://developer.paypal.com/platforms/get-started, reached through [[paypal-platforms]] → [[source-paypal-portal-platforms-get-started]]. Integrate PayPal Complete Payments covers marketplace and payments-platform integration from partner onboarding through production launch. It specifies no SDK version.

**PASS**  What onboarding and integration steps does the guide require for platforms?

Submit the platform information form describing the business, products and services for PayPal's assessment and approval. Only approved partners have platform access. Unapproved API calls return 401 Unauthorized, although sandbox credentials permit testing before approval. Create a Platform REST app in the sandbox API caller account, obtain credentials and then configure the live account. Choose a solution considering seller onboarding, payment methods, disputes, refunds and reporting. Build and test in sandbox. Sellers can onboard before payment, after payment or through software. PayPal recommends before-payment onboarding because it supports both checkout packages, subject to some limitations. PayPal Checkout supports Pay Later buttons and messaging and Venmo. Expanded Checkout adds customizable credit and debit card fields. Configure applicable back-end operations, including refunds, partner attribution, webhooks and reporting through SFTP or Transaction Search v1. Sellers handle disputes in the PayPal Account Resolution Center. Complete the integration checklist and, after testing, contact the PayPal representative with both accounts' email addresses and client IDs. After checklist completion, the representative can copy the sandbox configuration to the live account.

[get-started-2026-12-26.md](../../../../raw/paypal-new/platforms/get-started-2026-12-26.md#L11) lines 11, 15, 19, 21, 25, 29, 31, 32, 33, 34, 38, 42, 46, 47, 48, 50, 56, 62, 63, 67, 73, 74, 75, 76, 77, 81, 85 · [July version](../../../../raw/paypal-new/platforms/get-started-2026-07-15.md)

### 44. PayPal developer portal · Integration checklist

[paypal-platforms](../../../../wiki/concepts/paypal-platforms.md) → [source-paypal-portal-platforms-integration-checklist](../../../../wiki/sources/paypal/source-paypal-portal-platforms-integration-checklist.md)

**PASS**  Which December 26 PayPal developer portal route covers Integration checklist and what is its scope?

The December 26, 2026 route is https://developer.paypal.com/platforms/integration-checklist, reached through [[paypal-platforms]] → [[source-paypal-portal-platforms-integration-checklist]]. This is the platform partner's pre-production evidence and readiness checklist for PayPal review. It covers API calls, sandbox transactions, account details, recordings and an integration questionnaire. It specifies no JavaScript SDK version.

**PASS**  Which checks must a partner complete before production?

Complete the checklist before contacting the assigned PayPal representative for go-live review. Partner approval is required. Send both API_Calls.txt, containing every call's title, HTTP request with headers and parameters, and response, and Integration_Checklist.txt, containing the remaining evidence and answers. Record two completed sandbox sales with all flow calls, order IDs and debug IDs, one refund mandatory for delayed disbursement, and one completed sale using a billing agreement ID mandatory for billing agreements. Record the sandbox REST app email, client ID and webhook subscriptions. Link recordings of seller connection, buyer purchases including multiple items where applicable, every supported checkout method, a declined payment and available seller tools. Answer the questionnaire with screenshots when available. Document the referral API or alternative onboarding method, product_name, PAYMENT and REFUND features, and applicable permissions for partner fees, delayed disbursement, dispute reading and updating, and merchant information. Before enabling seller payments, check GET /v1/customer/partners/{partner_id}/merchant-integrations/{merchant_id} for payments_receivable=true, primary_email_confirmed=true and nonempty oauth_third_party permissions matching the required features. For PPCP, confirm vetting_status=SUBSCRIBED even in sandbox and gate advanced cards on CUSTOM_CARD_PROCESSING capabilities. Check JavaScript SDK button rendering and checkout handling, responsive horizontal buynow product buttons, responsive vertical cart or checkout buttons, order creation only after buyer selection, individual line items, successful payment, applicable refunds, BN attribution on each payment, correct PayPal capitalization, direct navigation and equal button prominence. Check INSTRUMENT_DECLINED recovery by restarting payment, major desktop and mobile browsers, transaction-status monitoring when subscribed to webhooks, and two-step standard PayPal checkout. Question 9 directs NO_SHIPPING for orders without shipping information when charging immediately on return, but also discusses shipping-dependent amount changes and specifies both PAY_NOW with commit=true and CONTINUE for the same scenario, including post-PayPal payment-method and address display. The guide does not resolve that conflict. Confirm SFTP report delivery when using partner features, storage of the PayPal-Debug-Id response header and any additional observations. December explicitly requires two files, tightening July's wording. The checkout contradiction persists.

[integration-checklist-2026-12-26.md](../../../../raw/paypal-new/platforms/integration-checklist-2026-12-26.md#L15) lines 15, 19, 30, 34, 39, 42, 45, 51, 55, 57, 62, 65, 73, 74, 75, 81, 83, 85, 87, 89, 94, 98, 102, 106, 110, 114, 115, 116, 117, 118, 122, 124, 125, 126, 130, 136, 140, 141, 145, 149, 153, 157, 161, 165, 169, 173, 175, 176, 177, 181, 185, 189, 193, 197, 203, 209, 215, 221 · [July version](../../../../raw/paypal-new/platforms/integration-checklist-2026-07-15.md) · [Related get-started-2026-12-26.md](../../../../raw/paypal-new/platforms/get-started-2026-12-26.md)

### 45. PayPal developer portal · Troubleshoot PayPal Complete Payments integrations

[paypal-platforms](../../../../wiki/concepts/paypal-platforms.md) → [source-paypal-portal-platforms-troubleshoot](../../../../wiki/sources/paypal/source-paypal-portal-platforms-troubleshoot.md)

**PASS**  Which December 26 PayPal developer portal route covers Troubleshoot PayPal Complete Payments integrations and what is its scope?

The December 26, 2026 route is https://developer.paypal.com/platforms/troubleshoot, reached through [[paypal-platforms]] → [[source-paypal-portal-platforms-troubleshoot]]. Troubleshoot PayPal Complete Payments integrations is explicitly labeled JavaScript SDK v5 and ADVANCED. It covers partner integration, testing, seller readiness, live-account issues and support escalation.

**PASS**  How can a platform diagnose seller onboarding or payment issues?

For TRANSACTION_REFUSED with intent=auth, verify that the seller completed onboarding and granted the app permission before authorization. For Partner Referrals returning Something went wrong, reduce third_party_details to at most 10 values. For Orders v2 NOT_AUTHORIZED, check the PayPal-Auth-Assertion JWT, including the calling party and seller identity. The guide accepts signed or unsigned JWTs and recommends an unsigned assertion with algorithm none, an empty signature and payer_id rather than a changeable email. The error can also occur during sandbox refunds. For sandbox USER_BUSINESS_ERROR or NOT_AUTHORIZED, check that the merchant ID belongs to sandbox. Supply the BN code through the JavaScript SDK script's data-partner-attribution-id attribute. Include Orders v2 request-body line items for mandatory pre-launch compliance review. If primary_email_confirmed is false, tell the seller to confirm their email before receiving payments. If payments_receivable is false, explain the account restriction. Warn sellers that disconnecting prevents PayPal services on their site. For missing or pending live payments, verify the seller's PayPal account. For missing webhooks, check the documented PayPal server IP allowlist, whose captured formatting contains stray § separators. For rate limits, contact the technical account manager or merchant technical support with the IP addresses or ranges requiring allowlisting. The PayPal representative supports testing through 30 days after launch, after which issues go to merchant technical support. Partners lacking a representative should submit the platform information form. Use the separate Merchant Technical Support login and Contact Us, provide the affected seller's primary email for prioritization, choosing the most significant account if several are affected, and include the environment, impact, urgency, investigation and diagnostic evidence without API passwords.

[troubleshoot-2026-12-26.md](../../../../raw/paypal-new/platforms/troubleshoot-2026-12-26.md#L6) lines 6, 12, 14, 17, 21, 25, 29, 33, 37, 39, 43, 47, 49, 51, 53, 57, 60, 65, 69, 86, 115, 117, 119, 121, 123, 125, 133, 136, 141, 145, 149, 151, 157, 161, 169, 173, 183, 189, 190, 191, 193, 196, 197 · [July version](../../../../raw/paypal-new/platforms/troubleshoot-2026-07-15.md)

## Positions 46–48

[Route and search evidence](queries/q46-48/c29955a6e5e8/input.json) · [Audit responses](queries/q46-48/c29955a6e5e8/answer.json)

### 46. PayPal developer portal · Move your app to the live environment

[paypal-developer-integration](../../../../wiki/concepts/paypal-developer-integration.md) → [source-paypal-portal-api-rest-production](../../../../wiki/sources/paypal/source-paypal-portal-api-rest-production.md)

**PASS**  Which December 26 PayPal developer portal route covers Move your app to the live environment and what is its scope?

[[paypal-index]] → [[paypal-developer-integration]] → [[source-paypal-portal-api-rest-production]] → https://developer.paypal.com/api/rest/production. The December 26 guide covers moving a tested website or mobile application from sandbox to live accounts holding real balances. It covers policy compliance, live credentials, the live API host, application registration and review, REST app management, and the go-live checklist. It does not specify an SDK version.

**PASS**  Which credentials and endpoints change from sandbox to live and what must be checked afterward?

Replace sandbox credentials with the application owner's live API credentials wherever API calls are made. The guide identifies a User ID, Password and Signature, permits an API certificate as an alternative and recommends the assigned signature. The sandbox AppID will not work live. Replace the sandbox host with https://api-m.paypal.com. The guide does not specify the sandbox hostname or a REST client-ID and secret migration procedure. Obtain credentials and submit through My Apps & Credentials → Live using a verified Premier or Business account. The final checklist specifically requires Business account verification. Register before accessing live servers. Merchant API calls may begin upon registration, with final approval following review. PayPal gives a 24–72-hour review window, although timing varies and expedited review is unavailable. Monitor the submission page and email. Answer reviewer questions before continuing live calls, since review pauses until all requests are answered. No contact during or after review indicates passage. Mass Pay requires allowlisting before launch. Contact Customer Service to enable Mass Pay, reference transactions or AddressVerify. Before launch, check live profile and Seller Preferences, including applicable IPN and invoice settings, all API hosts and credentials, third-party seller authorizations and any SDK API profile with its environment set to live. Review live app settings and webhooks, then use the Live Transactions and Webhooks Events views to inspect activity. July called the destination production and documented the same live host and principal registration restrictions.

[production-2026-12-26.md](../../../../raw/paypal-new/api/rest/production-2026-12-26.md#L11) lines 11, 15, 19, 20, 21, 22, 23, 27, 29, 30, 34, 35, 39, 43, 45, 46, 48, 54, 56, 57, 59, 63, 65, 69, 73, 75, 77, 91, 93, 94, 95, 97, 103, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114 · [July version](../../../../raw/paypal-new/api/rest/production-2026-07-15.md) · [Related accounts-2026-12-26.md](../../../../raw/paypal-new/sandbox-testing/accounts-2026-12-26.md)

### 47. PayPal developer portal · REST unprocessable entity errors

[paypal-developer-integration](../../../../wiki/concepts/paypal-developer-integration.md) → [source-paypal-portal-api-rest-troubleshooting-rest-unprocessable-entity](../../../../wiki/sources/paypal/source-paypal-portal-api-rest-troubleshooting-rest-unprocessable-entity.md)

**PASS**  Which December 26 PayPal developer portal route covers REST unprocessable entity errors and what is its scope?

[[paypal-index]] → [[paypal-developer-integration]] → [[source-paypal-portal-api-rest-troubleshooting-rest-unprocessable-entity]] → https://developer.paypal.com/api/rest/troubleshooting/rest_unprocessable_entity. The December 26 REST troubleshooting guide maps UNPROCESSABLE_ENTITY issues to their affected APIs, possible causes, operational effects and resolutions. Its entries cover Billing Agreements, Payments v1 and v2, Orders v2 and Vault v3, with applicability specified separately for each issue.

**PASS**  What does an unprocessable entity response mean and how should a developer investigate the reported issue?

UNPROCESSABLE_ENTITY means the requested action could not be performed, was semantically incorrect or failed business validation. Identify the returned issue and affected API version, then follow that issue's cause, impact and resolution. Check relevant request values and identifiers, resource status, prior successful or pending operations, account permissions and configuration, payment methods and transaction details. Establish the existing outcome before retrying because an earlier authorization or capture may already have succeeded. For Orders v2 INVALID_PATCH_OPERATION, PayPal rejects the PATCH and leaves the order unchanged. Use replace for an existing property being updated, add for an absent property being created and remove only for a present property. Check the Orders v2 patch reference for field-specific support, which this capture does not enumerate. For PAYER_CANNOT_PAY, check both accounts, available funds, payment-method validity, account information, verification, restrictions, risk screening and processor declines. Review transaction details and offer another payment method. Unexpectedly high volume warrants contacting PayPal Merchant Technical Support with the transaction ID. The December guide names Billing Agreements and Orders v2 for this issue, although its Billing Agreements link targets deprecated Payments v1. December adds the PATCH entry and expands PAYER_CANNOT_PAY beyond July's Billing Agreements coverage. Persistent issues or further questions can go to paypal-techsupport.com.

[rest_unprocessable_entity-2026-12-26.md](../../../../raw/paypal-new/api/rest/troubleshooting/rest_unprocessable_entity-2026-12-26.md#L9) lines 9, 13, 15, 16, 18, 20, 46, 49, 79, 82, 85, 90, 191, 213, 219, 268, 270, 274, 275, 277, 278, 279, 281, 282, 283, 287, 288, 292, 293, 294, 296, 297, 298, 368, 375, 379, 389, 419, 423, 424, 425, 431, 434, 462, 463, 464, 555, 557, 558, 562, 565, 568, 571, 574, 577, 581, 584, 600, 604, 607, 610, 613, 616, 618, 619, 642, 645, 689, 790, 795, 841 · [July version](../../../../raw/paypal-new/api/rest/troubleshooting/rest_unprocessable_entity-2026-07-15.md)

### 48. PayPal developer portal · REST validation errors

[paypal-developer-integration](../../../../wiki/concepts/paypal-developer-integration.md) → [source-paypal-portal-api-rest-troubleshooting-rest-validation-error](../../../../wiki/sources/paypal/source-paypal-portal-api-rest-troubleshooting-rest-validation-error.md)

**PASS**  Which December 26 PayPal developer portal route covers REST validation errors and what is its scope?

[[paypal-index]] → [[paypal-developer-integration]] → [[source-paypal-portal-api-rest-troubleshooting-rest-validation-error]] → https://developer.paypal.com/api/rest/troubleshooting/rest_validation_error. The December 26 guide, titled Invalid request or validation error, covers request validation failures that halt checkout. Orders v2 reports the five documented issue codes under INVALID_REQUEST. Payments v1 returns generic VALIDATION_ERROR. General guidance applies to Payments v1 and Orders v2 responses without a specific issue code. July provided only combined general guidance.

**PASS**  How should the developer locate an invalid field and correct a validation error?

Inspect the API error response to locate the exact field or array, reported issue and rejection reason. For Orders v2, use INVALID_ARRAY_MIN_ITEMS to identify an array needing at least its required minimum number of items. For INVALID_PARAMETER_SYNTAX, correct the named field using the API reference's required format or regex. The guide lists affected field paths at lines 109–135. INVALID_PARAMETER_VALUE means the format is correct but the value must be replaced with a supported one. For INVALID_STRING_LENGTH, adjust the value to the permitted minimum and maximum. For MISSING_REQUIRED_PARAMETER, supply the missing field with a valid value. For Payments v1 or Orders v2 without a specific issue code, check required fields, values, data types, currency codes and amount formatting, JSON validity, account status or configuration, and API-version compatibility. Correct the identified problem before resending the request. Contact paypal-techsupport.com if the problem persists or further questions remain.

[rest_validation_error-2026-12-26.md](../../../../raw/paypal-new/api/rest/troubleshooting/rest_validation_error-2026-12-26.md#L9) lines 9, 13, 15, 17, 18, 20, 22, 26, 29, 32, 35, 37, 40, 41, 45, 46, 51, 52, 54, 55, 56, 58, 59, 61, 67, 68, 69, 79, 80, 82, 83, 85, 91, 92, 102, 103, 105, 106, 107, 109, 111, 135, 137, 143, 144, 154, 155, 157, 158, 160, 166, 176, 177, 179, 180, 182, 188, 198, 199, 201, 202 · [July version](../../../../raw/paypal-new/api/rest/troubleshooting/rest_validation_error-2026-07-15.md)

## Positions 49–51

[Route and search evidence](queries/q49-51/6297de4432db/input.json) · [Audit responses](queries/q49-51/6297de4432db/answer.json)

### 49. PayPal developer portal · Browser support for JavaScript SDK v5

[paypal-web-sdk](../../../../wiki/concepts/paypal-web-sdk.md) → [source-paypal-portal-reference-guidelines-browser-support](../../../../wiki/sources/paypal/source-paypal-portal-reference-guidelines-browser-support.md)

**PASS**  Which December 26 PayPal developer portal route covers Browser support for JavaScript SDK v5 and what is its scope?

[[paypal-index]] → [[paypal-web-sdk]] → [[source-paypal-portal-reference-guidelines-browser-support]] → https://developer.paypal.com/reference/guidelines/browser-support. The December guide covers JavaScript SDK v5 payment buttons, supported desktop and mobile browsers, polyfills, content security policy, web views, pop-up blockers and browser-specific limitations.

**PASS**  Which browser or webview exclusions apply and which SDK version does the guide address?

The guide explicitly addresses JavaScript SDK v5. Unlisted browsers might work without guaranteed compatibility. Internet Explorer is unlisted, while desktop Edge 14 and later is listed. Intranet or trusted mode disrupts checkout in either browser by blocking iframe and pop-up interaction. The documented scenario requires an employee browsing a company-owned domain in either browser on a corporate device under a policy that automatically assigns that mode. Buttons continue to work in third-party web views, but PayPal prohibits merchants from loading their own sites in a web view as an unsupported integration. Pop-up blockers are discouraged even though buttons continue to work. July used an unversioned heading and already described merchant-controlled web views as unsupported.

[browser-support-2026-12-26.md](../../../../raw/paypal-new/reference/guidelines/browser-support-2026-12-26.md#L6) lines 6, 11, 14, 18, 20, 24, 25, 26, 27, 28, 30, 34, 38, 49, 51, 52, 56, 60, 64, 66, 68, 69, 70, 71, 72, 74, 82, 84 · [July version](../../../../raw/paypal-new/reference/guidelines/browser-support-2026-07-15.md)

### 50. PayPal developer portal · Information security guidelines

[paypal-developer-integration](../../../../wiki/concepts/paypal-developer-integration.md) → [source-paypal-portal-reference-guidelines-info-security-guidelines](../../../../wiki/sources/paypal/source-paypal-portal-reference-guidelines-info-security-guidelines.md)

**PASS**  Which December 26 PayPal developer portal route covers Information security guidelines and what is its scope?

[[paypal-index]] → [[paypal-developer-integration]] → [[source-paypal-portal-reference-guidelines-info-security-guidelines]] → https://developer.paypal.com/reference/guidelines/info-security-guidelines. The December page is titled Security guidelines and best practices. It covers secure communications and applications for PayPal integrations, plus developer requirements specific to pre-approval capabilities for nonrecurring, nonsubscription merchant-initiated billing. No-login pre-approvals require express user consent. Applications must not display PayPal pages in WebViews or similar custom browsers.

**PASS**  What does the guide require for transport and protection of API credentials?

PayPal requires TLS 1.2 or higher for all HTTPS connections and HTTP/1.1 for all connections. The guide directs developers to retire obsolete 1024-bit roots, use SHA-256 certificates, negotiate the highest TLS version automatically, avoid hard-coded ciphers and enable perfect forward secrecy without restricting DHE or ECDHE. It gives no explicit API-credential storage, exposure or rotation requirements. Its credential-specific controls concern customer authentication for no-login pre-approvals. Login passwords require encrypted transmission and non-reversible server storage, login credentials must be collected on HTTPS pages with EV certificates, and sensitive communications require TLS. Session tokens must be unpredictable and transmitted only in secure sessions. These controls do not establish a specific API-secret management policy.

[info-security-guidelines-2026-12-26.md](../../../../raw/paypal-new/reference/guidelines/info-security-guidelines-2026-12-26.md#L6) lines 6, 14, 18, 20, 21, 25, 45, 49, 53, 55, 59, 69, 73, 77, 89, 93, 95, 97, 99, 111, 117, 119, 121, 123, 125, 127, 129, 147, 149, 159, 161 · [July version](../../../../raw/paypal-new/reference/guidelines/info-security-guidelines-2026-07-15.md)

### 51. PayPal developer portal · Sandbox accounts

[paypal-developer-integration](../../../../wiki/concepts/paypal-developer-integration.md) → [source-paypal-portal-sandbox-testing-accounts](../../../../wiki/sources/paypal/source-paypal-portal-sandbox-testing-accounts.md)

**PASS**  Which December 26 PayPal developer portal route covers Sandbox accounts and what is its scope?

[[paypal-index]] → [[paypal-developer-integration]] → [[source-paypal-portal-sandbox-testing-accounts]] → https://developer.paypal.com/sandbox-testing/accounts. The December Sandbox accounts guide covers creating and managing personal and business test accounts, changing passwords, duplication, linking and deletion for simulated PayPal transactions without moving real money.

**PASS**  What is the difference between personal and business sandbox accounts and how are they used in tests?

A personal sandbox account represents the buyer and a business sandbox account represents the seller. A typical test uses one of each. At first Developer Dashboard login, PayPal creates both default accounts and supplies sandbox API credentials with the default business account. Use each account's email address to identify it in test API calls and its email and password to sign into the sandbox. Create additional buyers or sellers for multi-party scenarios such as marketplace payments to several sellers. Accounts can be created through Testing Tools > Sandbox Accounts, duplicated after successful creation or bulk uploaded. July described default provisioning at developer registration, while December specifies first Dashboard login.

[accounts-2026-12-26.md](../../../../raw/paypal-new/sandbox-testing/accounts-2026-12-26.md#L6) lines 6, 7, 8, 14, 18, 22, 23, 25, 27, 31, 33, 35, 39, 47, 58, 60, 71, 75, 83, 85, 92, 94 · [July version](../../../../raw/paypal-new/sandbox-testing/accounts-2026-07-15.md)

## Positions 52–53

[Route and search evidence](queries/q52-53/7085fd2388e5/input.json) · [Audit responses](queries/q52-53/7085fd2388e5/answer.json)

### 52. PayPal developer portal · Agent Ready overview

[agentic-commerce](../../../../wiki/concepts/agentic-commerce.md) → [source-paypal-portal-agent-ready-overview](../../../../wiki/sources/paypal/source-paypal-portal-agent-ready-overview.md)

**PASS**  Which December 26 PayPal developer portal route covers Agent Ready overview and what is its scope?

[[paypal-index]] → [[agentic-commerce]] → [[source-paypal-portal-agent-ready-overview]] → https://developer.paypal.com/agent-ready/overview. The December 26, 2026 guide covers how Braintree and PayPal merchants can accept AI-initiated payments using existing merchant accounts and processing relationships while AI assistants handle product discovery and checkout orchestration. It compares two protocols across three integration paths.

**PASS**  Which integration paths does Agent Ready describe and how should a merchant choose?

Choose by AI platform, payment provider and credential handling. ACP through Braintree suits merchants building ChatGPT Apps or enabling ChatGPT shopping discovery. Customers authorize PayPal and the app receives a delegated payment token for Braintree processing. UCP through Braintree suits merchants already integrating Google Pay who want discovery and the Buy button in Google AI Mode and Gemini. Customers use Google Wallet and Google returns a single-use token for Braintree processing. UCP through PayPal suits direct, connected or embedded PayPal merchants with Google Pay enabled who want checkout in Google AI Mode and Gemini. Merchants forward Google's encrypted checkout credential through Orders v2 for PayPal to decrypt and process. December adds this third path to July's two Braintree paths.

[overview-2026-12-26.md](../../../../raw/paypal-new/agent-ready/overview-2026-12-26.md#L9) lines 9, 13, 15, 19, 20, 21, 25, 27, 28, 32, 34, 35, 37, 39, 40, 42, 44, 45, 47, 51, 52, 53, 54 · [July version](../../../../raw/paypal-new/agent-ready/overview-2026-07-15.md)

### 53. PayPal developer portal · Log in with PayPal button construction

[paypal-login-with-paypal](../../../../wiki/concepts/paypal-login-with-paypal.md) → [source-paypal-portal-log-in-build-button](../../../../wiki/sources/paypal/source-paypal-portal-log-in-build-button.md)

**PASS**  Which December 26 PayPal developer portal route covers Log in with PayPal button construction and what is its scope?

[[paypal-index]] → [[paypal-login-with-paypal]] → [[source-paypal-portal-log-in-build-button]] → https://developer.paypal.com/log-in/build-button. The December 26, 2026 guide covers manually constructing a Log in with PayPal button, selecting a custom design or PayPal-hosted branded image, constructing the authorization URL, customizing the login flow and receiving an authorization code. PayPal advises against self-hosting its branded image.

**PASS**  Which endpoint parameters does the button need and what is returned after authorization?

Each button selection calls the documented sandbox endpoint https://www.sandbox.paypal.com/connect with flowEntry=static, client_id set to the app's sandbox or live client ID, scope containing a space-separated list including openid, and an encoded redirect_uri matching the Return URL configured in Apps & Credentials. The guide supplies no live endpoint. The sample includes state without establishing it as required. Optional response_type=code requests an authorization code. Use id_token only under direct instruction from the integration team. Omit fullPage for a mini browser or set fullPage=true for a full-page flow in the same tab. After successful login and consent to share basic information, PayPal appends the authorization code as the code parameter to the Return URL. The example also includes scope. Obtaining an access token is a separate next step. December changes July's sandbox template from /signin/authorize to /connect, while both captures' multiline examples use /connect/.

[build-button-2026-12-26.md](../../../../raw/paypal-new/log-in/build-button-2026-12-26.md#L11) lines 11, 15, 19, 21, 23, 25, 29, 32, 37, 38, 39, 44, 45, 46, 47, 52, 56, 57, 61, 65, 70, 71, 76 · [July version](../../../../raw/paypal-new/log-in/build-button-2026-07-15.md)
