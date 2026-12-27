# B48 retrieval audit

Each group received three assigned captures with two fixed questions per capture. The audit used the installed pages and verified evidence. It measures assisted retrieval on the named documents.

All routes start at [the root index](../../../../wiki/index.md) and continue through [the Braintree index](../../../../wiki/braintree-index.md). For a curated guide the next steps are the reciprocal concept and source. Direct references lead straight to the raw file. For every page the coordinator checked the SDK, URL, hash and sibling filenames. The input records list related sources and additional evidence. The primary December 26 capture was read in full, with representative line numbers recorded for each pair.

## Positions 1–3

[Route and search evidence](queries/q01-03/050171db9701/input.json) · [Audit responses](queries/q01-03/050171db9701/answer.json)

### 1. Braintree 3DS step-by-step integration (JavaScript v3)

[braintree-3d-secure](../../../../wiki/concepts/braintree-3d-secure.md) → [source-braintree-docs-guides-3d-secure-step-by-step-integration-javascript-v3](../../../../wiki/sources/braintree/source-braintree-docs-guides-3d-secure-step-by-step-integration-javascript-v3.md)

**PASS**  Where does the December Braintree wiki route me for 3DS step-by-step integration on JavaScript v3 and which task does the document cover?

[[braintree-index]] → [[braintree-3d-secure]] → [[source-braintree-docs-guides-3d-secure-step-by-step-integration-javascript-v3]]. The December 26, 2026 JavaScript v3 guide covers client-side 3DS card verification with Hosted Fields and the alternative server-side GraphQL lookup and challenge flow.

**PASS**  How does the web client start verification and what needs to reach the server?

Generate a client token on the server using the same merchant account ID as the subsequent transaction or verification. Hosted Fields requires SDK 3.92.0+, with the client, three-d-secure and hosted-fields components. Create the 3DS instance with version 2 because version 1 is deprecated. Call verifyCard() with amount, nonce and bin, implement onLookupComplete and call next(). Vaulted cards require a server-generated nonce first. Additional device collection through collectDeviceData is optional from 3.94.0. An enrolled cardholder may face an issuer challenge. Send the resulting response.nonce to the server. The authentication ID is also available in response.threeDSecureInfo.threeDSecureAuthenticationId. For the alternative server lookup, send the prepareLookup payload obtained using nonce and bin, or supply browser information directly. performThreeDSecureLookup requires device data through dfReferenceId or browserInformation and may consume the original payment method and return a new single-use method. Initialize the client challenge only when required. The example submits the resulting nonce when liability shifts and leaves submission to the merchant's discretion otherwise.

[v3-2026-12-26.md](../../../../raw/braintree/docs/guides/3d-secure/step-by-step-integration/javascript/v3-2026-12-26.md#L1) lines 1, 2, 11, 13, 58, 68, 70, 83, 85, 86, 87, 103, 107, 116, 121, 171, 181, 183, 205, 209, 214, 215, 216, 229, 231, 291, 296, 299, 302, 305

### 2. Braintree ACH Direct Debit client integration (JavaScript v3)

[braintree-payment-methods](../../../../wiki/concepts/braintree-payment-methods.md) → [source-braintree-docs-guides-ach-client-side-javascript-v3](../../../../wiki/sources/braintree/source-braintree-docs-guides-ach-client-side-javascript-v3.md)

**PASS**  Where does the December Braintree wiki route me for ACH Direct Debit client integration on JavaScript v3 and which task does the document cover?

[[braintree-index]] → [[braintree-payment-methods]] → [[source-braintree-docs-guides-ach-client-side-javascript-v3]]. The December 26, 2026 JavaScript v3 guide covers ACH Direct Debit client implementation for eligible merchants outside Drop-in UI, including usBankAccount initialization, bank information collection, authorization mandates, tokenization and the handoff for server-side verification.

**PASS**  How do network checks and micro-transfers differ in the client workflow?

Both methods collect the same bank and ownership information and customer consent. Display the exact applicable standing or one-time mandate near the final purchase button and pass it as mandateText during tokenization. Send tokenizedPayload.nonce to the server to vault the account and trigger verification separately. Tokenization alone does not verify the account. With network_check, the server checks account and routing numbers by default, with optional customer_verification under verification_add_ons for personal or business information. Check the returned verification status. PROCESSOR_DECLINED with code 2046 or 2092 requires delivery of the prescribed Giact consumer notice. With micro_transfers, two deposits below $1 each are followed immediately by one reversing debit. The customer should see PAYPAL on the statement. Prompt for both deposit amounts and confirm through the API, with at most five attempts. Status changes from pending to verified only after customer confirmation and successful settlement of all credits and debits. Both methods require verified status before charging with the vaulted payment method token. A one-time charge using an unverified account nonce fails.

[v3-2026-12-26.md](../../../../raw/braintree/docs/guides/ach/client-side/javascript/v3-2026-12-26.md#L1) lines 1, 2, 9, 13, 14, 15, 16, 17, 23, 25, 33, 34, 35, 36, 37, 38, 42, 44, 52, 56, 57, 58, 60, 61, 63, 64, 65, 67, 68, 106, 152, 161, 235, 237, 238, 244, 246, 248, 250, 252, 258, 279, 311

### 3. Braintree Apple Pay client integration (JavaScript v3)

[braintree-apple-pay](../../../../wiki/concepts/braintree-apple-pay.md) → [source-braintree-docs-guides-apple-pay-client-side-javascript-v3](../../../../wiki/sources/braintree/source-braintree-docs-guides-apple-pay-client-side-javascript-v3.md)

**PASS**  Where does the December Braintree wiki route me for Apple Pay client integration on JavaScript v3 and which task does the document cover?

[[braintree-index]] → [[braintree-apple-pay]] → [[source-braintree-docs-guides-apple-pay-client-side-javascript-v3]]. The December 26, 2026 JavaScript v3 guide covers Apple Pay on the web through Safari's Apple Pay API, including capability checks, session creation, merchant validation, payment tokenization and server nonce handoff. It requires SDK 3.4.0+. Drop-in uses separate instructions.

**PASS**  Which capability checks precede the Apple Pay flow and what is sent to the server?

Check that window.ApplePaySession exists, supportsVersion accepts the intended session version (3 in the example), and canMakePayments() succeeds. Successfully create the Braintree client and Apple Pay instance before displaying the button. The guide specifies iOS 10+ with a Secure Element in Safari or SFSafariViewController, or macOS 10.12+ in Safari with an authorizing iPhone or Apple Watch. Testing requires an environment-matched iCloud account. Create a fresh session and call begin() on an explicit customer gesture using a secure page and valid payment request. Register the callbacks before beginning the session. Validate the merchant through performValidation and completeMerchantValidation. On authorization, tokenize event.payment.token through Braintree and send payload.nonce to your server. Requested billing and shipping information may also be sent, with billing postal code recommended. Transact with the nonce before reporting success and report failure on tokenization error. Visa recurring payments require MPAN support, although unsupported networks may return DPANs. Recurring, automatic reload and deferred payment request structures require Safari 16.5+.

[v3-2026-12-26.md](../../../../raw/braintree/docs/guides/apple-pay/client-side/javascript/v3-2026-12-26.md#L1) lines 1, 2, 7, 9, 13, 30, 31, 33, 38, 45, 47, 51, 62, 69, 76, 115, 117, 136, 137, 138, 153, 155, 156, 164, 168, 185, 202, 227, 231, 237, 245, 269, 271, 279, 283, 286, 288, 289, 291, 293, 323, 331

## Positions 4–6

[Route and search evidence](queries/q04-06/ebc2ac1be64e/input.json) · [Audit responses](queries/q04-06/ebc2ac1be64e/answer.json)

### 4. Braintree Client SDK setup (JavaScript v3)

[braintree-web-sdk](../../../../wiki/concepts/braintree-web-sdk.md) → [source-braintree-docs-guides-client-sdk-setup-javascript-v3](../../../../wiki/sources/braintree/source-braintree-docs-guides-client-sdk-setup-javascript-v3.md)

**PASS**  Where does the December Braintree wiki route me for Client SDK setup on JavaScript v3 and which task does the document cover?

[[braintree-index]] → [[braintree-web-sdk]] → [[source-braintree-docs-guides-client-sdk-setup-javascript-v3]]. The December 26, 2026 JavaScript v3 Client SDK setup guide compares preformatted Drop-in with custom Hosted Fields and explains how to load and initialize the SDK for Hosted Fields.

**PASS**  How can the SDK be loaded and what modules are needed for the chosen implementation?

Load components directly from Braintree’s servers using script tags, install braintree-web@latest-3 through npm for a bundler such as Browserify or Webpack, or use AMD with Require.js. The custom Hosted Fields implementation requires the client and hosted-fields components. Load additional payment components only as needed. Create an authorized client before initializing Hosted Fields, using callbacks or promises. Braintree recommends updating every component to its latest version. The displayed 3.147.0 is an example version. Drop-in has separate integration instructions.

[v3-2026-12-26.md](../../../../raw/braintree/docs/guides/client-sdk/setup/javascript/v3-2026-12-26.md#L9) lines 9, 11, 15, 17, 21, 26, 27, 28, 36, 40, 48, 53, 56, 61, 62, 64, 67, 77, 80, 84, 97, 106, 107, 111, 115, 133, 136, 143

### 5. Braintree Dispute evidence requirements (Node.js)

[braintree-server-sdk](../../../../wiki/concepts/braintree-server-sdk.md) → [source-braintree-docs-guides-disputes-evidence-requirements-node](../../../../wiki/sources/braintree/source-braintree-docs-guides-disputes-evidence-requirements-node.md)

**PASS**  Where does the December Braintree wiki route me for Dispute evidence requirements on Node.js and which task does the document cover?

[[braintree-index]] → [[braintree-server-sdk]] → [[source-braintree-docs-guides-disputes-evidence-requirements-node]]. The December 26, 2026 unversioned Node.js guide explains how merchants with Control Panel dispute access identify disputes requiring compelling evidence, select and categorize documentation, and finalize their API response.

**PASS**  How should a merchant locate compelling evidence requirements for a particular dispute?

Look up the dispute’s reason code and match it against the complete list at lines 35–46, then consult the permitted-category table at lines 71–84 and the file and text requirements at lines 86–128. The rules cover specified fraud and nonreceipt disputes across Visa, Mastercard, Discover and American Express, including empty reason codes. Other codes have no specific evidence or categorization requirement. Codes 83, 1010, 1030 and 1040 exclude PROOF_OF_AUTHORIZED_SIGNER and LEGIT_PAYMENTS_FOR_SAME_MERCHANDISE. Other listed codes permit all categories. For Discover disputes initiated on or after April 17, 2026, check 4868 and 4537. Older or in-flight card-not-present disputes may retain 7030 or UA02. Categorize each item, use the required file or text submission method and satisfy any supporting-item requirements. The Node example omits a required supporting item for PRIOR_NON_DISPUTED_TRANSACTION_ID. Braintree automatically includes evidence of Braintree refunds in Submitted_For_Settlement, Settling or Settled status, allowing finalization without additional evidence. Merchants must supply evidence of external refunds when compelling evidence is required. Finalize before the reply-by date or Braintree will not forward the response to the bank. Without a timely response, Braintree sends an acceptance on the merchant’s behalf and the merchant loses the right to contest. Missing or miscategorized evidence may cause validation errors and reduce the chance of winning. The beta recommendations offering provides additional guidance.

[node-2026-12-26.md](../../../../raw/braintree/docs/guides/disputes/evidence-requirements/node-2026-12-26.md#L9) lines 9, 13, 15, 16, 17, 23, 31, 35, 46, 48, 52, 54, 56, 60, 64, 66, 67, 69, 71, 74, 75, 76, 77, 84, 88, 105, 112, 116, 125, 128, 132, 140, 147, 154, 158, 161, 165

### 6. Braintree Drop-in setup and integration (JavaScript v3)

[braintree-web-drop-in](../../../../wiki/concepts/braintree-web-drop-in.md) → [source-braintree-docs-guides-drop-in-setup-and-integration-javascript-v3](../../../../wiki/sources/braintree/source-braintree-docs-guides-drop-in-setup-and-integration-javascript-v3.md)

**PASS**  Where does the December Braintree wiki route me for Drop-in setup and integration on JavaScript v3 and which task does the document cover?

[[braintree-index]] → [[braintree-web-drop-in]] → [[source-braintree-docs-guides-drop-in-setup-and-integration-javascript-v3]]. The December 26, 2026 JavaScript v3 Web Drop-in guide covers installing and authorizing the browser payment UI, configuring payment methods, retrieving a payment method nonce and submitting it to the server.

**PASS**  What does the client produce and what lifecycle dates apply to this integration?

Create Drop-in in a container with a Control Panel tokenization key or server-generated client token. Only cards are enabled by default. Additional payment methods require configuration. A button calls requestPaymentMethod to retrieve a payment method payload containing payload.nonce for submission to the server. A customer ID in the client token does not automatically vault Venmo, Apple Pay or Google Pay. The December website dates Drop-in deprecation to October 1, 2026, ending new features, improvements and bug fixes while payment processing remains supported until October 1, 2027. Starting October 1, 2027, SDK assistance ends and processing may be suspended at any time. This does not establish an automatic processing shutdown. Braintree directs merchants to migrate to the Braintree JavaScript SDK as soon as possible. The supplemental Web Drop-in README at 5e6de78 conflicts by giving September 1, 2026 and September 1, 2027 respectively. The named December website guide governs this answer.

[v3-2026-12-26.md](../../../../raw/braintree/docs/guides/drop-in/setup-and-integration/javascript/v3-2026-12-26.md#L9) lines 9, 11, 13, 17, 21, 49, 51, 79, 81, 96, 101, 102, 114, 118, 120, 200, 297, 299, 361, 363, 433, 435, 550 · [Related README.md](../../../../raw/github/braintree/braintree-web-drop-in/snapshots/2026-09-20-5e6de78/files/README.md)

## Positions 7–9

[Route and search evidence](queries/q07-09/f30a57971bb3/input.json) · [Audit responses](queries/q07-09/f30a57971bb3/answer.json)

### 7. Braintree Foreign Exchange as a Service overview

[braintree-fxaas](../../../../wiki/concepts/braintree-fxaas.md) → [source-braintree-docs-guides-fxaas-overview](../../../../wiki/sources/braintree/source-braintree-docs-guides-fxaas-overview.md)

**PASS**  Where does the December Braintree wiki route me for Foreign Exchange as a Service overview and which task does the document cover?

[[braintree-index]] → [[braintree-fxaas]] → [[source-braintree-docs-guides-fxaas-overview]]. The December 26, 2026 FXaaS overview explains local-currency pricing and payment acceptance, exchange-rate quotes, transaction submission, conversion, disbursement and eligibility.

**PASS**  What does the service convert and who is eligible?

FXaaS lets merchants display prices in over 100 local currencies and accept payment in the buyer’s local currency. Braintree charges the buyer at the quoted rate, converts the funds into the merchant’s business currency, deducts transaction and FX fees and disburses the proceeds. The quote includes Braintree’s FX fee and any merchant markup. Access is by request for eligible UK and EU merchants who have Braintree approval and an FXaaS contract. Contact the Braintree Account Manager to confirm eligibility. The contract specifies pricing, rate expiry and refresh timing.

[overview-2026-12-26.md](../../../../raw/braintree/docs/guides/fxaaS/overview-2026-12-26.md#L14) lines 14, 19, 26, 38, 39, 40, 41, 42, 43, 47, 54, 56, 74

### 8. Braintree Foreign Exchange as a Service server integration (Node.js)

[braintree-fxaas](../../../../wiki/concepts/braintree-fxaas.md) → [source-braintree-docs-guides-fxaas-integration-node](../../../../wiki/sources/braintree/source-braintree-docs-guides-fxaas-integration-node.md)

**PASS**  Where does the December Braintree wiki route me for Foreign Exchange as a Service server integration on Node.js and which task does the document cover?

[[braintree-index]] → [[braintree-fxaas]] → [[source-braintree-docs-guides-fxaas-integration-node]]. The December 26, 2026 Node.js server-side integration guide covers obtaining exchange-rate quotes, creating transactions with those quotes, submitting them for settlement, handling market-moving events and testing the integration.

**PASS**  Who can get started and what needs to be supplied to create a converted transaction?

Eligible UK and EU merchants must contact their Braintree Account Manager, sign an FXaaS contract and have their merchant account activated before receiving integration credentials and details. Review contractual expiry, refresh timing and fees. Obtain a quote through the SDK’s GraphQL Exchange Rate Quote API and pass the returned exchangeRateQuoteId into gateway.transaction.sale. The Node.js example also supplies the amount, client payment-method nonce, device data and submitForSettlement set to true. A quote can be reused across transactions until refresh. Market-moving events can suspend the rate lock before settlement, leaving the merchant exposed to the prevailing settlement rate while the buyer pays the quoted amount. Braintree recommends fresh quotes at least every two hours. Sandbox testing verifies quote retrieval and ID submission only. Conversion, payout and FX-related status updates require production validation with the Account Manager.

[node-2026-12-26.md](../../../../raw/braintree/docs/guides/fxaaS/integration/node-2026-12-26.md#L6) lines 6, 16, 21, 22, 23, 31, 32, 40, 47, 50, 52, 58, 59, 60, 61, 62, 63, 68, 71, 73, 75, 77, 82, 87, 88, 93, 94

### 9. Braintree Foreign Exchange as a Service currencies

[braintree-fxaas](../../../../wiki/concepts/braintree-fxaas.md) → [source-braintree-docs-guides-fxaas-reference](../../../../wiki/sources/braintree/source-braintree-docs-guides-fxaas-reference.md)

**PASS**  Where does the December Braintree wiki route me for Foreign Exchange as a Service currencies and which task does the document cover?

[[braintree-index]] → [[braintree-fxaas]] → [[source-braintree-docs-guides-fxaas-reference]]. The December 26, 2026 FXaaS currency reference identifies supported presentment and settlement currencies, currency codes, zero-digit exceptions, conversion rules and availability restrictions.

**PASS**  Which two currency lists are provided and what determines availability?

The reference lists 127 presentment currencies, which buyers see and use at checkout, and 11 settlement currencies, which merchants receive from Braintree. A presentment currency that is not also a settlement currency is converted into one of the merchant’s supported settlement currencies. Availability depends on account setup and the country where the company is located. Country-specific transaction prohibitions may also apply. Effective January 1, 2026, BGN is unsupported for authorization and settlement. All transactions involving Bulgaria must use EUR, and merchants with BGN merchant accounts must update affected integrations immediately.

[reference-2026-12-26.md](../../../../raw/braintree/docs/guides/fxaaS/reference-2026-12-26.md#L13) lines 13, 17, 22, 24, 26, 28, 46, 154, 157, 159, 161, 166, 171

## Positions 10–12

[Route and search evidence](queries/q10-12/6a4de05355d2/input.json) · [Audit responses](queries/q10-12/6a4de05355d2/answer.json)

### 10. Braintree Google Pay client integration (JavaScript v3)

[braintree-payment-methods](../../../../wiki/concepts/braintree-payment-methods.md) → [source-braintree-docs-guides-google-pay-client-side-javascript-v3](../../../../wiki/sources/braintree/source-braintree-docs-guides-google-pay-client-side-javascript-v3.md)

**PASS**  Where does the December Braintree wiki route me for Google Pay client integration on JavaScript v3 and which task does the document cover?

[[braintree-index]] → [[braintree-payment-methods]] → [[source-braintree-docs-guides-google-pay-client-side-javascript-v3]]. The December 26, 2026 guide covers custom Google Pay web checkout using Braintree JavaScript v3, from initialization and browser readiness through payment method nonce handoff. Google Pay support began in 3.29.0, but the documented Google Pay v2 integration requires 3.40.0 or later.

**PASS**  How does a custom client obtain a payment method for server processing?

Serve the site and assets over HTTPS, with localhost allowed for sandbox testing. Load Google's payment script and Braintree's client and Google Payment components. Create an authorized Braintree client and Google PaymentsClient, then initialize braintree.googlePayment.create with googlePayVersion set to 2 in every environment. A Google-provided googleMerchantId is required in production and optional in sandbox, where any supplied ID must be a valid production ID. Check isReadyToPay using API version 2, minor version 0 and Braintree's allowedPaymentMethods. existingPaymentMethodRequired is optional. Enable the Google Pay button when ready. On selection, generate a payment request with createPaymentDataRequest, pass it to loadPaymentData, then parse the returned payment data with parseResponse. Send result.nonce to the server on success and handle payment or parsing errors. Braintree recommends collecting and passing at least the billing postal code for card transactions. The guide covers nonce acquisition, with server-side processing documented separately.

[v3-2026-12-26.md](../../../../raw/braintree/docs/guides/google-pay/client-side/javascript/v3-2026-12-26.md#L11) lines 11, 17, 19, 23, 30, 31, 32, 42, 46, 48, 49, 51, 53, 54, 55, 58, 87, 91, 104, 105, 106, 115, 116, 117, 120, 123, 174, 187, 190, 193, 218, 219, 310, 312, 320, 321, 329, 335

### 11. Braintree Hosted Fields setup and integration (JavaScript v3)

[braintree-web-sdk](../../../../wiki/concepts/braintree-web-sdk.md) → [source-braintree-docs-guides-hosted-fields-setup-and-integration-javascript-v3](../../../../wiki/sources/braintree/source-braintree-docs-guides-hosted-fields-setup-and-integration-javascript-v3.md)

**PASS**  Where does the December Braintree wiki route me for Hosted Fields setup and integration on JavaScript v3 and which task does the document cover?

[[braintree-index]] → [[braintree-web-sdk]] → [[source-braintree-docs-guides-hosted-fields-setup-and-integration-javascript-v3]]. The December 26, 2026 JavaScript v3 guide covers creating Hosted Fields in a browser checkout form, securely tokenizing card details and handing the nonce to the merchant server. The sample loads SDK 3.147.0, while its linked creation and tokenization references target 3.92.1.

**PASS**  Which elements are configured in the browser and how does the merchant tokenize?

Create an authorized Braintree client, which can be reused across payment components. Replace ordinary card inputs with div containers for card number, CVV and expiration date. Depending on AVS settings, a postal or ZIP code field may also be useful for server-side transactions. Pass the client, styles and fields configuration to braintree.hostedFields.create, mapping each field to its container and configuring placeholders. The example enables submission only after successful initialization. On form submission, prevent the default submission and call hostedFieldsInstance.tokenize(). Hosted Fields securely collects and attempts to tokenize the card details. On success, send payload.nonce to the server to create a transaction. The sample only logs the nonce. On failure, handle the returned BraintreeError. Braintree strongly recommends card verification when vaulting.

[v3-2026-12-26.md](../../../../raw/braintree/docs/guides/hosted-fields/setup-and-integration/javascript/v3-2026-12-26.md#L7) lines 7, 9, 11, 25, 26, 29, 34, 69, 73, 77, 93, 96, 99, 101, 103, 104, 121, 123, 134, 135, 136, 139, 140, 143, 144, 149, 154, 156, 157, 159, 160, 165, 166, 167, 177, 179, 183

### 12. Braintree Custom local payment methods (JavaScript v3)

[braintree-payment-methods](../../../../wiki/concepts/braintree-payment-methods.md) → [source-braintree-docs-guides-local-payment-methods-client-side-custom-javascript-v3](../../../../wiki/sources/braintree/source-braintree-docs-guides-local-payment-methods-client-side-custom-javascript-v3.md)

**PASS**  Where does the December Braintree wiki route me for Custom local payment methods on JavaScript v3 and which task does the document cover?

[[braintree-index]] → [[braintree-payment-methods]] → [[source-braintree-docs-guides-local-payment-methods-client-side-custom-javascript-v3]]. The December 26, 2026 JavaScript v3 guide covers custom local payment checkout, including merchant account selection, component initialization, method-specific buttons and requirements, popup and redirect flows, webhook recovery and mobile app fallback. Redirects require SDK 3.111.0 or later, and iframe redirects require 3.115.0 or later.

**PASS**  What callback or return steps matter when the buyer leaves the checkout page?

Choose the merchant account before starting and use it throughout the transaction lifecycle, including Transaction.sale. Initialize the client and local payment component. Braintree webhooks are mandatory. For popups, implement startPayment and its popup-only onPaymentStart(data, start) callback. Store data.paymentId on the server before calling start(), preferably mapped to the cart or another identifier, so a completed-payment webhook can be matched even if the buyer never returns. Send payload.nonce to the server on success and distinguish LOCAL_PAYMENT_POPUP_CLOSED from other errors. For redirects, register return domains with PayPal in both sandbox and production. Pass redirectUrl to braintree.localPayment.create pointing back to the originating merchant page. On return, successful tokenization exposes localPaymentInstance.tokenizePayload.nonce for the server. Check both wasCanceled and errorcode because cancellation and processing failure after approval both set wasCanceled=true, with payment_error and processing_error respectively. For iframe redirects, forward token, errorcode and wasCanceled from the top frame to the inner iframe, set allow to payment and satisfy the sandbox permissions if sandboxing is used. The capture prints allow-scripts and the apparently misspelled allow-top-nagivation, so it does not establish a reliable literal second permission token. For a mobile app switch that opens a disconnected window, configure fallback.url and fallback.buttonText. On the fallback page, initialize the component, check hasTokenizationParams(), call tokenize() when parameters are present and send payload.nonce to the server. Handle tokenization errors and report missing parameters on a recovery-only page.

[v3-2026-12-26.md](../../../../raw/braintree/docs/guides/local-payment-methods/client-side-custom/javascript/v3-2026-12-26.md#L15) lines 15, 39, 60, 62, 97, 119, 133, 135, 153, 155, 161, 163, 165, 169, 187, 200, 213, 227, 231, 238, 240, 242, 271, 275, 279, 288, 301, 302, 303, 304, 308, 310, 312, 318, 319, 377, 381, 387, 393, 394, 395, 400, 405, 408, 411, 412, 413, 417, 420, 421, 422, 423

## Positions 13–15

[Route and search evidence](queries/q13-15/58545de82190/input.json) · [Audit responses](queries/q13-15/58545de82190/answer.json)

### 13. Braintree PayPal client integration (JavaScript v3)

[paypal-braintree-integration](../../../../wiki/concepts/paypal-braintree-integration.md) → [source-braintree-docs-guides-paypal-client-side-javascript-v3](../../../../wiki/sources/braintree/source-braintree-docs-guides-paypal-client-side-javascript-v3.md)

**PASS**  Where does the December Braintree wiki route me for PayPal client integration on JavaScript v3 and which task does the document cover?

[[braintree-index]] → [[paypal-braintree-integration]] → [[source-braintree-docs-guides-paypal-client-side-javascript-v3]]. The December 26, 2026 Client-Side Implementation guide covers integrating PayPal JavaScript SDK v5 and v6 through Braintree JavaScript v3, including checkout, vaulting, billing agreements and eligible Pay Later payments. Examples require Braintree SDK 3.90.0 or later.

**PASS**  What is initialized in the browser and how does approval turn into a nonce?

Verify and link the PayPal account in the Braintree Control Panel and generate a client token on the server. In the browser, create a Braintree client and pass it to the PayPal Checkout component. For v5, load the PayPal SDK and render flow-specific PayPal buttons. Vault requires vault: true and the configured currency must match createPayment. For v6, use paypalCheckoutV6, an active Braintree account, a merchant or platform PayPal REST app with a client ID, HTTPS and a client token. Tokenization keys are excluded. The npm minimum for @paypal/paypal-js is 9.3.0. loadPayPalSDK automatically selects the environment. Create the appropriate session and start it on button click. In onApprove, tokenizePayment exchanges the approved payerID and orderID for payload.nonce on one-time checkout, Checkout with Vault and Pay Later, or the billingToken for a nonce on Vault and recurring, subscription or unscheduled agreements. Vault alone saves without charging, Checkout with Vault combines payment and saving, and subscription billing remains on the backend. Pay Later requires findEligibleMethods for the transaction and getDetails for button configuration before starting an eligible session. The Checkout with Vault example references an undeclared instance. The guide's closing recommendation of Vaulted Payments for Pay Later conflicts with the separate December Vault guide, which excludes Pay Later from standalone Vault and directs merchants to Checkout with Vault.

[v3-2026-12-26.md](../../../../raw/braintree/docs/guides/paypal/client-side/javascript/v3-2026-12-26.md#L9) lines 9, 15, 16, 48, 89, 93, 105, 148, 156, 159, 182, 188, 192, 193, 194, 195, 202, 206, 208, 224, 248, 251, 256, 260, 262, 263, 264, 267, 274, 281, 303, 308, 311, 330, 379, 399, 451, 471, 494, 510, 532, 540, 542, 543, 546, 713, 719, 725, 729, 730, 732, 738, 743, 858 · [Related v3-2026-12-26.md](../../../../raw/braintree/docs/guides/paypal/vault/javascript/v3-2026-12-26.md)

### 14. Braintree PayPal Credit (JavaScript v3)

[paypal-braintree-integration](../../../../wiki/concepts/paypal-braintree-integration.md) → [source-braintree-docs-guides-paypal-paypal-credit-javascript-v3](../../../../wiki/sources/braintree/source-braintree-docs-guides-paypal-paypal-credit-javascript-v3.md)

**PASS**  Where does the December Braintree wiki route me for PayPal Credit on JavaScript v3 and which task does the document cover?

[[braintree-index]] → [[paypal-braintree-integration]] → [[source-braintree-docs-guides-paypal-paypal-credit-javascript-v3]]. The December 26, 2026 PayPal Credit guide covers adding a separate PayPal Credit checkout button through Braintree JavaScript v3 using Vault or Checkout. The guide is deprecated and directs merchants to Pay Later Offers.

**PASS**  Which eligibility limits apply and how is the credit offer presented?

Availability is limited to eligible merchants using Braintree JavaScript v3. The guide refers readers to a support article for full eligibility criteria and does not establish a complete country or customer eligibility list. Merchants must first integrate the PayPal Checkout component with Vault or Checkout. The SDK minimum is 3.14.0, while the examples require 3.90.0 or later. PayPal Credit appears alongside regular PayPal as an additional button offering an instant, reusable credit line. PayPal's UI automatically presents available financing options, including US Easy Payments and UK Instalments when enabled for the account. Optional promotional banners are available through PayPal's self-service portal. The documented configuration uses paypal.FUNDING.CREDIT, the appropriate vault or checkout flow and offerCredit: true. After approval, tokenize the payment and send the nonce to the server to create a transaction. The longer examples omit offerCredit: true despite the explicit integration instruction, and the captured code has flattened comments and formatting.

[v3-2026-12-26.md](../../../../raw/braintree/docs/guides/paypal/paypal-credit/javascript/v3-2026-12-26.md#L9) lines 9, 13, 15, 19, 20, 22, 24, 28, 34, 35, 37, 38, 44, 52, 60, 65, 66, 76, 82, 87, 103, 109, 112, 114

### 15. Braintree PayPal vaulted payments (JavaScript v3)

[paypal-braintree-integration](../../../../wiki/concepts/paypal-braintree-integration.md) → [source-braintree-docs-guides-paypal-vault-javascript-v3](../../../../wiki/sources/braintree/source-braintree-docs-guides-paypal-vault-javascript-v3.md)

**PASS**  Where does the December Braintree wiki route me for PayPal vaulted payments on JavaScript v3 and which task does the document cover?

[[braintree-index]] → [[paypal-braintree-integration]] → [[source-braintree-docs-guides-paypal-vault-javascript-v3]]. The December 26, 2026 Vaulted Payments guide covers obtaining consent to store a PayPal account through Braintree JavaScript v3 for future recurring or non-recurring charges without requiring the customer's presence or repeated PayPal authentication. Examples require SDK 3.90.0 or later.

**PASS**  How does the initial vault flow differ from the returning customer experience?

Initial vaulting loads the PayPal SDK with vault: true and uses createBillingAgreement with createPayment configured for flow: 'vault'. Buyers can select or add shipping addresses and funding instruments. Two-factor authentication is documented only for the US, UK, CA, DE, AT and AU. After consent and popup closure, onApprove calls tokenizePayment(data). Send the resulting payload.nonce to the server for PaymentMethod.create to store the account or Transaction.sale to create a transaction. The Vault UI omits amount and currency, so the merchant must display both elsewhere in checkout. Returning customers can change their previously selected PayPal Wallet funding method through a Change payment method button or link. This uses One-time Payments with createOrder, a client token generated for a customer ID that already has a vaulted PayPal Billing Agreement, and autoSetDataUserIdToken: true on the Checkout component. Additional SDK dataAttributes such as amount are optional. Approval again produces a nonce through tokenizePayment. The guide separately mentions onPayPalSuccess and PayPalAccountNonce without demonstrating them in its JavaScript examples. Device data collection through dataCollector and transmission to the server are required when initiating non-recurring transactions from Vault records. This guide expressly excludes Pay Later from standalone Vault and directs merchants to Checkout with Vault, despite the conflicting recommendation in the December client integration guide.

[v3-2026-12-26.md](../../../../raw/braintree/docs/guides/paypal/vault/javascript/v3-2026-12-26.md#L7) lines 7, 9, 11, 15, 16, 17, 31, 37, 41, 64, 65, 70, 72, 90, 91, 92, 172, 173, 174, 195, 197, 201, 203, 205, 207, 208, 209, 210, 222, 228, 235, 241, 242, 243, 295, 296, 297, 318, 322, 324, 340, 347, 349, 396 · [Related v3-2026-12-26.md](../../../../raw/braintree/docs/guides/paypal/client-side/javascript/v3-2026-12-26.md)

## Positions 16–18

[Route and search evidence](queries/q16-18/c14170e91e48/input.json) · [Audit responses](queries/q16-18/c14170e91e48/answer.json)

### 16. Braintree UnionPay client integration (JavaScript v3)

[braintree-payment-methods](../../../../wiki/concepts/braintree-payment-methods.md) → [source-braintree-docs-guides-unionpay-client-side-javascript-v3](../../../../wiki/sources/braintree/source-braintree-docs-guides-unionpay-client-side-javascript-v3.md)

**PASS**  Where does the December Braintree wiki route me for UnionPay client integration on JavaScript v3 and which task does the document cover?

[[braintree-index]] → [[braintree-payment-methods]] → [[source-braintree-docs-guides-unionpay-client-side-javascript-v3]]. The December 26, 2026 JavaScript v3 guide covers client-side UnionPay checkout, card capability checks, enrollment and tokenization with or without Hosted Fields. The dedicated integration is deprecated because UnionPay can now be processed as a credit card through Discover.

**PASS**  How does the merchant handle a dual-branded card before enrollment?

Businesses based outside China must let customers choose the network for dual-branded cards at checkout, explicitly offering UnionPay. Process directly through UnionPay only when the customer requests it. Otherwise use the other card brand’s network. For the UnionPay flow, authorize with a client token and fetch card capabilities once the customer finishes entering a valid card number. Request another card if unsupported. Credit requires CVV and expiration, while debit may omit them. Collect the required card details and mobile number before enrollment. Once enrollment completes, the card number and expiration cannot be changed.

[v3-2026-12-26.md](../../../../raw/braintree/docs/guides/unionpay/client-side/javascript/v3-2026-12-26.md#L9) lines 9, 15, 17, 21, 25, 29, 45, 47, 81, 83, 85, 94, 150, 156, 158, 326, 328, 413, 435, 437, 559

### 17. Braintree Venmo client integration (JavaScript v3)

[braintree-payment-methods](../../../../wiki/concepts/braintree-payment-methods.md) → [source-braintree-docs-guides-venmo-client-side-javascript-v3](../../../../wiki/sources/braintree/source-braintree-docs-guides-venmo-client-side-javascript-v3.md)

**PASS**  Where does the December Braintree wiki route me for Venmo client integration on JavaScript v3 and which task does the document cover?

[[braintree-index]] → [[braintree-payment-methods]] → [[source-braintree-docs-guides-venmo-client-side-javascript-v3]]. The December 26, 2026 JavaScript v3 guide covers adding Venmo to a custom web checkout, including mobile and desktop authorization, browser support, tokenization and server handoff. It also requires customer-facing order summaries before and after purchase.

**PASS**  How is eligibility checked and how does the integration obtain the nonce?

Initialize the client with a tokenization key or client token, create the Venmo component and call isBrowserSupported() before displaying Venmo. JavaScript cannot determine beforehand whether the Venmo app is installed. Only iOS Safari and Android Chrome support same-tab return. If checkout cannot resume in a new tab, set allowNewBrowserTab: false at creation. Otherwise check hasTokenizationResult() on return and call tokenize() immediately when true to recover the existing result. Some third-party iOS in-app browsers can pass detection despite allowWebviews: false and return customers to their default browser. For a new payment, call tokenize() on the button click. After customer authorization, obtain payload.nonce and send it to the server. Default mobile authorization and desktop QR require the app, with a landing page if absent. Optional mobileWebFallBack requires handling a full-page redirect. Desktop requires SDK 3.88.4 or later, with allowDesktop enabling QR and allowDesktopWebLogin taking precedence when both are enabled. From 3.96.1, purchases require totalAmount at creation, while vaulting alone permits omission. Collect deviceData before each transaction and pass it to the server as close to transaction creation as possible.

[v3-2026-12-26.md](../../../../raw/braintree/docs/guides/venmo/client-side/javascript/v3-2026-12-26.md#L11) lines 11, 19, 26, 40, 46, 52, 54, 58, 68, 72, 74, 80, 84, 107, 108, 181, 182, 188, 190, 191, 192, 193, 194, 292, 293, 339, 341, 343, 345, 364, 366, 370, 378, 383, 421, 422, 542, 577, 581, 684, 748

### 18. Braintree Dispute file evidence request (Node.js)

[braintree-server-sdk](../../../../wiki/concepts/braintree-server-sdk.md) → [source-braintree-docs-reference-request-dispute-add-file-evidence-node](../../../../wiki/sources/braintree/source-braintree-docs-reference-request-dispute-add-file-evidence-node.md)

**PASS**  Where does the December Braintree wiki route me for Dispute file evidence request on Node.js and which task does the document cover?

[[braintree-index]] → [[braintree-server-sdk]] → [[source-braintree-docs-reference-request-dispute-add-file-evidence-node]]. The December 26, 2026 unversioned Node.js request reference covers gateway.dispute.addFileEvidence, which attaches an uploaded file such as an image or PDF to an open dispute. Text-based evidence uses a separate request.

**PASS**  Who can add file evidence and which identifiers are required?

Only merchants with access to disputes in the Braintree Control Panel can manage disputes through the API, and evidence can be added only when the dispute status is open. First create a Document Upload with kind EVIDENCE_DOCUMENT. Then supply the unique disputeId and the upload’s unique documentId. The uncategorized request accepts the upload ID directly. For disputes requiring compelling evidence, supply documentId and the appropriate category for every item. Additional validation can depend on the dispute reason code. Each file is limited to 4 MB, with a default combined limit of 5 MB per dispute. Some disputes allow more, so check the Control Panel or remaining_file_evidence_storage. Success returns the evidence object. Otherwise inspect validation errors.

[node-2026-12-26.md](../../../../raw/braintree/docs/reference/request/dispute/add-file-evidence/node-2026-12-26.md#L9) lines 9, 15, 17, 19, 24, 25, 26, 30, 38, 40, 47, 49, 53, 57, 59, 63, 67, 84, 86, 98, 103, 104, 106, 107, 118, 119, 122, 123, 124, 125

## Positions 19–21

[Route and search evidence](queries/q19-21/4362caac60ba/input.json) · [Audit responses](queries/q19-21/4362caac60ba/answer.json)

### 19. Braintree Transaction level fee report (Node.js)

[braintree-server-sdk](../../../../wiki/concepts/braintree-server-sdk.md) → [source-braintree-docs-reference-request-report-transaction-level-fees-node](../../../../wiki/sources/braintree/source-braintree-docs-reference-request-report-transaction-level-fees-node.md)

**PASS**  Where does the December Braintree wiki route me for Transaction level fee report on Node.js and which task does the document cover?

[[braintree-index]] → [[braintree-server-sdk]] → [[source-braintree-docs-reference-request-report-transaction-level-fees-node]]. The December 26, 2026 unversioned Node.js request reference covers requesting a Transaction Level Fees report for a specified day and merchant account.

**PASS**  Which date does the report use and how can the merchant scope the request?

The required `date` string selects all transactions disbursed on that day. The merchant can supply `merchantAccountId` as a string to select a particular merchant account. Omitting it selects the default merchant account.

[node-2026-12-26.md](../../../../raw/braintree/docs/reference/request/report/transaction-level-fees/node-2026-12-26.md#L5) lines 5, 9, 11, 13, 15

### 20. Braintree Transaction update details (Node.js)

[braintree-server-sdk](../../../../wiki/concepts/braintree-server-sdk.md) → [source-braintree-docs-reference-request-transaction-update-details-node](../../../../wiki/sources/braintree/source-braintree-docs-reference-request-transaction-update-details-node.md)

**PASS**  Where does the December Braintree wiki route me for Transaction update details on Node.js and which task does the document cover?

[[braintree-index]] → [[braintree-server-sdk]] → [[source-braintree-docs-reference-request-transaction-update-details-node]]. The December 26, 2026 unversioned Node.js request reference covers updating an existing transaction’s details using its required string `transactionId`.

**PASS**  Which transactions can be updated and what restrictions apply to an amount change?

Only transactions in `submitted_for_settlement` status can be updated. An updated `amount` must be supplied as a string, be greater than zero and match the merchant account’s currency format. The reference specifies no further amount-change limit.

[node-2026-12-26.md](../../../../raw/braintree/docs/reference/request/transaction/update-details/node-2026-12-26.md#L5) lines 5, 9, 11, 15, 17

### 21. Braintree Add-on response (Node.js)

[braintree-recurring-billing](../../../../wiki/concepts/braintree-recurring-billing.md) → [source-braintree-docs-reference-response-add-on-node](../../../../wiki/sources/braintree/source-braintree-docs-reference-response-add-on-node.md)

**PASS**  Where does the December Braintree wiki route me for Add-on response on Node.js and which task does the document cover?

[[braintree-index]] → [[braintree-recurring-billing]] → [[source-braintree-docs-reference-response-add-on-node]]. The December 26, 2026 unversioned Node.js reference describes the server-side Add On response object returned directly or within a successful result object from `Add On: All`.

**PASS**  How is the current billing cycle represented and how does it relate to recurring charges?

`currentBillingCycle` is a Number that increments each time the add-on is successfully applied. It is always null when the add-on is not attached to a subscription. `numberOfBillingCycles` specifies the add-on’s duration, while `neverExpires` indicates whether it continues indefinitely. `quantity` separately records how many times the add-on is applied to the subscription and is always null when unattached. The reference does not establish that every recurring charge attempt advances the cycle.

[node-2026-12-26.md](../../../../raw/braintree/docs/reference/response/add-on/node-2026-12-26.md#L5) lines 5, 7, 9, 21, 23, 41, 43, 45, 47, 49, 51

## Positions 22–24

[Route and search evidence](queries/q22-24/830a83e5330e/input.json) · [Audit responses](queries/q22-24/830a83e5330e/answer.json)

### 22. Braintree Address response (Node.js)

[braintree-server-sdk](../../../../wiki/concepts/braintree-server-sdk.md) → [source-braintree-docs-reference-response-address-node](../../../../wiki/sources/braintree/source-braintree-docs-reference-response-address-node.md)

**PASS**  Where does the December Braintree wiki route me for Address response on Node.js and which task does the document cover?

[[braintree-index]] → [[braintree-server-sdk]] → [[source-braintree-docs-reference-response-address-node]]. The December 26, 2026 unversioned Node.js reference documents the server-side Address object returned directly or within a successful result from Address: Create, Find or Update.

**PASS**  Which fields expose the country code and how do their formats differ?

The three address country-code fields are strings. `countryCodeAlpha2` uses ISO 3166-1 two-letter codes, `countryCodeAlpha3` uses three-letter codes and `countryCodeNumeric` uses numeric codes represented as strings. The gateway uses only specified values for each format. Separately, `internationalPhone.countryCode` is the required 1–3-digit telephone country code.

[node-2026-12-26.md](../../../../raw/braintree/docs/reference/response/address/node-2026-12-26.md#L7) lines 7, 9, 10, 11, 19, 21, 23, 25, 27, 29, 55, 57, 59, 61

### 23. Braintree Amex Express Checkout card response (Node.js)

[Direct raw reference](../../../../raw/braintree/docs/reference/response/amex-express-checkout-card/node-2026-12-26.md)

**PASS**  Where does the December Braintree wiki route me for Amex Express Checkout card response on Node.js and which task does the document cover?

[[braintree-index]] → [[raw/braintree/docs/reference/response/amex-express-checkout-card/node-2026-12-26|Braintree Amex Express Checkout card response (Node.js)]]. The December 26, 2026 unversioned Node.js reference documents the Amex Express Checkout Card response attributes. It does not identify a specific originating request.

**PASS**  Which fields identify the card member and the expiration month?

`cardMemberNumber` is a string containing only the last four digits of the card number. `expirationMonth` is a string formatted `MM`. The separate `customerId` identifies the Vault customer who owns the payment method.

[node-2026-12-26.md](../../../../raw/braintree/docs/reference/response/amex-express-checkout-card/node-2026-12-26.md#L1) lines 1, 2, 5, 7, 13, 15, 21, 23, 29, 31

### 24. Braintree Discount response (Node.js)

[braintree-recurring-billing](../../../../wiki/concepts/braintree-recurring-billing.md) → [source-braintree-docs-reference-response-discount-node](../../../../wiki/sources/braintree/source-braintree-docs-reference-response-discount-node.md)

**PASS**  Where does the December Braintree wiki route me for Discount response on Node.js and which task does the document cover?

[[braintree-index]] → [[braintree-recurring-billing]] → [[source-braintree-docs-reference-response-discount-node]]. The December 26, 2026 unversioned Node.js reference documents the server-side Discount object returned directly or within a successful result from Discount: All.

**PASS**  Which fields describe the discount amount and the current billing cycle?

`amount` is a string containing the discount amount. `currentBillingCycle` is a number that increments each time the discount is successfully applied. It is always null when the discount is not attached to a subscription.

[node-2026-12-26.md](../../../../raw/braintree/docs/reference/response/discount/node-2026-12-26.md#L7) lines 7, 9, 13, 15, 21, 23

## Positions 25–27

[Route and search evidence](queries/q25-27/371a57225d30/input.json) · [Audit responses](queries/q25-27/371a57225d30/answer.json)

### 25. Braintree Document upload response (Node.js)

[braintree-server-sdk](../../../../wiki/concepts/braintree-server-sdk.md) → [source-braintree-docs-reference-response-document-upload-node](../../../../wiki/sources/braintree/source-braintree-docs-reference-response-document-upload-node.md)

**PASS**  Where does the December Braintree wiki route me for Document upload response on Node.js and which task does the document cover?

[[braintree-index]] → [[braintree-server-sdk]] → [[source-braintree-docs-reference-response-document-upload-node]]. The December 26, 2026 unversioned Node.js reference covers the server-side Document Upload response returned directly or within a successful result object from `Document Upload: Create`.

**PASS**  What does expiresAt describe and how is an uploaded document identified?

`expiresAt` is a string specifying the date after which the uploaded file will be deleted. Storage is temporary, and no fixed retention period is specified. The `id` string uniquely identifies the uploaded document.

[node-2026-12-26.md](../../../../raw/braintree/docs/reference/response/document-upload/node-2026-12-26.md#L1) lines 1, 2, 5, 7, 9, 17, 19, 21, 23

### 26. Braintree PayPal account response (Node.js)

[braintree-server-sdk](../../../../wiki/concepts/braintree-server-sdk.md) → [source-braintree-docs-reference-response-paypal-account-node](../../../../wiki/sources/braintree/source-braintree-docs-reference-response-paypal-account-node.md)

**PASS**  Where does the December Braintree wiki route me for PayPal account response on Node.js and which task does the document cover?

[[braintree-index]] → [[braintree-server-sdk]] → [[source-braintree-docs-reference-response-paypal-account-node]]. The December 26, 2026 unversioned Node.js reference covers the PayPal Account object returned within `Customer` and `Payment Method` responses.

**PASS**  What does billingAgreementId identify and what is returned in granteeDetails?

`billingAgreementId` uniquely identifies the vaulted payment flow agreement between the customer's PayPal account and your PayPal business account. When the payment instrument was created using third-party payment information through the Grant API or Shared Vault, `granteeDetails` returns a map containing the merchant of record's `merchantId` and associated business name, `merchantName`. These fields are primarily useful to the third party.

[node-2026-12-26.md](../../../../raw/braintree/docs/reference/response/paypal-account/node-2026-12-26.md#L1) lines 1, 2, 5, 7, 9, 10, 14, 16, 34, 36, 38, 40, 42, 44

### 27. Braintree Plan response (Node.js)

[braintree-recurring-billing](../../../../wiki/concepts/braintree-recurring-billing.md) → [source-braintree-docs-reference-response-plan-node](../../../../wiki/sources/braintree/source-braintree-docs-reference-response-plan-node.md)

**PASS**  Where does the December Braintree wiki route me for Plan response on Node.js and which task does the document cover?

[[braintree-index]] → [[braintree-recurring-billing]] → [[source-braintree-docs-reference-response-plan-node]]. The December 26, 2026 unversioned Node.js reference covers the server-side Plan response returned directly or within a successful result object from `Plan: All`, `Plan: Create`, `Plan: Find` and `Plan: Update`.

**PASS**  What do billingDayOfMonth and billingFrequency mean?

`billingDayOfMonth` is the numeric day of the month on which the gateway charges the subscription each billing cycle. `billingFrequency` specifies the plan's billing interval in months.

[node-2026-12-26.md](../../../../raw/braintree/docs/reference/response/plan/node-2026-12-26.md#L1) lines 1, 2, 5, 7, 9, 10, 11, 12, 20, 22, 24, 26

## Positions 28–30

[Route and search evidence](queries/q28-30/fec9b048cfdd/input.json) · [Audit responses](queries/q28-30/fec9b048cfdd/answer.json)

### 28. Braintree SEPA debit account response (Node.js)

[Direct raw reference](../../../../raw/braintree/docs/reference/response/sepa-debit-account/node-2026-12-26.md)

**PASS**  Where does the December Braintree wiki route me for SEPA debit account response on Node.js and which task does the document cover?

[[braintree-index]] links directly to [[raw/braintree/docs/reference/response/sepa-debit-account/node-2026-12-26|Braintree SEPA debit account response (Node.js)]]. This reference documents the attributes of the returned SEPA Debit Account object.

**PASS**  What do the bank reference token and last4 fields represent?

`bankReferenceToken` is the tokenized payment source used to fund a payment. `last4` contains the final characters of the International Bank Account Number (IBAN). The separate `token` field identifies a payment method stored in the Vault.

[node-2026-12-26.md](../../../../raw/braintree/docs/reference/response/sepa-debit-account/node-2026-12-26.md#L5) lines 5, 7, 9, 11, 29, 31, 49, 51

### 29. Braintree US bank account response (Node.js)

[Direct raw reference](../../../../raw/braintree/docs/reference/response/us-bank-account/node-2026-12-26.md)

**PASS**  Where does the December Braintree wiki route me for US bank account response on Node.js and which task does the document cover?

[[braintree-index]] links directly to [[raw/braintree/docs/reference/response/us-bank-account/node-2026-12-26|Braintree US bank account response (Node.js)]]. This reference documents the US Bank Account object returned within Customer and Payment Method responses.

**PASS**  What account types are described and what does achMandate represent?

`accountType` accepts `business_checking`, `business_savings`, `checking`, and `savings`. `achMandate` is the authorization text supplied by the customer permitting their account to be debited. The separate `ownershipType` field describes business or personal ownership.

[node-2026-12-26.md](../../../../raw/braintree/docs/reference/response/us-bank-account/node-2026-12-26.md#L5) lines 5, 7, 9, 10, 18, 20, 22, 23, 24, 25, 27, 29, 67, 69, 71, 72

### 30. Braintree Getting started on the client (JavaScript v3)

[braintree-web-sdk](../../../../wiki/concepts/braintree-web-sdk.md) → [source-braintree-docs-start-hello-client-javascript-v3](../../../../wiki/sources/braintree/source-braintree-docs-start-hello-client-javascript-v3.md)

**PASS**  Where does the December Braintree wiki route me for Getting started on the client on JavaScript v3 and which task does the document cover?

[[braintree-index]] and [[braintree-web-sdk]] both route to [[source-braintree-docs-start-hello-client-javascript-v3]], backed by [[raw/braintree/docs/start/hello-client/javascript/v3-2026-12-26]]. The JavaScript v3 guide covers setting up browser checkout using Drop-in 1.48.0, authorizing the client, testing in the sandbox, and submitting a single-use payment method nonce to the server for a transaction or payment-method update.

**PASS**  Where does the client token come from and what does the setup guide say about Drop-in retirement?

The merchant's Braintree server SDK generates the client token. The browser receives it through an HTML or JavaScript template or an asynchronous request to the merchant's server and supplies it as `authorization`. The December guide says Drop-in was deprecated October 1, 2026, ending new features, improvements and bug fixes. Payment processing remains supported until October 1, 2027, when support assistance ends and processing may be suspended at any time. It directs merchants to migrate promptly to the Braintree JavaScript SDK for continued processing, updates, security fixes and support. The supplemental Web Drop-in README at 5e6de78 gives conflicting September 1 dates in both years. The December guide's October dates govern this answer. Neither schedule establishes that processing actually stopped.

[v3-2026-12-26.md](../../../../raw/braintree/docs/start/hello-client/javascript/v3-2026-12-26.md#L9) lines 9, 11, 13, 15, 26, 68, 70, 72, 80, 94, 102, 106, 122, 126, 130, 168, 175, 210, 214, 216 · [Related README.md](../../../../raw/github/braintree/braintree-web-drop-in/snapshots/2026-09-20-5e6de78/files/README.md)

## Positions 31–33

[Route and search evidence](queries/q31-33/4aabaa90f32c/input.json) · [Audit responses](queries/q31-33/4aabaa90f32c/answer.json)

### 31. Braintree Hosted Fields tutorial with Node and Express

[braintree-web-sdk](../../../../wiki/concepts/braintree-web-sdk.md) → [source-braintree-docs-start-tutorial-hosted-fields-node](../../../../wiki/sources/braintree/source-braintree-docs-start-tutorial-hosted-fields-node.md)

**PASS**  Where does the December Braintree wiki route me for Hosted Fields tutorial with Node and Express and which task does the document cover?

[[braintree-index]] → [[braintree-web-sdk]] → [[source-braintree-docs-start-tutorial-hosted-fields-node]]. The December 26, 2026 Hosted Fields tutorial uses JavaScript SDK 3.147.0 and Node.js/Express to build a sandbox checkout requesting a $10 sale with submission for settlement. The Node SDK version is unspecified.

**PASS**  How does this tutorial connect client token generation, browser tokenization and a server transaction?

The tutorial does not generate a client token. It describes that server-round-trip alternative but uses a static, reduced-privilege tokenization key from the sandbox Control Panel. Account Admin permission may be needed if privileges are insufficient. The browser initializes Hosted Fields, tokenizes the card information and POSTs the resulting single-use paymentMethodNonce to /checkout. Express uses separate sandbox merchant and API credentials to call gateway.transaction.sale with submitForSettlement set to true. It returns the transaction result or an HTTP 500 error. Neither API key should be shared. The example establishes an attempted sale, not successful settlement. Its test expiry is outdated and its requested postal code has no corresponding form field.

[tutorial-hosted-fields-node-2026-12-26.md](../../../../raw/braintree/docs/start/tutorial-hosted-fields-node-2026-12-26.md#L27) lines 27, 29, 43, 79, 84, 107, 108, 121, 122, 124, 128, 129, 143, 149, 158, 159, 167, 204, 210, 211, 212, 239, 241, 245, 273, 281, 295, 302, 304, 308, 311, 314, 324, 345, 371, 373

### 32. Braintree GraphQL PayPal checkout with vault

[paypal-braintree-integration](../../../../wiki/concepts/paypal-braintree-integration.md) → [source-braintree-graphql-integration-guides-paypal-checkout-with-vault](../../../../wiki/sources/braintree/source-braintree-graphql-integration-guides-paypal-checkout-with-vault.md)

**PASS**  Where does the December Braintree wiki route me for GraphQL PayPal checkout with vault and which task does the document cover?

[[braintree-index]] → [[paypal-braintree-integration]] → [[source-braintree-graphql-integration-guides-paypal-checkout-with-vault]]. The December 26, 2026 Braintree GraphQL Checkout-with-vault guide covers processing an immediate PayPal payment while saving the payment method for future transactions. It specifies no numbered GraphQL API version.

**PASS**  Which steps cover the current payment and saving the method for later?

The server initiates createPayPalOneTimePayment with requestBillingAgreement set to true to enable future reuse. Both return and cancellation URLs must use HTTPS and approved hostnames. The client redirects the payer to the returned approval URL. After approval, the server-side onApprove callback passes the payment ID, payer ID and payment token to tokenizePayPalOneTimePayment, obtaining paymentMethod.id for charging or saving. The charge step captures the current payment and illustrates a billingAgreementWithPurchasePaymentMethod ID for future reuse. No separate vault mutation is demonstrated. The prose specifies chargePaymentMethod and directs merchants using optional risk context to pass clientMetadataId in riskData.deviceData.correlation_id. The example instead calls chargePayPalAccount, omits that risk field and places the billing-agreement payment method inside transaction in the selection but outside it in the response. The guide therefore does not establish an internally consistent executable charge and response contract.

[checkout-with-vault-2026-12-26.md](../../../../raw/braintree/graphql/integration_guides/paypal/checkout-with-vault-2026-12-26.md#L16) lines 16, 18, 20, 30, 35, 44, 46, 54, 55, 73, 105, 157, 207, 210, 211, 216, 218, 286, 291, 296, 297, 302, 317, 339, 341, 342

### 33. Braintree GraphQL PayPal App Switch

[paypal-braintree-integration](../../../../wiki/concepts/paypal-braintree-integration.md) → [source-braintree-graphql-integration-guides-paypal-features-app-switch](../../../../wiki/sources/braintree/source-braintree-graphql-integration-guides-paypal-features-app-switch.md)

**PASS**  Where does the December Braintree wiki route me for GraphQL PayPal App Switch and which task does the document cover?

[[braintree-index]] → [[paypal-braintree-integration]] → [[source-braintree-graphql-integration-guides-paypal-features-app-switch]]. The December 26, 2026 standalone GraphQL App Switch guide covers redirecting mobile buyers from a merchant native app or mobile website to the PayPal app for approval, then returning them to complete payment or save a method. The GraphQL schema is subject to change.

**PASS**  Who can use this flow and which integrations are excluded?

GraphQL merchants can opt in through appSwitchContext for the Pay Now experience with one-time checkout, saved payments or saving with purchase. One-time checkout and saving with purchase also support Pay Later. Buyers need the PayPal app for an actual app switch. Native integrations should check installation, register verified iOS Universal Links or Android App Links for return and cancellation, and omit opt-in when Android supported links are disabled. Mobile web requires the unmodified buyer user agent, a return mode and matching return and cancellation URLs identifying the originating checkout session. US merchants using mobile web receive ordinary web approval even when they opt in. That restriction is specific to mobile web. Excluded environments are desktops, tablets, first- or third-party web views, iframes, Safari View Controller and Chrome Custom Tabs. Merchants must handle web fallback for both automatic and manual return, including missing-app and activation-timeout cases, and verify approval before vaulting or charging. App-return fragments require client-side handling. The separate JavaScript v3 SDK guide excludes web SDK integrations and limits its own scope to native mobile SDKs. Its restriction does not override standalone GraphQL mobile-web eligibility.

[app-switch-2026-12-26.md](../../../../raw/braintree/graphql/integration_guides/paypal/features/app-switch-2026-12-26.md#L17) lines 17, 20, 21, 22, 24, 31, 33, 35, 38, 48, 51, 79, 80, 81, 82, 90, 97, 98, 101, 103, 128, 130, 179, 181, 189, 190, 191, 192, 212, 219, 220, 223, 229, 230, 274, 278, 279, 364, 555, 557, 568, 587, 623, 649, 665, 667, 672, 673 · [Related v3-2026-12-26.md](../../../../raw/braintree/docs/guides/paypal/features/app-switch/javascript/v3-2026-12-26.md)

## Positions 34–36

[Route and search evidence](queries/q34-36/57e563964223/input.json) · [Audit responses](queries/q34-36/57e563964223/answer.json)

### 34. Braintree GraphQL PayPal one-time payments

[paypal-braintree-integration](../../../../wiki/concepts/paypal-braintree-integration.md) → [source-braintree-graphql-integration-guides-paypal-one-time-payments](../../../../wiki/sources/braintree/source-braintree-graphql-integration-guides-paypal-one-time-payments.md)

**PASS**  Where does the December Braintree wiki route me for GraphQL PayPal one-time payments and which task does the document cover?

[[braintree-index]] → [[paypal-braintree-integration]] → [[source-braintree-graphql-integration-guides-paypal-one-time-payments]]. The December 26, 2026 Braintree GraphQL guide covers a single immediate PayPal payment without vaulting, typically for infrequent, high-value physical-goods purchases. Saving the method requires the separate Checkout with Vault flow.

**PASS**  What does the risk context precede and how does the one-time payment proceed?

Create the transaction risk context before client-side configuration and payment creation. Save both returned IDs. Use paypalRiskCorrelationId for client setup and payment creation, where STC requires it. Use clientMetadataId for chargePaymentMethod’s riskData.deviceData.correlation_id, even though the examples show identical values. For full-page redirect, initialize Data Collector, send device data to the server, and call createPayPalOneTimePayment with an approved HTTPS return hostname and an HTTPS cancellation URL. Redirect the buyer to approvalUrl. After approval, the return URL contains the payment ID, payer ID and payment token. Tokenize using the payment and payer IDs through tokenizePayPalOneTimePayment. The printed mutation is incomplete. Alternatively, the unversioned braintree.paypalCheckout button flow embeds the risk ID in payment creation, tokenizes on approval and sends the nonce to the server. It does not establish SDK v6 compatibility. Both flows capture through chargePaymentMethod and return transaction details.

[one-time-payments-2026-12-26.md](../../../../raw/braintree/graphql/integration_guides/paypal/one-time-payments-2026-12-26.md#L14) lines 14, 16, 18, 20, 26, 28, 30, 31, 63, 64, 70, 72, 75, 80, 87, 88, 96, 110, 117, 119, 124, 127, 128, 129, 132, 133, 138, 139, 148, 150, 152, 153, 154, 157, 166, 167, 228, 229, 230, 235, 238, 243, 245, 253, 254, 273, 275, 280, 281, 282, 293, 297, 298, 307

### 35. Braintree GraphQL PayPal integration overview

[paypal-braintree-integration](../../../../wiki/concepts/paypal-braintree-integration.md) → [source-braintree-graphql-integration-guides-paypal-overview](../../../../wiki/sources/braintree/source-braintree-graphql-integration-guides-paypal-overview.md)

**PASS**  Where does the December Braintree wiki route me for GraphQL PayPal integration overview and which task does the document cover?

[[braintree-index]] → [[paypal-braintree-integration]] → [[source-braintree-graphql-integration-guides-paypal-overview]]. The December 26, 2026 overview covers accepting PayPal account payments through Braintree GraphQL APIs alone, gathering payment information, selecting a processing flow and setting up sandbox testing. Linked testing requires a PayPal Business sandbox account in the same country as the Braintree sandbox account.

**PASS**  What choices does the merchant have for gathering payment information and processing a payment?

The merchant renders checkout so buyers can log into PayPal and complete the transaction or continue checkout from the merchant’s website. On approval, Braintree generates a single-use payment token representing the payment information and sends it to the merchant server for processing. The four choices are One-time Payments for an immediate charge without saving, Checkout with Vault for an immediate charge plus secure storage, Vaulted Payments for secure storage without an immediate charge, and Recurring Payments for automatic billing using saved payment details.

[overview-2026-12-26.md](../../../../raw/braintree/graphql/integration_guides/paypal/overview-2026-12-26.md#L14) lines 14, 16, 21, 23, 26, 27, 29, 32, 34, 37, 38, 39, 40, 43, 45, 53, 55, 63, 64, 84, 89, 90, 91

### 36. Braintree GraphQL PayPal recurring payments

[paypal-braintree-integration](../../../../wiki/concepts/paypal-braintree-integration.md) → [source-braintree-graphql-integration-guides-paypal-recurring-payments](../../../../wiki/sources/braintree/source-braintree-graphql-integration-guides-paypal-recurring-payments.md)

**PASS**  Where does the December Braintree wiki route me for GraphQL PayPal recurring payments and which task does the document cover?

[[braintree-index]] → [[paypal-braintree-integration]] → [[source-braintree-graphql-integration-guides-paypal-recurring-payments]]. The December 26, 2026 Braintree GraphQL guide covers establishing PayPal billing agreements for automatic scheduled charges against previously vaulted payment methods. It establishes neither a specific SDK version nor current merchant eligibility.

**PASS**  What does the buyer agree to and what does the merchant do with the agreement?

The buyer authenticates with PayPal and authorizes a billing agreement for scheduled charges without separately approving each transaction. The payment method must first be vaulted through Checkout with Vault, which charges immediately, or Vaulted Payments, which saves without charging. The merchant server initiates createPayPalBillingAgreement with HTTPS return and cancellation URLs on approved hosts. The optional recurringBillingPlan enables recurring payments and defines billing cycles, frequency and pricing. Braintree returns a billing agreement token and approval URL. The merchant passes the URL to the client to redirect the buyer to PayPal. After authorization, the buyer returns to returnUrl and the guide says the server-side onApprove callback receives the payment ID, payer ID and payment token. The merchant uses the authorized arrangement for automatic scheduled billing, typically managing subscription terms and saved-method references. The guide does not establish a complete downstream charging sequence. Its purported recurring example mixes GraphQL and JSON, calls createPayPalOneTimePayment with requestBillingAgreement set to false and places amountBreakDown outside recurringBillingPlan, so it cannot reliably demonstrate recurring agreement creation.

[recurring-payments-2026-12-26.md](../../../../raw/braintree/graphql/integration_guides/paypal/recurring-payments-2026-12-26.md#L14) lines 14, 16, 21, 24, 25, 27, 30, 31, 32, 33, 45, 47, 50, 51, 55, 57, 67, 68, 86, 88, 93, 96, 109, 114, 119, 123, 161, 162, 218, 220, 223, 224, 227, 229, 262, 264, 269, 270, 292, 323, 328, 358

## Positions 37–39

[Route and search evidence](queries/q37-39/358f8e23f142/input.json) · [Audit responses](queries/q37-39/358f8e23f142/answer.json)

### 37. Braintree GraphQL PayPal risk and fraud management

[paypal-braintree-integration](../../../../wiki/concepts/paypal-braintree-integration.md) → [source-braintree-graphql-integration-guides-paypal-risk-fraud-management](../../../../wiki/sources/braintree/source-braintree-graphql-integration-guides-paypal-risk-fraud-management.md)

**PASS**  Where does the December Braintree wiki route me for GraphQL PayPal risk and fraud management and which task does the document cover?

[[braintree-index]] → [[paypal-braintree-integration]] → [[source-braintree-graphql-integration-guides-paypal-risk-fraud-management]]. The December 26, 2026 Braintree GraphQL PayPal guide covers supplying risk and device data for payment-method setup and payment processing.

**PASS**  Which data is passed, at which step, and for what purpose?

Consult PayPal sales to determine the risk key-value pairs appropriate to your industry and available data. Submit them in input.riskContext.fields through createTransactionRiskContext. The response includes clientMetadataId and paypalRiskCorrelationId. Pass clientMetadataId when saving or charging the payment method, which is when risk evaluation occurs. Separately, collect customer device data and pass it in input.transaction.riskData.deviceData, as illustrated by chargePayPalAccount, to improve fraud detection and reduce declines. The device-data guidance excludes recurring transactions initiated from Vault records.

[risk-fraud-management-2026-12-26.md](../../../../raw/braintree/graphql/integration_guides/paypal/risk-fraud-management-2026-12-26.md#L16) lines 16, 22, 23, 28, 29, 30, 41, 42, 62, 63, 68, 74, 75, 80, 108, 111, 149

### 38. Braintree GraphQL PayPal testing and go-live

[paypal-braintree-integration](../../../../wiki/concepts/paypal-braintree-integration.md) → [source-braintree-graphql-integration-guides-paypal-test-go-live](../../../../wiki/sources/braintree/source-braintree-graphql-integration-guides-paypal-test-go-live.md)

**PASS**  Where does the December Braintree wiki route me for GraphQL PayPal testing and go-live and which task does the document cover?

[[braintree-index]] → [[paypal-braintree-integration]] → [[source-braintree-graphql-integration-guides-paypal-test-go-live]]. The December 26, 2026 Braintree GraphQL PayPal guide covers sandbox testing, production configuration and live transaction verification.

**PASS**  What distinguishes mocked testing from testing with a linked account?

Mocked testing is recommended for checking client and server code using Braintree sandbox API credentials and test values. It simulates responses within Braintree, sends no data to the PayPal sandbox, cannot provide end-to-end testing and is incompatible with the JavaScript v3 SDK’s PayPal Checkout component. Linked testing connects the PayPal and Braintree sandboxes and uses Braintree sandbox API credentials for comprehensive end-to-end checks, including transaction reporting and email receipts. Production remains separate. Manually reproduce sandbox settings, configure the server with user-specific production credentials and use its client token without additional client configuration. Run only a few low-value sales with real payment methods, submit them for settlement and verify bank deposits. Sandbox values do not work in production, and settled tests debit real funds and incur applicable fees.

[test-go-live-2026-12-26.md](../../../../raw/braintree/graphql/integration_guides/paypal/test-go-live-2026-12-26.md#L19) lines 19, 22, 23, 28, 33, 38, 46, 49, 56, 61, 66, 76, 82, 83, 86

### 39. Braintree GraphQL PayPal transaction management

[paypal-braintree-integration](../../../../wiki/concepts/paypal-braintree-integration.md) → [source-braintree-graphql-integration-guides-paypal-transaction-management](../../../../wiki/sources/braintree/source-braintree-graphql-integration-guides-paypal-transaction-management.md)

**PASS**  Where does the December Braintree wiki route me for GraphQL PayPal transaction management and which task does the document cover?

[[braintree-index]] → [[paypal-braintree-integration]] → [[source-braintree-graphql-integration-guides-paypal-transaction-management]]. The December 26, 2026 Braintree GraphQL PayPal guide covers currency selection, shipping, seller protection, authorization and settlement. A successful chargePayPalAccount immediately captures and settles funds. authorizePayPalAccount authorizes without immediate capture. The examples target the sandbox and require settings review before going live.

**PASS**  Which currency and shipping details does this guide cover?

The merchantAccountId specified in chargePayPalAccount or authorizePayPalAccount determines transaction currency. Braintree supports all currencies available through PayPal REST APIs and refers merchants to PayPal account setup for multicurrency acceptance. Include any shipping address collected from the payer in chargePayPalAccount. Consult AddressInput for required fields and follow PayPal address conventions because PayPal validates the address. The example returns shippingAmount and shippingAddress, including address lines, administrative areas, postal code and country code. Its Variables block duplicates the response, so it does not establish the shipping input structure. Providing an address may confer seller-protection eligibility. Check paymentMethodSnapshot.sellerProtectionStatus for the individual transaction. For multiple shipments, use partialCaptureTransaction to capture incrementally against the authorized total as items ship. Exceeding that total is generally unavailable unless both the industry and processor support settlement adjustments.

[transaction-management-2026-12-26.md](../../../../raw/braintree/graphql/integration_guides/paypal/transaction-management-2026-12-26.md#L16) lines 16, 18, 23, 25, 30, 32, 56, 57, 58, 59, 60, 61, 62, 63, 64, 74, 77, 89, 109, 112, 124, 146, 164, 213, 226, 231, 309, 314, 319 · [Related vaulted-payments-2026-12-26.md](../../../../raw/braintree/graphql/integration_guides/paypal/vaulted-payments-2026-12-26.md)

## Positions 40–42

[Route and search evidence](queries/q40-42/ba35852927a7/input.json) · [Audit responses](queries/q40-42/ba35852927a7/answer.json)

### 40. Braintree GraphQL PayPal vaulted payments

[paypal-braintree-integration](../../../../wiki/concepts/paypal-braintree-integration.md) → [source-braintree-graphql-integration-guides-paypal-vaulted-payments](../../../../wiki/sources/braintree/source-braintree-graphql-integration-guides-paypal-vaulted-payments.md)

**PASS**  Where does the December Braintree wiki route me for GraphQL PayPal vaulted payments and which task does the document cover?

Follow [[braintree-index]] → [[paypal-braintree-integration]] → [[source-braintree-graphql-integration-guides-paypal-vaulted-payments]]. The December 26, 2026 Braintree GraphQL guide covers saving payer-approved PayPal credentials without an immediate charge for future purchases, subscriptions and recurring billing.

**PASS**  How is a billing agreement used to store a payment method?

The merchant server calls createPayPalBillingAgreement with HTTPS returnUrl and cancelUrl on approved hostnames. The client redirects the payer to the returned approvalUrl for authentication and authorization. After approval, the server calls tokenizePayPalBillingAgreement and passes the resulting paymentMethod.id as paymentMethodId to vaultPaymentMethod. This creates a persistent PayPal account record. Later, the server uses the vaulted ID and transaction details with chargePaymentMethod without requiring the payer's direct involvement. The guide conflicts on tokenization inputs. Its onApprove instructions specify payment ID, payer ID and payment token, while its variables example supplies merchantAccountId and billingAgreement.billingAgreementToken. The capture does not resolve which input specification governs.

[vaulted-payments-2026-12-26.md](../../../../raw/braintree/graphql/integration_guides/paypal/vaulted-payments-2026-12-26.md#L14) lines 14, 19, 20, 22, 25, 26, 27, 37, 40, 41, 45, 47, 160, 163, 164, 169, 171, 204, 205, 206, 237, 240, 279, 295

### 41. Braintree Card brand monitoring FAQ

[braintree-card-brand-monitoring](../../../../wiki/concepts/braintree-card-brand-monitoring.md) → [source-braintree-articles-risk-and-security-card-brand-monitoring-programs-frequently-asked-questions](../../../../wiki/sources/braintree/source-braintree-articles-risk-and-security-card-brand-monitoring-programs-frequently-asked-questions.md)

**PASS**  Where does the December Braintree wiki route me for Card brand monitoring FAQ and which task does the document cover?

Follow [[braintree-index]] → [[braintree-card-brand-monitoring]] → [[source-braintree-articles-risk-and-security-card-brand-monitoring-programs-frequently-asked-questions]]. The December 26, 2026 FAQ explains Visa and Mastercard monitoring identification, chargeback calculations, fraud reporting, fines and program exit.

**PASS**  How does a merchant learn about monitoring and what should it do next?

For accounts provided through Braintree, its Disputes team proactively monitors activity and notifies the merchant when identified in a monitoring program. Upon entry, the team offers a review call. The merchant should use that opportunity to review chargeback ratios and causes, mitigation strategies, program requirements and timelines, then work toward compliance using the team's continuing updates on account standing, chargebacks, possible fines and ratios. The FAQ does not mandate the call or prescribe a universal remediation submission. Control Panel figures are estimates. Program fines are separate from chargeback fees and require the account to exceed and be flagged at a threshold carrying fines. Visa VAMP exit requires one compliant month. Mastercard ECP or EFM exit requires three consecutive months below the applicable thresholds.

[frequently-asked-questions-2026-12-26.md](../../../../raw/braintree/articles/risk-and-security/card-brand-monitoring-programs/frequently-asked-questions-2026-12-26.md#L17) lines 17, 38, 40, 43, 45, 106, 111, 116, 124, 127, 128, 130

### 42. Braintree Mastercard Excessive Chargeback Program

[braintree-card-brand-monitoring](../../../../wiki/concepts/braintree-card-brand-monitoring.md) → [source-braintree-articles-risk-and-security-card-brand-monitoring-programs-mastercard-programs-excessive-chargeback-program](../../../../wiki/sources/braintree/source-braintree-articles-risk-and-security-card-brand-monitoring-programs-mastercard-programs-excessive-chargeback-program.md)

**PASS**  Where does the December Braintree wiki route me for Mastercard Excessive Chargeback Program and which task does the document cover?

Follow [[braintree-index]] → [[braintree-card-brand-monitoring]] → [[source-braintree-articles-risk-and-security-card-brand-monitoring-programs-mastercard-programs-excessive-chargeback-program]]. The December 26, 2026 guide covers Mastercard's global Excessive Chargeback Program (ECP), including monthly identification, non-compliance thresholds, fines, extensions, remediation and exit.

**PASS**  How are chargebacks measured for the program and which threshold levels does it describe?

Mastercard reviews each merchant account monthly by merchant account ID. The chargeback ratio divides the count of chargebacks received in the current month by the count of sales processed in the previous month. Both count and ratio must meet or exceed the applicable threshold. The table effective October 2019 lists Excessive Chargeback Merchant (ECM) at 100–299 chargebacks and 1.50–2.99%, and High Excessive Chargeback Merchant (HECM) at 300 or more chargebacks and 3.00% or higher. The former Chargeback Monitored Merchant (CMM) threshold of 100 chargebacks and 1.0% ceased identifying merchants in April 2020. Exit requires three consecutive months below ECM thresholds. If Mastercard identifies the merchant under both ECP and the Excessive Fraud Merchant Program in the same month, only the fraud program assessments apply.

[excessive-chargeback-program-2026-12-26.md](../../../../raw/braintree/articles/risk-and-security/card-brand-monitoring-programs/mastercard-programs/excessive-chargeback-program-2026-12-26.md#L17) lines 17, 19, 23, 32, 34, 39, 43, 47, 49, 51, 52, 92

## Positions 43–45

[Route and search evidence](queries/q43-45/83b6f6f9e363/input.json) · [Audit responses](queries/q43-45/83b6f6f9e363/answer.json)

### 43. Braintree Mastercard Excessive Fraud Merchant Program

[braintree-card-brand-monitoring](../../../../wiki/concepts/braintree-card-brand-monitoring.md) → [source-braintree-articles-risk-and-security-card-brand-monitoring-programs-mastercard-programs-excessive-fraud-merchant-program](../../../../wiki/sources/braintree/source-braintree-articles-risk-and-security-card-brand-monitoring-programs-mastercard-programs-excessive-fraud-merchant-program.md)

**PASS**  Where does the December Braintree wiki route me for Mastercard Excessive Fraud Merchant Program and which task does the document cover?

[[braintree-index]] → [[braintree-card-brand-monitoring]] → [[source-braintree-articles-risk-and-security-card-brand-monitoring-programs-mastercard-programs-excessive-fraud-merchant-program]]. The December 26, 2026 guide covers Mastercard’s global Excessive Fraud Merchant Program (EFM), including monthly monitoring by merchant account ID, regional entry criteria, escalating fines, extensions, remediation and exit.

**PASS**  Which conditions are assessed together for entry and how do fines escalate?

All four criteria must be met together. Global thresholds are 1,000 prior-month Mastercard sales, 50,000 USD/EUR in fraud chargebacks under reason codes 4387 and 4863, a 0.50% fraud ratio and 3DS processing below 50% in regulated countries or below 10% in non-regulated countries. Australia uses 1,000 sales, USD 15,000 in those fraud chargebacks, a 0.20% ratio and 3DS processing below 10%. Regulation refers to legal or regulatory strong cardholder authentication requirements. The ratio divides current-month fraud chargeback count by prior-month sales count. Eligible fines in USD/EUR escalate by program month: 1 = 0, 2 = 500, 3 = 1,000, 4–6 = 5,000, 7–11 = 25,000, 12–18 = 50,000, 19+ = 100,000. A granted six-month extension defers assessment while fines accrue with each identification. At expiry, all accrued fines are assessed if still flagged and none are assessed if below thresholds. Concurrent EFM and ECP identification results in EFM assessments only. Exit requires three consecutive months below thresholds, after which a new flag restarts at Month 1.

[excessive-fraud-merchant-program-2026-12-26.md](../../../../raw/braintree/articles/risk-and-security/card-brand-monitoring-programs/mastercard-programs/excessive-fraud-merchant-program-2026-12-26.md#L17) lines 17, 19, 23, 32, 34, 36, 40, 41, 42, 43, 45, 54, 55, 56, 57, 58, 59, 60, 65, 83, 85

### 44. Braintree Visa Acquirer Monitoring Program

[braintree-card-brand-monitoring](../../../../wiki/concepts/braintree-card-brand-monitoring.md) → [source-braintree-articles-risk-and-security-card-brand-monitoring-programs-visa-programs-visa-dispute-monitoring-program](../../../../wiki/sources/braintree/source-braintree-articles-risk-and-security-card-brand-monitoring-programs-visa-programs-visa-dispute-monitoring-program.md)

**PASS**  Where does the December Braintree wiki route me for Visa Acquirer Monitoring Program and which task does the document cover?

[[braintree-index]] → [[braintree-card-brand-monitoring]] → [[source-braintree-articles-risk-and-security-card-brand-monitoring-programs-visa-programs-visa-dispute-monitoring-program]]. The December 26, 2026 capture retains the legacy Visa Dispute Monitoring Program title and URL, but its body covers the Visa Acquirer Monitoring Program (VAMP), including acquirer portfolio and individual merchant monitoring, excessive enumeration, ratio calculations, fines and reporting.

**PASS**  Which programs were consolidated, when, and how is the VAMP ratio calculated?

Effective April 1, 2025, Visa consolidated its Dispute Monitoring Program and Fraud Monitoring Program into VAMP. The VAMP ratio divides the monthly VAMP Count (reported card-not-present fraud from TC-40 plus all opened chargebacks) by total settled Visa sales transactions in the same month. The guide includes domestic and cross-border card-not-present VisaNet transactions. Non-fraud RDR and CDRN disputes are excluded from chargeback figures, and successful Compelling Evidence 3.0 cases are excluded from both chargeback and fraud figures. The separate enumeration ratio divides enumerated transactions, including verification and transaction attempts, by total settled transactions. The guide has an unresolved merchant-entry threshold discrepancy: the main list gives 1,500 instances and 1.50%, while the FAQ specifies a minimum monthly count of 1,500 and 2.20% for an unflagged acquirer BID. CEMEA additionally requires at least $75,000 in VAMP volume. These differing thresholds do not change the ratio formula.

[visa-dispute-monitoring-program-2026-12-26.md](../../../../raw/braintree/articles/risk-and-security/card-brand-monitoring-programs/visa-programs/visa-dispute-monitoring-program-2026-12-26.md#L6) lines 6, 8, 15, 17, 20, 21, 22, 23, 26, 27, 28, 29, 32, 44, 45, 48, 49, 50, 61, 65, 69, 73, 77, 81

### 45. Braintree Visa fraud monitoring programs

[braintree-card-brand-monitoring](../../../../wiki/concepts/braintree-card-brand-monitoring.md) → [source-braintree-articles-risk-and-security-card-brand-monitoring-programs-visa-programs-visa-fraud-monitoring-programs](../../../../wiki/sources/braintree/source-braintree-articles-risk-and-security-card-brand-monitoring-programs-visa-programs-visa-fraud-monitoring-programs.md)

**PASS**  Where does the December Braintree wiki route me for Visa fraud monitoring programs and which task does the document cover?

[[braintree-index]] → [[braintree-card-brand-monitoring]] → [[source-braintree-articles-risk-and-security-card-brand-monitoring-programs-visa-programs-visa-fraud-monitoring-programs]]. The December 26, 2026 Visa Fraud Monitoring Programs guide specifically documents the Visa Secure Excessive Fraud Program, covering monthly 3DS fraud monitoring, warning and violation thresholds, enforcement, remediation and exit.

**PASS**  Which Visa Secure program and thresholds are covered and how does the guide qualify them?

Both the monthly 3DS fraud amount and fraud ratio must meet the applicable threshold for Visa to potentially flag the account. The ratio divides reported 3DS fraud amount in USD by same-month 3DS sales amount. Early Warning requires $50,000 USD and 0.65%. It is an alert with no violation or fine. Standard requires $75,000 USD and 0.90% and begins the violation. For Standard months 1–12, the guide specifies no fines, but the merchant loses liability shift protection until exit. It supplies no fine schedule beyond month 12. Visa may request a remediation plan. Exit requires three consecutive months below Standard, and subsequent identification after full exit restarts at Month 1. Despite the plural page title, the capture provides detailed thresholds only for the Visa Secure Excessive Fraud Program.

[visa-fraud-monitoring-programs-2026-12-26.md](../../../../raw/braintree/articles/risk-and-security/card-brand-monitoring-programs/visa-programs/visa-fraud-monitoring-programs-2026-12-26.md#L15) lines 15, 18, 20, 22, 27, 29, 31, 33, 34, 36, 41, 43, 45, 50, 63

## Positions 46–48

[Route and search evidence](queries/q46-48/d7d1e76ce57a/input.json) · [Audit responses](queries/q46-48/d7d1e76ce57a/answer.json)

### 46. Braintree 3DS merchant-initiated authentication (Android v5)

[braintree-3d-secure](../../../../wiki/concepts/braintree-3d-secure.md) → [source-braintree-docs-guides-3d-secure-3ri-android-v5](../../../../wiki/sources/braintree/source-braintree-docs-guides-3d-secure-3ri-android-v5.md)

**PASS**  Where does the December Braintree wiki route me for 3DS merchant-initiated authentication on Android v5 and which task does the document cover?

[[braintree-index]] → [[braintree-3d-secure]] → [[source-braintree-docs-guides-3d-secure-3ri-android-v5]]. The December 26, 2026 Android v5 guide covers initial customer-initiated 3DS authentication in Kotlin and subsequent merchant-initiated authentication (3RI) for recurring payments, installments, split or delayed shipments and multiple merchants. Only Java SDK 3.35+, .NET SDK 5.26.0+ and GraphQL support the 3RI step.

**PASS**  Which earlier authentication data matters for a recurring payment and what does 3RI establish?

Recurring 3RI is Mastercard-only. The initial customer authentication requires authenticationIndicator="02", recurringFrequency, recurringEnd and purchaseDate. A challenge is recommended. The initial payment can be a customer-initiated transaction, with recurring_first recommended, or a verification when the amount charged is zero. For subsequent 3RI, specify merchantInitiatedRequestType="recurring" and supply the recurring fields. Reference the initial Braintree authenticationId as priorAuthenticationId, or supply priorAuthenticationDetails for external authentication, including DS and ACS transaction IDs, authentication method and time. 3RI generates fresh authentication data without direct customer participation. The subsequent merchant-initiated transaction requires transactionSource="recurring" and can carry the new upgraded nonce or authentication ID. Liability shift and improved authorization rates are possible, not guaranteed. The guide explicitly mandates 3RI and prohibits CAVV reuse from October 18, 2024, despite retaining inconsistent wording describing reuse as current.

[v5-2026-12-26.md](../../../../raw/braintree/docs/guides/3d-secure/3ri/android/v5-2026-12-26.md#L19) lines 19, 23, 31, 33, 38, 44, 57, 59, 102, 134, 164, 201, 203, 208, 211, 218, 224, 241, 248, 253, 317, 441, 444, 457, 513, 522, 523, 524, 525, 589, 594, 605, 608, 617

### 47. Braintree 3DS merchant-initiated authentication (JavaScript v3)

[braintree-3d-secure](../../../../wiki/concepts/braintree-3d-secure.md) → [source-braintree-docs-guides-3d-secure-3ri-javascript-v3](../../../../wiki/sources/braintree/source-braintree-docs-guides-3d-secure-3ri-javascript-v3.md)

**PASS**  Where does the December Braintree wiki route me for 3DS merchant-initiated authentication on JavaScript v3 and which task does the document cover?

[[braintree-index]] → [[braintree-3d-secure]] → [[source-braintree-docs-guides-3d-secure-3ri-javascript-v3]]. The December 26, 2026 JavaScript v3 guide covers the buyer's initial 3DS authentication through verifyCard() and the later merchant-initiated authentication and payment workflow. The 3RI lookup itself is available only through Java SDK 3.35+, .NET SDK 5.26.0+ or GraphQL.

**PASS**  How does the recurring use case connect an earlier buyer interaction to a later authentication?

Recurring 3RI is Mastercard-only. At enrollment, the buyer authenticates through 3DS with authenticationIndicator="02", recurringFrequency, recurringEnd and purchaseDate. A challenge is recommended. An upfront charge follows as a customer-initiated transaction, with recurring_first recommended. A free trial requires verification instead of a zero-amount transaction, which would fail validation. At each later billing event, the merchant requests recurring 3RI with the recurring fields and references the original Braintree authenticationId through priorAuthenticationId, or supplies external priorAuthenticationDetails including DS and ACS transaction IDs, authentication method and time. This produces fresh authentication data without requiring the buyer to participate again. The merchant then submits a separate transaction with transactionSource="recurring" and the new upgraded nonce or authentication ID. Liability shift and authorization improvement are possible rather than assured. The guide mandates 3RI and prohibits CAVV reuse from October 18, 2024, although some other use-case passages retain contradictory wording about current reuse.

[v3-2026-12-26.md](../../../../raw/braintree/docs/guides/3d-secure/3ri/javascript/v3-2026-12-26.md#L19) lines 19, 23, 31, 33, 38, 44, 50, 57, 59, 65, 71, 102, 134, 164, 201, 203, 208, 211, 218, 226, 247, 254, 259, 318, 435, 438, 451, 507, 516, 517, 518, 519, 583, 588, 599, 602, 611

### 48. Braintree Applying 3DS to transactions and verifications (Node.js)

[braintree-3d-secure](../../../../wiki/concepts/braintree-3d-secure.md) → [source-braintree-docs-guides-3d-secure-applying-3ds-to-transactions-and-verifications-node](../../../../wiki/sources/braintree/source-braintree-docs-guides-3d-secure-applying-3ds-to-transactions-and-verifications-node.md)

**PASS**  Where does the December Braintree wiki route me for Applying 3DS to transactions and verifications on Node.js and which task does the document cover?

[[braintree-index]] → [[braintree-3d-secure]] → [[source-braintree-docs-guides-3d-secure-applying-3ds-to-transactions-and-verifications-node]]. The December 26, 2026 Node.js guide covers applying client-side 3DS authentication results to server-side sales, customer and payment-method verifications, subscriptions and subsequent recurring transactions. It also documents gateway rejection controls and liability-shift statuses.

**PASS**  How can the merchant submit an upgraded payment method and how do rejection controls apply?

Submit the client-verified, 3DS-enriched single-use nonce as paymentMethodNonce in a server-side gateway.transaction.sale call and include client device data. Alternatively, supply threeDSecureAuthenticationId, which permits using a stored paymentMethodToken. A CVV-only nonce requires the authentication ID alongside it. Customer or payment-method creation can likewise use an upgraded nonce or authentication ID, but omitting verify_card when creating either with an enriched nonce loses its 3DS information. For transactions, options.threeDSecure.required defaults to true with an enriched nonce and false when 3DS is absent. Explicit true without 3DS causes gateway rejection. Braintree recommends retaining true, while a per-transaction false override permits proceeding regardless of 3DS status and may expose the merchant to fraud liability. The status table qualifies the blanket rejection statement for transactions and subscription creation or updates. Authentication failures, issuer rejection and outstanding challenges can trigger rejection, while lookup_bypassed, skipped_due_to_rule and lookup_error, among other statuses, do not trigger rejection even when required is true. Those three statuses provide no liability shift. Avoiding this rejection does not establish payment approval.

[node-2026-12-26.md](../../../../raw/braintree/docs/guides/3d-secure/applying-3ds-to-transactions-and-verifications/node-2026-12-26.md#L20) lines 20, 22, 24, 29, 31, 32, 56, 61, 68, 69, 70, 94, 102, 104, 109, 111, 116, 118, 120, 124, 129, 134, 135, 136, 139, 140, 145, 146, 156, 173, 175

## Positions 49–51

[Route and search evidence](queries/q49-51/0a6b059b3c91/input.json) · [Audit responses](queries/q49-51/0a6b059b3c91/answer.json)

### 49. Braintree 3DS Authentication Insight (Android v5)

[braintree-3d-secure](../../../../wiki/concepts/braintree-3d-secure.md) → [source-braintree-docs-guides-3d-secure-authentication-insight-android-v5](../../../../wiki/sources/braintree/source-braintree-docs-guides-3d-secure-authentication-insight-android-v5.md)

**PASS**  Where does the December Braintree wiki route me for 3DS Authentication Insight on Android v5 and which task does the document cover?

[[braintree-index]] → [[braintree-3d-secure]] → [[source-braintree-docs-guides-3d-secure-authentication-insight-android-v5]]. The Android v5 Authentication Insight guide covers obtaining regulatory information during card tokenization or for vaulted payment methods to decide whether to perform 3D Secure verification using the nonce.

**PASS**  What information is returned for a vaulted payment method and what does it establish?

For a vaulted payment method, create a single-use nonce from the stored payment method token through a server SDK, enable Authentication Insight and specify the merchant account ID. The returned nonce contains Authentication Insight's regulation environment. For that nonce and merchant account, `psd2` indicates likely PSD2 SCA coverage and requires 3D Secure, `unregulated` indicates no SCA regulation is believed to apply, and `unavailable` means coverage could not be determined. This is a regulatory assessment, not proof of completed authentication.

[v5-2026-12-26.md](../../../../raw/braintree/docs/guides/3d-secure/authentication-insight/android/v5-2026-12-26.md#L16) lines 16, 17, 18, 20, 21, 22, 28, 29, 30, 34, 55, 65, 67, 73, 74, 77, 78, 82, 140, 141

### 50. Braintree 3DS Authentication Insight (JavaScript v3)

[braintree-3d-secure](../../../../wiki/concepts/braintree-3d-secure.md) → [source-braintree-docs-guides-3d-secure-authentication-insight-javascript-v3](../../../../wiki/sources/braintree/source-braintree-docs-guides-3d-secure-authentication-insight-javascript-v3.md)

**PASS**  Where does the December Braintree wiki route me for 3DS Authentication Insight on JavaScript v3 and which task does the document cover?

[[braintree-index]] → [[braintree-3d-secure]] → [[source-braintree-docs-guides-3d-secure-authentication-insight-javascript-v3]]. The JavaScript v3 Authentication Insight guide covers requesting regulatory information during Hosted Fields tokenization or server-side nonce creation for vaulted methods to decide whether to perform 3D Secure verification.

**PASS**  How does the merchant request insight and what regulatory information does it provide?

Pass `authenticationInsight.merchantAccountId` in the Hosted Fields tokenization options and read `payload.authenticationInsight.regulationEnvironment` on success. For a vaulted method, create a single-use nonce from its stored token through a server SDK with Authentication Insight enabled and the merchant account ID specified. For the supplied nonce and merchant account, `psd2` indicates likely PSD2 SCA coverage and requires 3D Secure, `unregulated` indicates no SCA regulation is believed to apply, and `unavailable` means coverage could not be determined. If performing verification, use the payment method nonce.

[v3-2026-12-26.md](../../../../raw/braintree/docs/guides/3d-secure/authentication-insight/javascript/v3-2026-12-26.md#L16) lines 16, 18, 20, 24, 25, 26, 30, 51, 52, 53, 57, 63, 65, 109, 110, 111, 115, 116

### 51. Braintree 3DS onboarding

[braintree-3d-secure](../../../../wiki/concepts/braintree-3d-secure.md) → [source-braintree-docs-guides-3d-secure-onboarding](../../../../wiki/sources/braintree/source-braintree-docs-guides-3d-secure-onboarding.md)

**PASS**  Where does the December Braintree wiki route me for 3DS onboarding and which task does the document cover?

[[braintree-index]] → [[braintree-3d-secure]] → [[source-braintree-docs-guides-3d-secure-onboarding]]. The 3D Secure onboarding guide covers merchant account prerequisites, sandbox and production enablement, eligibility checks and setup confirmation.

**PASS**  How does sandbox enablement differ from production onboarding?

Sandbox automatically enables 3D Secure for all merchants. The December onboarding guide states that production enablement is not automatic, without a regional qualification. Merchants without an account must create one first, review compatibility, contact Braintree to determine eligibility and enable production, then follow the setup-confirmation instructions. The separate earlier compatibility guidance qualifies its nonautomatic enrollment statement to production accounts outside the EEA. Neither establishes a specific EEA enrollment procedure.

[onboarding-2026-12-26.md](../../../../raw/braintree/docs/guides/3d-secure/onboarding-2026-12-26.md#L14) lines 14, 16

## Positions 52–54

[Route and search evidence](queries/q52-54/ac0e2da422e4/input.json) · [Audit responses](queries/q52-54/ac0e2da422e4/answer.json)

### 52. Braintree 3DS step-by-step integration (Android v5)

[braintree-3d-secure](../../../../wiki/concepts/braintree-3d-secure.md) → [source-braintree-docs-guides-3d-secure-step-by-step-integration-android-v5](../../../../wiki/sources/braintree/source-braintree-docs-guides-3d-secure-step-by-step-integration-android-v5.md)

**PASS**  Where does the December Braintree wiki route me for 3DS step-by-step integration on Android v5 and which task does the document cover?

[[braintree-index]] → [[braintree-3d-secure]] → [[source-braintree-docs-guides-3d-secure-step-by-step-integration-android-v5]]. The December 26, 2026 Android v5 guide covers integrating 3DS card verification, handling client challenges and obtaining the resulting nonce, with an alternative server-side GraphQL lookup flow.

**PASS**  Which setup and verification steps lead to the nonce used by the server?

Configure the Cardinal Maven repository and 3DS dependency (the example uses 5.8.0), declare the AndroidManifest return URL scheme, and initialize ThreeDSecureLauncher in Activity.onCreate() and ThreeDSecureClient with a server-generated client token. The token's merchant account must match the subsequent transaction or verification. Create ThreeDSecureRequest with amount and nonce, generating the initial nonce on the server for vaulted cards. Supply additional customer and transaction information where possible and observe Cardinal validation requirements. Call createPaymentAuthRequest(). LaunchNotRequired permits continuation with the returned nonce. ReadyToLaunch requires launcher.launch(), followed by tokenize() in the launcher callback. On Success, continue with threeDSecureResult.nonce. Handle failures and cancellation separately. The guide leaves actual server transaction submission to the next page. Alternatively, performThreeDSecureLookup requires device data from client prepareLookup or direct browser fields, supplied through dfReferenceId or browserInformation. It may consume the original payment method and return a new single-use method. Call initializeChallengeWithLookupResponse only when a challenge is required. The guide warns about March 30, 2026 certificate expiry for older builds and identifies Android 5.0.0+ as an updated branch. Its separate Drop-in notice specifies October 1, 2026 deprecation and October 1, 2027 unsupported status, after which processing may be suspended. Supplemental Drop-in schedules conflict and do not establish actual processing cessation. The guide's older v4 and 3.21.1 reference links do not change its Android v5 scope.

[v5-2026-12-26.md](../../../../raw/braintree/docs/guides/3d-secure/step-by-step-integration/android/v5-2026-12-26.md#L1) lines 1, 2, 17, 24, 28, 30, 35, 40, 64, 73, 80, 103, 105, 108, 109, 111, 147, 154, 156, 158, 160, 187, 189, 191, 193, 203, 305, 314, 316, 318, 325, 327, 332, 354, 356, 419, 425, 429, 432, 435, 444 · [Related v5-2026-09-16.md](../../../../raw/braintree/docs/guides/3d-secure/advanced-options/android/v5-2026-09-16.md) · [Related v5-2026-12-26.md](../../../../raw/braintree/docs/guides/3d-secure/advanced-options/android/v5-2026-12-26.md) · [Related README.md](../../../../raw/github/braintree/braintree-android-drop-in/snapshots/2026-10-20-72c0586/files/README.md)

### 53. Braintree 3DS step-by-step integration (iOS v7)

[braintree-3d-secure](../../../../wiki/concepts/braintree-3d-secure.md) → [source-braintree-docs-guides-3d-secure-step-by-step-integration-ios-v7](../../../../wiki/sources/braintree/source-braintree-docs-guides-3d-secure-step-by-step-integration-ios-v7.md)

**PASS**  Where does the December Braintree wiki route me for 3DS step-by-step integration on iOS v7 and which task does the document cover?

[[braintree-index]] → [[braintree-3d-secure]] → [[source-braintree-docs-guides-3d-secure-step-by-step-integration-ios-v7]]. The December 26, 2026 iOS v7 guide covers client-side 3DS card authentication, lookup continuation, challenge and result handling, nonce handoff for server transactions, and an alternative server-side lookup flow.

**PASS**  How does the client start authentication and handle the result for server processing?

Custom UI assumes existing credit-card integration. Include BraintreeThreeDSecure and BraintreeDataCollector through Swift Package Manager, or all five listed Carthage frameworks. Initialize BTThreeDSecureClient with a server-generated client token whose merchant account matches the subsequent transaction or verification. Tokenize the card and construct BTThreeDSecureRequest with amount and nonce. For vaulted cards, generate the initial nonce on the server. Supply relevant optional information to reduce challenges and follow Cardinal validation requirements. Call start(request), implement the required onLookupComplete delegate method, optionally inspect the lookup and prepare the UI, then call next() to continue. The client example checks both liabilityShiftPossible and liabilityShifted for authentication success. On successful completion, send result.tokenizedCard.nonce to the server to create the transaction. Cancellation returns BTThreeDSecureError.canceled and failure returns an error. Completion occurs exactly once per verification request, and retry requires a fresh nonce. The alternative performThreeDSecureLookup flow requires device data via prepareLookup and dfReferenceId or direct browserInformation, and may replace the consumed payment method with a new single-use method. Invoke initializeChallenge only if required. Its example sends the nonce when liability shifted and leaves submission to merchant judgment otherwise. The guide mixes start and startPaymentFlow, links to v6 and duplicates a client class name in one example, so it does not establish a second required start call. CocoaPods publishing ended November 1, 2026 at iOS SDK 7.13.1. Existing pods still build, but future updates require migration to SPM or Carthage. The retained March 30, 2026 certificate warning advises iOS 6.17.0+ and warns of complete traffic failure for affected older builds left in use.

[v7-2026-12-26.md](../../../../raw/braintree/docs/guides/3d-secure/step-by-step-integration/ios/v7-2026-12-26.md#L1) lines 1, 2, 18, 20, 23, 24, 25, 39, 43, 45, 50, 54, 85, 92, 95, 96, 97, 98, 99, 104, 120, 125, 128, 129, 162, 166, 183, 189, 194, 195, 202, 214, 220, 222, 227, 230, 233, 237, 239, 241, 248, 253, 259, 274, 276, 339, 347, 357, 360, 363

### 54. Braintree 3DS sandbox testing (Node.js)

[braintree-3d-secure](../../../../wiki/concepts/braintree-3d-secure.md) → [source-braintree-docs-guides-3d-secure-testing-node](../../../../wiki/sources/braintree/source-braintree-docs-guides-3d-secure-testing-node.md)

**PASS**  Where does the December Braintree wiki route me for 3DS sandbox testing on Node.js and which task does the document cover?

[[braintree-index]] → [[braintree-3d-secure]] → [[source-braintree-docs-guides-3d-secure-testing-node]]. The December 26, 2026 Node.js testing guide covers end-to-end 3DS sandbox testing using brand-specific test cards to exercise lookup, frictionless authentication, challenge, soft-decline and data-only outcomes.

**PASS**  What is required to test the integration and how can the merchant exercise different results?

Use the sandbox test card assigned to the desired scenario and supported brand. Every listed card requires expiration month 01 and the current year plus three (2029 for the capture year). Disabling ad blockers is recommended because they can prevent device data collection and produce inadequate responses. The scenario table covers Visa, Mastercard, American Express, Discover and ELO for frictionless success, failure, attempt, issuer unavailability or rejection, lookup unavailability, error, timeout and bypass, and challenge success, failure, unavailability or error. Successful frictionless and challenged authentication return authenticate_successful. Failed challenges progress from challenge_required to authenticate_failed, while authentication errors progress from challenge_required to authenticate_error. An unavailable challenge is listed as challenge_required. Request another payment method for failed frictionless authentication, issuer rejection or failed challenges. The Cardinal SDK error specified for authentication errors applies to web SDK testing. For Mastercard data-only success, use the designated test card and send dataOnlyRequested to obtain data_only_successful. To simulate an issuer soft decline after Transaction.sale() without 3DS authentication, create a sandbox transaction with amount 2099. An actual issuer may return 2099 (Cardholder Authentication Required) or another soft-decline code. Production testing is covered separately.

[node-2026-12-26.md](../../../../raw/braintree/docs/guides/3d-secure/testing/node-2026-12-26.md#L1) lines 1, 2, 16, 18, 22, 26, 28, 30, 44, 58, 72, 86, 100, 114, 128, 142, 156, 170, 184, 198, 212, 213

## Positions 55–57

[Route and search evidence](queries/q55-57/a061681bb149/input.json) · [Audit responses](queries/q55-57/a061681bb149/answer.json)

### 55. Braintree Decrypted Apple Pay server integration (Node.js)

[braintree-apple-pay](../../../../wiki/concepts/braintree-apple-pay.md) → [source-braintree-docs-guides-apple-pay-decrypted-server-side-node](../../../../wiki/sources/braintree/source-braintree-docs-guides-apple-pay-decrypted-server-side-node.md)

**PASS**  Where does the December Braintree wiki route me for Decrypted Apple Pay server integration on Node.js and which task does the document cover?

[[braintree-index]] → [[braintree-apple-pay]] → [[source-braintree-docs-guides-apple-pay-decrypted-server-side-node]]. The December 26, 2026 Node.js guide covers creating transactions with Apple Pay data decrypted on the merchant’s server using transaction.sale. Braintree discourages server-side decryption because it increases risk and typically requires PCI SAQ D compliance.

**PASS**  What must the merchant supply for a decrypted payment and what vaulting limits are stated?

Supply the amount and decrypted applePayCard parameters shown in the guide, including cardholderName, cryptogram, expirationMonth, expirationYear and number (the device primary account number). Include eciIndicator whenever the decrypted data contains an ECI. Some networks omit it. The client-requested amount should match authorization and settlement, although fulfillment-related changes still process. Vaulting decrypted cards without tokenization is available only in the Python SDK through Customer.create and Customer.update, not in Node.js. Existing customers require their customer ID.

[node-2026-12-26.md](../../../../raw/braintree/docs/guides/apple-pay/decrypted-server-side/node-2026-12-26.md#L18) lines 18, 23, 25, 31, 32, 33, 34, 35, 36, 37, 38, 41, 45, 65, 68, 73, 75, 88, 92, 96

### 56. Braintree Apple Pay server integration (Node.js)

[braintree-apple-pay](../../../../wiki/concepts/braintree-apple-pay.md) → [source-braintree-docs-guides-apple-pay-server-side-node](../../../../wiki/sources/braintree/source-braintree-docs-guides-apple-pay-server-side-node.md)

**PASS**  Where does the December Braintree wiki route me for Apple Pay server integration on Node.js and which task does the document cover?

[[braintree-index]] → [[braintree-apple-pay]] → [[source-braintree-docs-guides-apple-pay-server-side-node]]. The December 26, 2026 Node.js guide covers creating Apple Pay transactions on the server using a payment method nonce obtained after successful user authorization.

**PASS**  How is the payment submitted and what does the guide say about vaulting?

Send the nonce to the server and call gateway.transaction.sale with the amount, paymentMethodNonce and client-collected deviceData. Both examples enable submitForSettlement. The client-requested amount should match authorization and settlement, although fulfillment-related changes still process. For certain account setups, Braintree recommends passing billing details, at least the postal code, when storing payment methods or creating transactions. Vaulting is limited to supported use cases whose eligibility is described in a separate support article. Eligible merchants can use a separate payment method create, customer create or customer update request, or a transaction sale with options.store_in_vault or options.store_in_vault_on_success.

[node-2026-12-26.md](../../../../raw/braintree/docs/guides/apple-pay/server-side/node-2026-12-26.md#L25) lines 25, 27, 30, 31, 32, 33, 35, 38, 45, 47, 48, 50, 54, 60, 65, 67, 70, 71, 72

### 57. Braintree Drop-in overview (Android v5)

[braintree-android-sdk](../../../../wiki/concepts/braintree-android-sdk.md) → [source-braintree-docs-guides-drop-in-overview-android-v5](../../../../wiki/sources/braintree/source-braintree-docs-guides-drop-in-overview-android-v5.md)

**PASS**  Where does the December Braintree wiki route me for Drop-in overview on Android v5 and which task does the document cover?

[[braintree-index]] → [[braintree-android-sdk]] → [[source-braintree-docs-guides-drop-in-overview-android-v5]]. The December 26, 2026 overview describes Drop-in’s ready-made checkout UI, card form, optional payment buttons and payment method nonce returned for server use. Although the overview appears under the Android v5 documentation path, [[source-braintree-docs-start-hello-client-android-v5]] explicitly states that Android SDK v5 excludes Drop-in UI and directs developers to Android v4 documentation for Drop-in setup.

**PASS**  Which lifecycle dates apply and what replacement does the notice recommend?

The website notice dates deprecation to October 1, 2026, ending new features, improvements and bug fixes. Payment processing remains supported until October 1, 2027, when Drop-in becomes unsupported, SDK assistance ends and processing may be suspended at any time. The notice recommends migrating promptly to the Braintree Android SDK for continued processing, updates, security fixes and support. The supplemental Android Drop-in README at 72c0586 gives conflicting dates of September 1, 2026 and September 1, 2027. The October dates govern this website guide. Neither schedule establishes that processing actually stopped.

[v5-2026-12-26.md](../../../../raw/braintree/docs/guides/drop-in/overview/android/v5-2026-12-26.md#L18) lines 18, 20, 22, 26, 36, 37, 39, 53, 57 · [Related README.md](../../../../raw/github/braintree/braintree-android-drop-in/snapshots/2026-10-20-72c0586/files/README.md) · [Related v5-2026-12-26.md](../../../../raw/braintree/docs/start/hello-client/android/v5-2026-12-26.md)

## Positions 58–60

[Route and search evidence](queries/q58-60/3adede21c87c/input.json) · [Audit responses](queries/q58-60/3adede21c87c/answer.json)

### 58. Braintree Drop-in overview (iOS v7)

[braintree-ios-sdk](../../../../wiki/concepts/braintree-ios-sdk.md) → [source-braintree-docs-guides-drop-in-overview-ios-v7](../../../../wiki/sources/braintree/source-braintree-docs-guides-drop-in-overview-ios-v7.md)

**PASS**  Where does the December Braintree wiki route me for Drop-in overview on iOS v7 and which task does the document cover?

[[braintree-index]] → [[braintree-ios-sdk]] → [[source-braintree-docs-guides-drop-in-overview-ios-v7]]. The December 26, 2026 iOS v7 Drop-in overview explains compatibility and migration. Drop-in does not support the iOS v7 SDK. Users needing Drop-in implementation instructions are directed to the v5 guide.

**PASS**  What does the dated lifecycle notice mean for new and existing users?

New iOS v7 integrations should use the Braintree iOS SDK directly. The guide states no separate prohibition on all new Drop-in integrations. Existing Drop-in users should migrate as soon as possible. Deprecation began October 1, 2026, ending new features, improvements and bug fixes. Payment processing remains supported until October 1, 2027, when Drop-in becomes unsupported, Braintree assistance ends and processing may be suspended at any time. Migration preserves access to ongoing updates, security fixes and support. The supplemental iOS Drop-in README gives September 1 in both years, conflicting with the governing December guide. Neither schedule establishes an automatic processing shutdown.

[v7-2026-12-26.md](../../../../raw/braintree/docs/guides/drop-in/overview/ios/v7-2026-12-26.md#L18) lines 18, 20, 22, 28 · [Related README.md](../../../../raw/github/braintree/braintree-ios-drop-in/snapshots/2026-10-27-ae66bc6/files/README.md)

### 59. Braintree Drop-in overview (JavaScript v3)

[braintree-web-drop-in](../../../../wiki/concepts/braintree-web-drop-in.md) → [source-braintree-docs-guides-drop-in-overview-javascript-v3](../../../../wiki/sources/braintree/source-braintree-docs-guides-drop-in-overview-javascript-v3.md)

**PASS**  Where does the December Braintree wiki route me for Drop-in overview on JavaScript v3 and which task does the document cover?

[[braintree-index]] → [[braintree-web-drop-in]] → [[source-braintree-docs-guides-drop-in-overview-javascript-v3]]. The December 26, 2026 JavaScript v3 overview covers ready-made checkout integration using client authorization, a container and a button. Successful UI completion provides a payment method nonce for server use. Merchants operating in Finland should display non-credit methods first and credit methods last.

**PASS**  When do deprecation and loss of support occur and what integration path is recommended?

Drop-in was deprecated October 1, 2026, ending new features, improvements and bug fixes. Payment processing remains supported until October 1, 2027. From that date, Braintree assistance ends and processing may be suspended at any time. Migrate as soon as possible to the Braintree JavaScript SDK for continued processing, updates, security fixes and support. A custom client SDK integration provides full checkout control, including Hosted Fields for cards, PayPal and other available methods. The supplemental Web Drop-in README gives September 1 in both years, conflicting with the governing December guide. Neither schedule establishes an automatic processing shutdown.

[v3-2026-12-26.md](../../../../raw/braintree/docs/guides/drop-in/overview/javascript/v3-2026-12-26.md#L18) lines 18, 20, 22, 28, 30, 48, 71 · [Related README.md](../../../../raw/github/braintree/braintree-web-drop-in/snapshots/2026-09-20-5e6de78/files/README.md)

### 60. Braintree Hosted Fields availability (Android v5)

[braintree-android-sdk](../../../../wiki/concepts/braintree-android-sdk.md) → [source-braintree-docs-guides-hosted-fields-overview-android-v5](../../../../wiki/sources/braintree/source-braintree-docs-guides-hosted-fields-overview-android-v5.md)

**PASS**  Where does the December Braintree wiki route me for Hosted Fields availability on Android v5 and which task does the document cover?

[[braintree-index]] → [[braintree-android-sdk]] → [[source-braintree-docs-guides-hosted-fields-overview-android-v5]]. The December 26, 2026 Android v5 overview establishes Hosted Fields availability, identifies the Android card-entry alternative and specifies the privacy disclosure requirement.

**PASS**  Which SDK supports Hosted Fields and where does this page direct Android merchants?

Hosted Fields is available exclusively through JavaScript, with the page linking to the JavaScript v3 overview. Android merchants are directed to the Android v5 Standard Client-Side Implementation guide for Card Fields, which provides SDK-managed card entry while preserving control over the rest of checkout. Merchants must include the supplied PayPal disclosure in their own privacy notice and present it to buyers at or before collection. The adjacent Setup and Integration link is page navigation and does not establish Android Hosted Fields support.

[v5-2026-12-26.md](../../../../raw/braintree/docs/guides/hosted-fields/overview/android/v5-2026-12-26.md#L18) lines 18, 20, 27, 29

## Positions 61–63

[Route and search evidence](queries/q61-63/42c2baa5375e/input.json) · [Audit responses](queries/q61-63/42c2baa5375e/answer.json)

### 61. Braintree Hosted Fields availability (iOS v7)

[braintree-ios-sdk](../../../../wiki/concepts/braintree-ios-sdk.md) → [source-braintree-docs-guides-hosted-fields-overview-ios-v7](../../../../wiki/sources/braintree/source-braintree-docs-guides-hosted-fields-overview-ios-v7.md)

**PASS**  Where does the December Braintree wiki route me for Hosted Fields availability on iOS v7 and which task does the document cover?

[[braintree-index]] → [[braintree-ios-sdk]] → [[source-braintree-docs-guides-hosted-fields-overview-ios-v7]]. The December 26, 2026 iOS v7 Hosted Fields overview establishes SDK availability and directs developers to the supported native card-entry integration. It also specifies the required PayPal privacy disclosure at or before collection.

**PASS**  Which SDK supports Hosted Fields and where does this page direct iOS merchants?

Hosted Fields is available only for JavaScript, with the page linking to JavaScript v3. For iOS v7, Braintree directs merchants to Standard Client-Side Implementation to integrate Card Fields for SDK-managed card entry while retaining control over the rest of checkout.

[v7-2026-12-26.md](../../../../raw/braintree/docs/guides/hosted-fields/overview/ios/v7-2026-12-26.md#L17) lines 17, 18, 20, 25, 27

### 62. Braintree Hosted Fields overview (JavaScript v3)

[braintree-web-sdk](../../../../wiki/concepts/braintree-web-sdk.md) → [source-braintree-docs-guides-hosted-fields-overview-javascript-v3](../../../../wiki/sources/braintree/source-braintree-docs-guides-hosted-fields-overview-javascript-v3.md)

**PASS**  Where does the December Braintree wiki route me for Hosted Fields overview on JavaScript v3 and which task does the document cover?

[[braintree-index]] → [[braintree-web-sdk]] → [[source-braintree-docs-guides-hosted-fields-overview-javascript-v3]]. The December 26, 2026 JavaScript v3 overview explains how Hosted Fields supports SAQ A eligibility and custom checkout design, compares it with Drop-in and specifies the required PayPal privacy disclosure at or before collection.

**PASS**  How does Hosted Fields compare with Drop-in for customization and card data handling?

Hosted Fields lets merchants build their own payment form using existing styles and layout and customize checkout behavior. It uses gateway-hosted iframes for card number, CVV, expiration date and postal code, meeting the external-hosting requirement described for SAQ A eligibility. Drop-in offers the fastest integration and supports custom CSS with less control over the checkout experience. The guide lists both as SAQ A PCI compliant but does not separately specify Drop-in's internal card-data handling or iframe architecture.

[v3-2026-12-26.md](../../../../raw/braintree/docs/guides/hosted-fields/overview/javascript/v3-2026-12-26.md#L16) lines 16, 18, 21, 22, 23, 24, 26, 35, 42, 43, 44, 45, 47, 48, 49, 62, 64

### 63. Braintree PayPal App Switch (Android v5)

[paypal-braintree-integration](../../../../wiki/concepts/paypal-braintree-integration.md) → [source-braintree-docs-guides-paypal-features-app-switch-android-v5](../../../../wiki/sources/braintree/source-braintree-docs-guides-paypal-features-app-switch-android-v5.md)

**PASS**  Where does the December Braintree wiki route me for PayPal App Switch on Android v5 and which task does the document cover?

[[braintree-index]] → [[paypal-braintree-integration]] → [[source-braintree-docs-guides-paypal-features-app-switch-android-v5]]. The December 26, 2026 Android v5 guide covers integrating PayPal App Switch for US merchants, including eligible checkout flows, request configuration, buyer authentication, return routing, web fallback and production enablement.

**PASS**  Which checkout flows support the switch and how does the buyer get back to the app?

App Switch supports One-time Checkout with Pay Now, Saved Payments and Save Payment Method with Purchase, all under the Pay Now experience. One-time Continue is unsupported. One-time checkout and saving with purchase also support Pay Later prioritization through shouldOfferPayLater. Saving with purchase requires buyer approval of both actions and a server-side sale with storeInVaultOnSuccess set to true. Merchants must enable PayPal, complete onboarding, configure and register App Links, enable App Switch on the request and contact PayPal support for production enablement. After launch, the SDK switches only if PayPal is installed and the buyer is eligible, otherwise it falls back to web checkout. After authentication and approval, PayPal redirects the buyer through the merchant's configured App Link. The merchant app handles the return using the stored pending request, tokenizes a successful result and completes the transaction or save. A manual return without completion can produce NoResult. Each App Link path requires its own Android manifest pathPrefix to prevent failed OneTouch or long-lived returns. If Android supported links are disabled, an optional matching bare deep-link scheme enables a Chrome Custom Tab fallback without App Switch.

[v5-2026-12-26.md](../../../../raw/braintree/docs/guides/paypal/features/app-switch/android/v5-2026-12-26.md#L28) lines 28, 30, 32, 35, 36, 37, 39, 44, 45, 55, 56, 57, 58, 59, 60, 73, 77, 78, 79, 84, 151, 152, 156, 163, 168, 171, 175, 179, 180, 189, 191, 212, 225, 242, 261, 311, 315, 317, 329, 333, 339, 368, 370, 374, 393

## Positions 64–66

[Route and search evidence](queries/q64-66/4eb23ae463ff/input.json) · [Audit responses](queries/q64-66/4eb23ae463ff/answer.json)

### 64. Braintree PayPal App Switch (iOS v7)

[paypal-braintree-integration](../../../../wiki/concepts/paypal-braintree-integration.md) → [source-braintree-docs-guides-paypal-features-app-switch-ios-v7](../../../../wiki/sources/braintree/source-braintree-docs-guides-paypal-features-app-switch-ios-v7.md)

**PASS**  Where does the December Braintree wiki route me for PayPal App Switch on iOS v7 and which task does the document cover?

[[braintree-index]] → [[paypal-braintree-integration]] → [[source-braintree-docs-guides-paypal-features-app-switch-ios-v7]]. The December 26, 2026 iOS v7 guide explains how to integrate PayPal App Switch for checkout and saving payment methods, including SDK configuration, buyer authentication, return handling and web fallback.

**PASS**  Which checkout flows support the switch and how does the buyer get back to the app?

US merchants can use App Switch for one-time Pay Now checkout, Saved Payments and Save Payment Method with Purchase. One-time Continue is excluded. One-time checkout and saving with purchase also support Pay Later. Enable PayPal, complete onboarding, configure universal links and app switching, allowlist `paypal` for v7, initialize `BTPayPalClient` during app load and enable App Switch on the request. Tokenization attempts the switch when PayPal is installed and the buyer is eligible. Otherwise the SDK falls back to web authentication through `ASWebAuthenticationSession`. The buyer authenticates, reviews and approves in PayPal, then normally returns through the registered universal link. An optional custom URI scheme fallback is available from SDK 6.41. Buyers may return manually or land in the browser if universal linking fails. Preserve unfinished checkout state and confirm payment or token status when necessary. Returning alone does not establish approval. The SDK callback nonce signals approval and enables final processing. Saving with purchase requires billing agreement consent and a server-side sale with `storeInVaultOnSuccess: true`. The September beta guide's different URL scheme and mandatory email requirement do not govern this December variant, which makes email and phone optional but strongly recommended.

[v7-2026-12-26.md](../../../../raw/braintree/docs/guides/paypal/features/app-switch/ios/v7-2026-12-26.md#L28) lines 28, 30, 32, 35, 36, 37, 39, 44, 45, 55, 56, 57, 58, 59, 60, 73, 77, 78, 79, 88, 127, 139, 144, 145, 149, 157, 184, 264, 284, 295, 316, 349, 352, 353, 355, 360, 369, 374, 375, 380, 381, 382, 383, 384 · [Related v7-2026-09-16.md](../../../../raw/braintree/docs/guides/paypal/app-switch/ios/v7-2026-09-16.md)

### 65. Braintree PayPal App Switch availability (JavaScript v3)

[paypal-braintree-integration](../../../../wiki/concepts/paypal-braintree-integration.md) → [source-braintree-docs-guides-paypal-features-app-switch-javascript-v3](../../../../wiki/sources/braintree/source-braintree-docs-guides-paypal-features-app-switch-javascript-v3.md)

**PASS**  Where does the December Braintree wiki route me for PayPal App Switch availability on JavaScript v3 and which task does the document cover?

[[braintree-index]] → [[paypal-braintree-integration]] → [[source-braintree-docs-guides-paypal-features-app-switch-javascript-v3]]. The December 26, 2026 JavaScript v3 guide establishes PayPal App Switch availability and the supported client integration boundary.

**PASS**  Can a web integration use this flow and what client integrations qualify?

No. The JavaScript v3 guide explicitly excludes JavaScript SDK web integrations. Only native iOS and Android mobile apps integrated with the Braintree mobile SDKs qualify. It directs merchants to their PayPal account manager for more information. The standalone GraphQL guide describes a separate mobile-web integration that excludes US merchants. The September beta guide's broader JavaScript availability statement conflicts with the December SDK guide and does not establish current web SDK support.

[v3-2026-12-26.md](../../../../raw/braintree/docs/guides/paypal/features/app-switch/javascript/v3-2026-12-26.md#L1) lines 1, 2, 7, 14, 17, 18 · [Related app-switch-2026-12-26.md](../../../../raw/braintree/graphql/integration_guides/paypal/features/app-switch-2026-12-26.md) · [Related v7-2026-09-16.md](../../../../raw/braintree/docs/guides/paypal/app-switch/ios/v7-2026-09-16.md)

### 66. Braintree PayPal integration overview (Android v5)

[paypal-braintree-integration](../../../../wiki/concepts/paypal-braintree-integration.md) → [source-braintree-docs-guides-paypal-overview-android-v5](../../../../wiki/sources/braintree/source-braintree-docs-guides-paypal-overview-android-v5.md)

**PASS**  Where does the December Braintree wiki route me for PayPal integration overview on Android v5 and which task does the document cover?

[[braintree-index]] → [[paypal-braintree-integration]] → [[source-braintree-docs-guides-paypal-overview-android-v5]]. The December 26, 2026 Android v5 overview helps merchants select a PayPal payment integration based on business model and checkout experience. It also directs merchants to migrate from Drop-in to the Braintree Android SDK. The website dates Drop-in deprecation to October 1, 2026, ending new features, improvements and bug fixes. Processing remains supported until October 1, 2027, when support ends and processing may be suspended at any time. The separate Android Drop-in README gives September 1 in both years. The December website schedule governs this answer, and neither schedule establishes an actual processing shutdown.

**PASS**  How do one-time, vaulted and recurring payment choices differ?

One-time checkout completes a single purchase through one-click PayPal Checkout without storing the payment method. It suits infrequent, higher-average-order-value purchases such as physical goods. Vaulted payments store the method for future purchases after initial authorization, enabling one-click or seamless repeat payments. They suit frequent, lower-value purchases such as delivery and ride-hailing. Recurring payments store the method for recurring billing. The customer agrees to billing terms at checkout and authorizes ongoing charges upfront, making this option suitable for subscriptions, memberships and automated billing.

[v5-2026-12-26.md](../../../../raw/braintree/docs/guides/paypal/overview/android/v5-2026-12-26.md#L1) lines 1, 2, 7, 16, 19, 20, 22, 24, 31, 33, 36, 37, 38, 40, 42, 43, 44, 45, 46 · [Related README.md](../../../../raw/github/braintree/braintree-android-drop-in/snapshots/2026-10-20-72c0586/files/README.md)

## Positions 67–69

[Route and search evidence](queries/q67-69/265e426d3641/input.json) · [Audit responses](queries/q67-69/265e426d3641/answer.json)

### 67. Braintree PayPal integration overview (iOS v7)

[paypal-braintree-integration](../../../../wiki/concepts/paypal-braintree-integration.md) → [source-braintree-docs-guides-paypal-overview-ios-v7](../../../../wiki/sources/braintree/source-braintree-docs-guides-paypal-overview-ios-v7.md)

**PASS**  Where does the December Braintree wiki route me for PayPal integration overview on iOS v7 and which task does the document cover?

[[braintree-index]] → [[paypal-braintree-integration]] → [[source-braintree-docs-guides-paypal-overview-ios-v7]]. The December 26, 2026 guide helps merchants choose among one-time, vaulted and recurring PayPal payments using the Braintree iOS v7 SDK. It also directs Drop-in users to migrate to the Braintree iOS SDK. The website gives October 1, 2026 for deprecation and October 1, 2027 for unsupported status and possible processing suspension. The separate Drop-in README gives September 1 in both years.

**PASS**  Which flows support later payments and when is approval requested?

Vaulted payments save the payment method for future purchases after initial customer authorization, enabling subsequent one-click or seamless payments. Recurring payments store the method for recurring billing, with the customer agreeing upfront to billing terms at checkout. One-time checkout completes a single purchase without storing the method. This iOS v7 overview does not document Checkout with Vault as a separate flow.

[v7-2026-12-26.md](../../../../raw/braintree/docs/guides/paypal/overview/ios/v7-2026-12-26.md#L16) lines 16, 20, 22, 24, 31, 34, 35, 36, 41, 42, 44 · [Related README.md](../../../../raw/github/braintree/braintree-ios-drop-in/snapshots/2026-10-27-ae66bc6/files/README.md)

### 68. Braintree PayPal integration overview (JavaScript v3)

[paypal-braintree-integration](../../../../wiki/concepts/paypal-braintree-integration.md) → [source-braintree-docs-guides-paypal-overview-javascript-v3](../../../../wiki/sources/braintree/source-braintree-docs-guides-paypal-overview-javascript-v3.md)

**PASS**  Where does the December Braintree wiki route me for PayPal integration overview on JavaScript v3 and which task does the document cover?

[[braintree-index]] → [[paypal-braintree-integration]] → [[source-braintree-docs-guides-paypal-overview-javascript-v3]]. The December 26, 2026 guide helps merchants choose among four PayPal integration flows for the Braintree JavaScript v3 SDK, covering one-time payments, vaulted payments, recurring payments and Checkout with Vault.

**PASS**  How does checkout with vault differ from a one-time payment?

One-time checkout completes a single payment without saving the payment method. Checkout with Vault combines the initial one-time purchase with automatic storage of the payment method when the first payment is completed. It also stores a billing agreement for future transactions, such as repeat purchases or account top-ups. Recurring billing authorization is a separate flow.

[v3-2026-12-26.md](../../../../raw/braintree/docs/guides/paypal/overview/javascript/v3-2026-12-26.md#L16) lines 16, 19, 24, 25, 26, 27, 29, 32, 33, 34, 35

### 69. Braintree PINless debit transaction search

[Direct raw reference](../../../../raw/braintree/docs/guides/pinless-debit/optimized-debit-routing/transaction-search-with-debit-network-2026-12-26.md)

**PASS**  Where does the December Braintree wiki route me for PINless debit transaction search and which task does the document cover?

[[braintree-index]] → [[raw/braintree/docs/guides/pinless-debit/optimized-debit-routing/transaction-search-with-debit-network-2026-12-26|Braintree PINless debit transaction search]]. This direct December 26, 2026 reference covers retrieving transactions by transaction ID or the debit network used for optimized debit routing, also called Least Cost Routing. It includes SDK and GraphQL examples without specifying an SDK version.

**PASS**  What can be searched by debit network and how does that differ from an ID lookup?

A debit-network search retrieves transactions routed through the specified network, potentially returning multiple matches. An ID lookup targets a particular transaction. Ruby demonstrates filtering by STAR, and GraphQL demonstrates the same network filter combined with inclusive creation-time bounds and paginated results. Java, Node.js and Python demonstrate reading the debit network from a transaction result. Their examples do not show how to construct a network search. The guide does not establish that a date range is mandatory.

[transaction-search-with-debit-network-2026-12-26.md](../../../../raw/braintree/docs/guides/pinless-debit/optimized-debit-routing/transaction-search-with-debit-network-2026-12-26.md#L15) lines 15, 17, 18, 28, 33, 34, 37, 47, 55, 60, 61, 64, 66, 67, 68, 69, 70, 71, 75, 80, 241, 242, 244, 245, 246

## Positions 70–72

[Route and search evidence](queries/q70-72/c862b61c3954/input.json) · [Audit responses](queries/q70-72/c862b61c3954/answer.json)

### 70. Braintree PayPal Order additional options (Node.js)

[paypal-braintree-integration](../../../../wiki/concepts/paypal-braintree-integration.md) → [source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-additional-options-node](../../../../wiki/sources/braintree/source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-additional-options-node.md)

**PASS**  Where does the December Braintree wiki route me for PayPal Order additional options on Node.js and which task does the document cover?

[[braintree-index]] and [[paypal-braintree-integration]] route to [[source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-additional-options-node]], the December 26, 2026 Node.js reference for configuring server-side payment method options that manage transactions against a PayPal Order.

**PASS**  What server-side options are passed when creating a payment method and what does the example illustrate?

Pass `paymentMethodNonce` and the additional fields under `options.paypal`. `amount` can update the buyer-approved cart amount, but the currency must match tokenization. `orderId` stays on Braintree for the order itself. Capture order IDs reach PayPal as invoice numbers, which are searchable in the PayPal Console and must be unique within the merchant’s PayPal business account. `customField` provides merchant tracking information visible in PayPal reports but hidden from customers. `description` appears on customer email receipts and is limited to 127 characters. `shipping` supplies the destination address. Callback and Promise examples illustrate creating a new Vault customer with a payment method or adding one to an existing customer. An unsuccessful customer lookup returns `notFoundError`.

[node-2026-12-26.md](../../../../raw/braintree/docs/reference/general/paypal-advanced-options/paypal-order/additional-options/node-2026-12-26.md#L17) lines 17, 18, 19, 20, 21, 22, 23, 29, 35, 38, 40, 45, 60, 65, 67, 97, 103, 104, 106, 127, 129, 152

### 71. Braintree PayPal Order client integration (Android v5)

[paypal-braintree-integration](../../../../wiki/concepts/paypal-braintree-integration.md) → [source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-client-side-android-v5](../../../../wiki/sources/braintree/source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-client-side-android-v5.md)

**PASS**  Where does the December Braintree wiki route me for PayPal Order client integration on Android v5 and which task does the document cover?

[[braintree-index]] and [[paypal-braintree-integration]] route to [[source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-client-side-android-v5]], the December 26, 2026 Android v5 PayPal Order client guide covering nonce handoff, country availability and currency presentment. The guide supplies no Android implementation code or nonce creation instructions.

**PASS**  Where does the nonce go and which country and currency constraints apply?

Send the nonce to the merchant’s server, where a Braintree server SDK call associates it with a customer’s payment method. PayPal is available to merchants in all Braintree-supported countries and customers in 140+ countries. Checkout with PayPal displays the transaction currency to the customer and supports all currencies supported by PayPal REST APIs. The guide refers readers to the server-side section for charging in a specific currency.

[v5-2026-12-26.md](../../../../raw/braintree/docs/reference/general/paypal-advanced-options/paypal-order/client-side/android/v5-2026-12-26.md#L8) lines 8, 15, 17, 20, 22, 25, 27, 29

### 72. Braintree PayPal Order client integration (iOS v7)

[paypal-braintree-integration](../../../../wiki/concepts/paypal-braintree-integration.md) → [source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-client-side-ios-v7](../../../../wiki/sources/braintree/source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-client-side-ios-v7.md)

**PASS**  Where does the December Braintree wiki route me for PayPal Order client integration on iOS v7 and which task does the document cover?

[[braintree-index]] and [[paypal-braintree-integration]] route to [[source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-client-side-ios-v7]], the December 26, 2026 iOS v7 PayPal Order client guide covering invocation from a custom button, Swift `.order` intent, tokenization and server-side nonce association. The v7 route links to iOS v6 setup, and the capture does not establish the Swift example’s compatibility with v7.

**PASS**  What is required before invoking the flow and how is currency presentment handled?

First create, verify and link the PayPal account in the Braintree Control Panel, integrate the Braintree iOS SDK and obtain a client token. The Swift example sets the checkout request’s intent to `.order` and invokes `tokenizePayPalAccount`. After customer consent and pop-up closure, successful tokenization returns a nonce for the merchant’s server to associate with a customer’s payment method through a Braintree server SDK call. The example marks `currencyCode` as optional and uses USD. Checkout with PayPal displays the transaction currency and supports all currencies supported by PayPal REST APIs. Charging in a specific currency is covered by the linked server-side guidance.

[v7-2026-12-26.md](../../../../raw/braintree/docs/reference/general/paypal-advanced-options/paypal-order/client-side/ios/v7-2026-12-26.md#L8) lines 8, 17, 18, 19, 22, 24, 37, 40, 41, 43, 44, 49, 50, 51, 55, 57, 58

## Positions 73–75

[Route and search evidence](queries/q73-75/0f7079920691/input.json) · [Audit responses](queries/q73-75/0f7079920691/answer.json)

### 73. Braintree PayPal Order client integration (JavaScript v3)

[paypal-braintree-integration](../../../../wiki/concepts/paypal-braintree-integration.md) → [source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-client-side-javascript-v3](../../../../wiki/sources/braintree/source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-client-side-javascript-v3.md)

**PASS**  Where does the December Braintree wiki route me for PayPal Order client integration on JavaScript v3 and which task does the document cover?

[[braintree-index]] → [[paypal-braintree-integration]] → [[source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-client-side-javascript-v3]]. The December 26, 2026 guide covers client-side PayPal Order integration with Braintree JavaScript v3, including component initialization, order creation, tokenization and server handoff. Its examples require SDK 3.90.0 or higher. PayPal checkout.js is deprecated.

**PASS**  What initializes the order flow and how does the server receive the payment method?

Access is limited to select merchants. Create, verify and link the PayPal account in the Braintree Control Panel, then generate a server-side client token to initialize the Braintree client and PayPal Checkout component. Load the PayPal SDK with order intent and the intended currency. The PayPal button's createOrder callback invokes createPayment with flow='checkout', intent='order', amount and currency. Intent and currency must match loadPayPalSDK. After buyer consent and pop-up closure, onApprove calls tokenizePayment. Successful tokenization returns payload.nonce, which the client sends to the server for association with the customer's payment method through a Braintree server SDK call.

[v3-2026-12-26.md](../../../../raw/braintree/docs/reference/general/paypal-advanced-options/paypal-order/client-side/javascript/v3-2026-12-26.md#L19) lines 19, 22, 23, 25, 37, 39, 46, 155, 217, 218, 221, 222, 225, 226, 227, 232, 233, 234, 235, 236, 237, 252, 253, 254, 270

### 74. Braintree PayPal Order overview (Android v5)

[paypal-braintree-integration](../../../../wiki/concepts/paypal-braintree-integration.md) → [source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-overview-android-v5](../../../../wiki/sources/braintree/source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-overview-android-v5.md)

**PASS**  Where does the December Braintree wiki route me for PayPal Order overview on Android v5 and which task does the document cover?

[[braintree-index]] → [[paypal-braintree-integration]] → [[source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-overview-android-v5]]. The December 26, 2026 Android v5 overview explains PayPal Order availability, its differences from Authorize and Sale, and how merchants handle delayed or staggered fulfillment.

**PASS**  Who has access and which steps follow buyer approval of the order?

PayPal Order is in limited release for select merchants who can contact Braintree to request access. Buyer approval validates the ability to pay without authorizing or holding funds. The merchant must subsequently submit authorization and settlement separately, potentially authorizing each item when ready to ship and capturing after shipment. Authorization and capture are permitted up to 90 days after order placement, with total capture capped at the approved amount plus an unspecified tolerance. After 90 days, any uncaptured balance is forfeited and requires buyer approval of a new order. The Android v5 overview identifies Android v2 as the introduction version, while the supplemental JavaScript v3 guide identifies Android v3. The earliest Android version is therefore disputed.

[v5-2026-12-26.md](../../../../raw/braintree/docs/reference/general/paypal-advanced-options/paypal-order/overview/android/v5-2026-12-26.md#L15) lines 15, 20, 22, 26, 27, 31, 32, 33, 34, 38, 50, 53, 54, 55, 59 · [Related v3-2026-12-26.md](../../../../raw/braintree/docs/reference/general/paypal-advanced-options/paypal-order/client-side/javascript/v3-2026-12-26.md)

### 75. Braintree PayPal Order overview (iOS v7)

[paypal-braintree-integration](../../../../wiki/concepts/paypal-braintree-integration.md) → [source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-overview-ios-v7](../../../../wiki/sources/braintree/source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-overview-ios-v7.md)

**PASS**  Where does the December Braintree wiki route me for PayPal Order overview on iOS v7 and which task does the document cover?

[[braintree-index]] → [[paypal-braintree-integration]] → [[source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-overview-ios-v7]]. The December 26, 2026 iOS v7 overview explains PayPal Order availability, payment-method distinctions and the authorization and capture lifecycle for complex fulfillment.

**PASS**  What is the availability status and how does an order differ from a completed payment?

PayPal Order is in limited release for select merchants, who can contact Braintree to request access. The guide dates its iOS introduction to v4. An approved Order only validates the customer's ability to pay, with no authorization, funds hold or capture at that stage. Sale authorizes and captures simultaneously, while the default Authorize method authorizes at checkout and requires separate settlement. For Order, the merchant must submit authorization and settlement separately and may do so for individual shipments. Authorization and capture must occur within 90 days of order placement, subject to the buyer-approved amount plus an unspecified tolerance. Any remaining uncaptured balance is then forfeited and requires buyer approval on a new order.

[v7-2026-12-26.md](../../../../raw/braintree/docs/reference/general/paypal-advanced-options/paypal-order/overview/ios/v7-2026-12-26.md#L14) lines 14, 19, 21, 22, 25, 26, 30, 31, 32, 33, 37, 49, 52, 53, 54, 57

## Positions 76–78

[Route and search evidence](queries/q76-78/e89d38c5f02c/input.json) · [Audit responses](queries/q76-78/e89d38c5f02c/answer.json)

### 76. Braintree PayPal Order overview (JavaScript v3)

[paypal-braintree-integration](../../../../wiki/concepts/paypal-braintree-integration.md) → [source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-overview-javascript-v3](../../../../wiki/sources/braintree/source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-overview-javascript-v3.md)

**PASS**  Where does the December Braintree wiki route me for PayPal Order overview on JavaScript v3 and which task does the document cover?

[[braintree-index]] → [[paypal-braintree-integration]] → [[source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-overview-javascript-v3]]. The December 26, 2026 JavaScript v3 overview explains how PayPal Order validates a customer's ability to pay without holding funds, allowing separate authorization and settlement for complex or staggered fulfillment.

**PASS**  Who can integrate PayPal Order and what timing restrictions are stated?

PayPal Order is a limited release for select merchants who can contact Braintree to request access. It was introduced in Android v2, iOS v4 and JavaScript v3. Only the Checkout flow is eligible. The client-side Vault flow is excluded, although the separate Node.js guide permits server-side association with a new or existing Vault customer. Merchants can authorize and capture separately for up to 90 days after order placement, including separate authorizations and captures for individual shipments. Total capture is limited to the customer-approved amount plus an unspecified tolerance. After 90 days, uncaptured funds are forfeited and collecting the outstanding amount requires customer approval of a new order.

[v3-2026-12-26.md](../../../../raw/braintree/docs/reference/general/paypal-advanced-options/paypal-order/overview/javascript/v3-2026-12-26.md#L15) lines 15, 16, 32, 33, 34, 35, 39, 51, 54, 55, 56, 59, 69, 72, 73 · [Related node-2026-12-26.md](../../../../raw/braintree/docs/reference/general/paypal-advanced-options/paypal-order/additional-options/node-2026-12-26.md)

### 77. Braintree PayPal Order testing and go-live (Node.js)

[paypal-braintree-integration](../../../../wiki/concepts/paypal-braintree-integration.md) → [source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-testing-go-live-node](../../../../wiki/sources/braintree/source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-testing-go-live-node.md)

**PASS**  Where does the December Braintree wiki route me for PayPal Order testing and go-live on Node.js and which task does the document cover?

[[braintree-index]] → [[paypal-braintree-integration]] → [[source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-testing-go-live-node]]. The December 26, 2026 Node.js guide covers linked PayPal Order sandbox testing, production configuration and live transaction verification. It specifies no Node.js SDK version.

**PASS**  How is linked testing set up and what production credentials are needed?

Full end-to-end testing, reporting and email receipts require linking the PayPal and Braintree sandboxes. Create or use a PayPal Business sandbox account in the same country as the Braintree sandbox, create an app under that same test account and obtain its associated email, client ID and client secret. In the Braintree sandbox Control Panel, go to Settings → Account Settings → Payment Methods → PayPal → Link Sandbox, enter those details and select Link PayPal Sandbox. Some fake nonces may stop working after linking. Using the merchant's own PayPal business account as the customer causes declines in both linked testing and production. Nothing transfers from sandbox to production. Recreate processing settings and any applicable recurring billing plans and settings. Configure the server for production with the production merchant ID, public key and private key. Both keys are environment- and user-specific, and the integration accepts only one key set. Braintree recommends obtaining it through a designated API user with Account Admin permissions and an email independent of any individual employee, because suspending or deleting the key owner could break the connection and cause failed transactions. The client needs no configuration change because it receives its token from the server. Verify production with a couple of low-value sales per intended payment method, submit them for settlement and confirm bank deposits, typically a few days after settlement. Real payment methods are required, and settled tests debit funds and incur fees.

[node-2026-12-26.md](../../../../raw/braintree/docs/reference/general/paypal-advanced-options/paypal-order/testing-go-live/node-2026-12-26.md#L17) lines 17, 18, 20, 25, 26, 27, 29, 31, 32, 35, 36, 37, 40, 41, 42, 43, 49, 51, 52, 53, 54, 55, 56, 63, 68, 69, 70, 71, 72, 73, 74, 75, 78, 80, 81, 82, 84, 87, 88, 89, 92, 96, 97, 98, 99, 104, 105, 108, 109, 110, 111, 113

### 78. Braintree Proxy servers (Node.js)

[braintree-server-sdk](../../../../wiki/concepts/braintree-server-sdk.md) → [source-braintree-docs-reference-general-proxy-servers-node](../../../../wiki/sources/braintree/source-braintree-docs-reference-general-proxy-servers-node.md)

**PASS**  Where does the December Braintree wiki route me for Proxy servers on Node.js and which task does the document cover?

[[braintree-index]] → [[braintree-server-sdk]] → [[source-braintree-docs-reference-general-proxy-servers-node]]. The December 26, 2026 Node.js Proxy Servers guide establishes whether the Braintree Node server SDK supports proxy configuration. It specifies no SDK version.

**PASS**  Is proxy configuration available in the SDK named by this page?

No. The guide explicitly states that proxy configuration is unavailable in the Node SDK. It provides no version-specific exceptions or configuration procedure.

[node-2026-12-26.md](../../../../raw/braintree/docs/reference/general/proxy-servers/node-2026-12-26.md#L6) lines 6, 7, 14, 17, 18

## Positions 79–81

[Route and search evidence](queries/q79-81/9ccbf2e2495b/input.json) · [Audit responses](queries/q79-81/9ccbf2e2495b/answer.json)

### 79. Braintree Validation errors overview (Node.js)

[braintree-server-sdk](../../../../wiki/concepts/braintree-server-sdk.md) → [source-braintree-docs-reference-general-validation-errors-overview-node](../../../../wiki/sources/braintree/source-braintree-docs-reference-general-validation-errors-overview-node.md)

**PASS**  Where does the December Braintree wiki route me for Validation errors overview on Node.js and which task does the document cover?

[[braintree-index]] → [[braintree-server-sdk]] → [[source-braintree-docs-reference-general-validation-errors-overview-node]]. The unversioned Node.js server SDK guide explains how to inspect validation errors returned when invalid parameters prevent an API call from being processed. Its error-result-object link points to Ruby documentation.

**PASS**  How are nested validation errors organized and how can errors at every level be retrieved?

Errors mirror the request parameter hierarchy, such as customer → creditCard → billingAddress. Iterate over result.errors.deepErrors() to retrieve an array of errors across every level, each containing code, message and attribute. Chain for() to select a nested level, use length to count errors only at that level and on() to select an attribute. Errors without a specific input parameter use base. Add-on and discount errors follow zero-based request order and can be selected with forIndex().

[node-2026-12-26.md](../../../../raw/braintree/docs/reference/general/validation-errors/overview/node-2026-12-26.md#L16) lines 16, 17, 18, 19, 24, 54, 57, 63, 92, 115, 158, 161, 167, 172, 177, 198, 217, 218

### 80. Braintree Go live (Node.js)

[braintree-payment-platform](../../../../wiki/concepts/braintree-payment-platform.md) → [source-braintree-docs-start-go-live-node](../../../../wiki/sources/braintree/source-braintree-docs-start-go-live-node.md)

**PASS**  Where does the December Braintree wiki route me for Go live on Node.js and which task does the document cover?

[[braintree-index]] → [[braintree-payment-platform]] → [[source-braintree-docs-start-go-live-node]]. The Node.js Go Live guide covers moving a tested sandbox integration into production and verifying live transactions. The capture describes its gateway example as using the latest Node SDK without specifying a numeric version.

**PASS**  Which accounts, credentials and environment changes are needed for production?

Contact Sales for a production account if needed. Sandbox and production are separate, with different logins, merchant IDs and API keys. Nothing transfers, so recreate processing options and any recurring billing plans or settings used. Braintree recommends a dedicated API user with Account Admin permissions and an email independent of any single employee, since suspending or deleting an individual user could break payments. Log in as that API user and configure the server with braintree.Environment.Production, the production merchant ID and one user's production public/private key pair. Both keys are environment- and user-specific, and only one set can be used. Clients receiving client tokens from the server need no configuration change. Test a couple of low-value sales per accepted payment method, submit them for settlement and confirm bank deposits. Sandbox test values fail in production, and settled tests debit real payment methods and incur fees.

[node-2026-12-26.md](../../../../raw/braintree/docs/start/go-live/node-2026-12-26.md#L19) lines 19, 26, 31, 33, 35, 40, 43, 44, 45, 47, 52, 57, 63, 64, 65, 66, 71, 77, 82, 86

### 81. Braintree Client setup (Android v5)

[braintree-android-sdk](../../../../wiki/concepts/braintree-android-sdk.md) → [source-braintree-docs-start-hello-client-android-v5](../../../../wiki/sources/braintree/source-braintree-docs-start-hello-client-android-v5.md)

**PASS**  Where does the December Braintree wiki route me for Client setup on Android v5 and which task does the document cover?

[[braintree-index]] → [[braintree-android-sdk]] → [[source-braintree-docs-start-hello-client-android-v5]]. The Android SDK v5 client setup guide covers certificate upgrades and Drop-in migration. Android v5 does not support Drop-In UI and directs developers to Android v4 documentation for Drop-In setup.

**PASS**  What certificate deadline and upgrade instructions apply to the Android client?

The guide sets March 30, 2026 as the mobile SDK SSL certificate expiration deadline. Upgrade Android SDK to 4.45.0+ or 5.0.0+ for updated certificates and decommission affected published app versions or force users to upgrade by that deadline. The guide warns that otherwise 100% of customer traffic would fail. Separately, it directs developers to migrate from Drop-in to the Braintree Android SDK as soon as possible. The website dates Drop-in deprecation to October 1, 2026, ending new features, improvements and bug fixes. Payment processing remains supported until October 1, 2027, when assistance ends and processing may be suspended at any time. The supplemental Android Drop-in README instead gives September 1 in both years and has separate Drop-in package upgrade guidance. The named website guide governs this answer. Neither schedule establishes that processing actually stopped.

[v5-2026-12-26.md](../../../../raw/braintree/docs/start/hello-client/android/v5-2026-12-26.md#L18) lines 18, 20, 26, 28, 30, 36 · [Related README.md](../../../../raw/github/braintree/braintree-android-drop-in/snapshots/2026-10-20-72c0586/files/README.md)

## Positions 82–84

[Route and search evidence](queries/q82-84/8ccd0cdf41bb/input.json) · [Audit responses](queries/q82-84/8ccd0cdf41bb/answer.json)

### 82. Braintree Client setup (iOS v7)

[braintree-ios-sdk](../../../../wiki/concepts/braintree-ios-sdk.md) → [source-braintree-docs-start-hello-client-ios-v7](../../../../wiki/sources/braintree/source-braintree-docs-start-hello-client-ios-v7.md)

**PASS**  Where does the December Braintree wiki route me for Client setup on iOS v7 and which task does the document cover?

[[braintree-index]] → [[braintree-ios-sdk]] → [[source-braintree-docs-start-hello-client-ios-v7]]. The December 26, 2026 guide covers Braintree iOS v7 client setup. V7 does not support Drop-In UI. It directs developers to the iOS v5 documentation for Drop-In setup and existing Drop-in users to migrate to the Braintree iOS SDK.

**PASS**  What certificate deadline and upgrade instructions apply to the iOS client?

The SSL certificate expiration deadline was March 30, 2026 for both iOS and Android. Developers had to retire affected published app versions or force an upgrade containing updated certificates by that date. Otherwise, the guide warns that 100% of customer traffic would fail. It specifies no minimum iOS upgrade version. The stated versions 4.45.0+ and 5.0.0+ apply only to Android. Separately, the website dates Drop-in deprecation to October 1, 2026 and unsupported status to October 1, 2027, when assistance ends and processing may be suspended. The supplemental Drop-in README gives September 1 in both years, conflicting with the governing website guide.

[v7-2026-12-26.md](../../../../raw/braintree/docs/start/hello-client/ios/v7-2026-12-26.md#L14) lines 14, 18, 22, 24, 26, 32 · [Related README.md](../../../../raw/github/braintree/braintree-ios-drop-in/snapshots/2026-10-27-ae66bc6/files/README.md)

### 83. Braintree Server setup (Node.js)

[braintree-server-sdk](../../../../wiki/concepts/braintree-server-sdk.md) → [source-braintree-docs-start-hello-server-node](../../../../wiki/sources/braintree/source-braintree-docs-start-hello-server-node.md)

**PASS**  Where does the December Braintree wiki route me for Server setup on Node.js and which task does the document cover?

[[braintree-index]] → [[braintree-server-sdk]] → [[source-braintree-docs-start-hello-server-node]]. The December 26, 2026 unversioned Node.js server setup guide covers SDK installation, gateway configuration, client token generation, receiving payment method nonces, creating sales with client device data and testing in the sandbox before production.

**PASS**  How is the gateway configured and what should the server do with a client token?

Install the braintree package and configure BraintreeGateway with the sandbox environment, merchant ID, public key and private key. The server generates a client token containing the authorization and configuration needed to initialize the client SDK, then sends it to the frontend. An optional customerId enables returning customers to select previously used payment methods. An unknown customer produces a customer-not-found response. JavaScript integrations can embed the token in generated HTML or JavaScript, while mobile apps must request it. The client subsequently returns a separate payment method nonce, which the server uses with the amount and client device data to create a sale. The examples request submission for settlement. Always develop and test against the sandbox before processing live transactions.

[node-2026-12-26.md](../../../../raw/braintree/docs/start/hello-server/node-2026-12-26.md#L14) lines 14, 25, 28, 36, 37, 38, 39, 40, 53, 56, 57, 59, 73, 85, 86, 87, 100, 105, 107, 122, 126, 128, 129, 131, 158, 165

### 84. Braintree Reader Management System beta

[braintree-in-person](../../../../wiki/concepts/braintree-in-person.md) → [source-braintree-in-person-post-launch-activities-reader-management-system-rms-available-in-beta-only](../../../../wiki/sources/braintree/source-braintree-in-person-post-launch-activities-reader-management-system-rms-available-in-beta-only.md)

**PASS**  Where does the December Braintree wiki route me for Reader Management System beta and which task does the document cover?

[[braintree-index]] → [[braintree-in-person]] → [[source-braintree-in-person-post-launch-activities-reader-management-system-rms-available-in-beta-only]]. The December 26, 2026 Braintree In-Person post-launch guide covers enabling and using the limited-beta Reader Management System to manage locations, pair and move readers, and initiate firmware updates.

**PASS**  What does RMS manage, where can it be accessed and what availability limits apply?

RMS is a web-based tool built into the Braintree Control Panel for remotely managing reader fleets and locations. Users can inspect reader details, firmware versions and customizable options, create or edit locations, pair readers using their displayed six-digit codes, move readers between locations and initiate firmware updates for one or more readers using Update Software. The guide provides sandbox and production Control Panel login routes. Under Settings → Team → Roles, create or edit a role associated with the user and enable “Manage In-Person Locations, Configurations, and Readers” under In-Person. RMS then appears in the top navigation bar. The capture describes limited-beta availability only. Q1 2025 was a projected general availability date, and the guide does not confirm that general availability occurred.

[reader-management-system-rms-available-in-beta-only-2026-12-26.md](../../../../raw/braintree/in-person/post-launch-activities/reader-management-system-rms-available-in-beta-only-2026-12-26.md#L15) lines 15, 17, 20, 25, 28, 32, 34, 37, 40, 43, 45, 52, 57, 60, 63, 66, 69, 83, 88, 102, 105, 107, 124, 129, 140, 143, 147
