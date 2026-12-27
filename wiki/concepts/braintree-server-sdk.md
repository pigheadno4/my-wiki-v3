---
title: "Braintree Server SDK"
type: concept
category: technology
tags: [braintree, server-sdk, checkout, transactions, vault, subscriptions, webhooks]
---

## Braintree Server SDK

Braintree server SDKs connect a merchant backend to the Braintree Gateway. Client SDKs collect or approve a payment method and return a payment-method nonce or vaulted token; the server SDK uses that identifier for transaction, vault, subscription, and related gateway operations. A server SDK does not render checkout or establish that a payment method is enabled for a merchant or buyer.

## Shared Integration Model

The independently retained Node, PHP, and Ruby packages expose the same broad boundary through language-specific APIs:

- generate client tokens for browser or native SDK initialization;
- create and manage customers and vaulted payment methods;
- authorize transactions, submit them for settlement, partially settle, void, and refund;
- process PayPal and Venmo instruments returned by supported client integrations;
- create and manage plans and subscriptions; and
- verify and parse signed webhook notifications.

Exact methods, credential rules, transport behavior, supported runtime versions, and release changes remain package-qualified. Evidence from one language SDK must not be attributed to another without confirming it in that package's retained source.

## Checkout and Credential Boundary

Merchant backends must calculate trusted amounts and decide fulfillment from server-side state. A nonce is a short-lived processing input, while a vaulted token identifies a reusable payment method subject to product and merchant eligibility. Immediate settlement submission is optional; merchants can also authorize first and submit later.

Both retained SDKs support merchant API-key credentials and OAuth access tokens for ordinary gateway calls. The PHP implementation additionally makes the webhook boundary explicit: verification requires public/private API keys, so an access token alone is insufficient for webhook parsing.

## Versioned Evidence

- `braintree@3.39.0` at SHA `7a9270aaf31eb87819add64a768652243f90007c` is the retained Node.js baseline.
- `braintree_php@6.37.0` at SHA `0f53ece38397c9fed05b94620634a5a23ef8ee48` is the retained PHP baseline.
- `braintree@4.40.0` at SHA `1217992763cc13f33dbd8b6c51ad2ae058ddd2a8` is the retained Ruby baseline.

The Node and PHP baselines expose `preferredPaymentMethodToken` during client-token generation; the Ruby `4.40.0` client-token signature does not. All three warn that legacy Venmo SDK parameters are unsupported in favor of Pay with Venmo. This confirms the broad gateway contract while also demonstrating why optional fields must remain package-qualified. Current enablement and client experience still require client-SDK and product documentation evidence.

## Identifier Validation Across Server SDKs

For customer, payment-method and transaction lookups, **keep the original ID or token as a string**. Parsing `"00123"` as a number loses leading zeros, and JavaScript can lose precision on large IDs. Validate the input type before calling the SDK. The table describes local checks before HTTP, not whether the gateway will find the resource.

| Lookup input | Node.js `3.41.1` | PHP `6.40.1` | Ruby `4.42.0` |
| --- | --- | --- | --- |
| `12345`, `"12345"` or `"00123"` | Pass | Pass | Pass |
| `0` or `"0"` as customer ID | Pass | Pass | Pass |
| `0` or `"0"` as payment-method token or transaction ID | Pass | Reject | Pass |
| Numeric `12345.0` | Pass | Reject | Reject |
| `1.5` or an empty string | Reject | Reject | Reject |
| Boolean `true` | Reject | Reject | Passes as `"true"` |

- **Node.js** converts only JavaScript safe integers to strings for the character check. `12345.0` and `12345` are the same JavaScript number. An invalid lookup ID rejects with `NotFoundError`. [[source-github-braintree-node]]
- **PHP** accepts native integers, not floats. Customer lookup checks for `null`; payment-method and transaction lookups use `empty()` first, rejecting both forms of zero with `InvalidArgumentException`. Converting `0` to `"0"` does not fix those calls. [[source-github-braintree-php]]
- **Ruby** validates `value.to_s`, not the original type. Even a boolean can produce a valid-looking string. Rejected lookup IDs raise `ArgumentError`. [[source-github-braintree-ruby]]

These rules describe URL identifiers, not request-body validation. They do not change how the merchant creates a vault entry or submits a sale.

## Node.js `3.40.0` Security and Search Boundary

The Node.js `braintree@3.40.0` update at SHA `deb5227f1c4824b1f622115caf2ba4302134d375` expands path-ID/token checks across gateway operations. The shared helper now accepts only nonempty strings matching `^[A-Za-z0-9_-]+$`; affected calls reject locally with `NotFoundError` before HTTP dispatch. Existing Address and Dispute helper callers inherit this stricter rule even though those files are unchanged. This is path-segment validation, not merchant authorization or proof that an object is absent. Audit custom IDs and error handling rather than sanitizing IDs into a different identity. Request-body IDs are not universally covered.

Transaction search adds `achType` with `braintree.Transaction.AchType.SameDay` (`same_day`) and `.Standard` (`standard`). This filters transaction search; it does not enable ACH or guarantee settlement timing. The changelog also announces refund `surchargeAmount` support, but both retained Node versions already forward the refund options object. Do not describe that announcement as a newly added forwarding implementation or confirmed gateway acceptance.

These findings belong specifically to the Node repository, not Ruby's identically named `braintree` package. Historical baselines above remain valid. See [[source-github-braintree-node]] and [[changelog-github-braintree-node]].

## Node.js `3.41.0` Reversal and External Vault

Node package `braintree@3.41.0` adds `gateway.transaction.reverse(transactionId, options)` and posts to `/transactions/{id}/reverse`. The existing strict string path-ID helper rejects invalid IDs with `NotFoundError` before HTTP. The gateway chooses void or full refund; the SDK does not implement a local status-based fallback. Unlike PHP's explicit reversal signature, Node forwards non-null options under `transaction` without `verifyKeys()`. This is not evidence of arbitrary-field acceptance or an amount-specific partial-refund API. API validation failures remain resolved `success: false` results, distinct from rejected path/transport errors. [[source-github-braintree-node]]

`externalVault.previousMastercardTransactionLinkId` is added to the transaction signature used by sale and the card-verification create signature. Direct transaction create/credit already forward attributes without that signature validation; the field addition must not be described as new forwarding in every entry point. Five validation constants cover reversal availability and transaction/verification external-vault errors. Node/npm requirements and dependencies are unchanged; all older Node and independently versioned Ruby/PHP history remain preserved. [[changelog-github-braintree-node]]

## Node.js `3.41.1` Integer IDs in Request Paths

The Node SDK rejected `gateway.customer.find(12345)` locally with `NotFoundError` in `3.40.0` and `3.41.0`. In `braintree@3.41.1` the shared path check converts JavaScript safe integers to strings before applying the same character rules. The request can now reach the gateway. The string `"12345"` works with either rule; keep IDs with leading zeros or more than safe integer precision as strings.

The same check applies to existing vaulted-token lookups and transaction operations such as refund and reversal. It does not change vault creation, sale request bodies or gateway eligibility. This is a Node-specific fix. See [[source-github-braintree-node]] and [[changelog-github-braintree-node]].

## PHP `6.38.0` Security and Transaction Boundary

`braintree_php@6.38.0` at SHA `2a97c3d516a1ee66e710db8140a835d79789627a` extends use of the existing `Util::isInvalidPathSegment()` helper across 14 gateway classes. It requires a string matching `^[A-Za-z0-9_-]+$`; several gateway validators additionally reject PHP `empty()` values. Numeric IDs must therefore be passed as valid strings, and the string `"0"` is rejected by the validators using `empty()`. Existing regex checks are replaced in some classes, while others gain new checks before HTTP dispatch. Transaction-line-item lookup broadens its previous lowercase-only allowlist. These checks do not establish merchant authorization, object existence, or validation of every identifier in request bodies.

PHP does not use a uniform exception for these failures: private ID validators throw `InvalidArgumentException`, while the new inline checks in merchant-account, nonce, US-bank-account/verification and testing operations throw `Braintree\Exception\NotFound`. Preserve these distinctions when adapting error handling; do not sanitize a rejected ID into a different identity. Subscription `retryCharge()` still sends its subscription ID in the request body rather than through the path helper.

Settlement submission gains `shipping` and `shippingAddressId`; partial-settlement requests inherit the same signature. Refund options gain an explicitly allowed `surchargeAmount` field and the validation-code constant `TRANSACTION_SURCHARGE_NOT_ON_ORIGINAL_SALE` (`97605`). Search gains `TransactionSearch::achType()` with `Transaction::ACH_TYPE_SAME_DAY` and `ACH_TYPE_STANDARD`. These are package-specific request/search surfaces, not proof of gateway acceptance, ACH enablement, settlement timing or refund success. The `6.37.0` baseline is preserved. See [[source-github-braintree-php]] and [[changelog-github-braintree-php]].

## PHP `6.39.0` Reversal and External Vault

`braintree_php@6.39.0` adds static and gateway `reverse()` / `reverseNoValidate()` methods. Reversal validates the existing transaction ID and allows only `apiRequestKey` in its options, then POSTs to `/transactions/{id}/reverse`. The gateway chooses void or full refund; the SDK does not inspect status or implement a local fallback, and this method has no partial-refund amount input. Despite its name, `reverseNoValidate()` calls `reverse()` and therefore retains local checks; it unwraps the transaction on success or throws `Braintree\Exception\ValidationsFailed` for a validation result. No universal eligibility, automatic retry or server idempotency guarantee follows from these client methods. [[source-github-braintree-php]]

Transaction create/sale and static `CreditCardVerification::create()` accept `externalVault.previousMastercardTransactionLinkId`. The static verification wrapper actually invokes `Util::verifyKeys()`; the unchanged direct gateway create method posts attributes without that wrapper's key check. This is PHP-specific evidence, not the Ruby verification path. Five new constants represent reversal availability and transaction/verification external-vault validation. They do not establish merchant enablement or all required-field rules. All earlier PHP knowledge remains preserved. [[changelog-github-braintree-php]]

## PHP `6.40.0` Runtime Compatibility Boundary

`braintree_php@6.40.0` explicitly declares `SignatureService::$key` and `$digest`, and annotates `Error\Validation` with `#[\AllowDynamicProperties]` to avoid PHP 8.2+ dynamic-property deprecation notices. Signing still calls the configured digest and formats hash plus payload; validation's existing additional-key storage/conversion remains. No new cryptographic algorithm, webhook-verification scheme or payment API is demonstrated. The AchMandate change is a future-major review comment, not removal. [[source-github-braintree-php]]

The unchanged Composer requirement remains PHP `>=7.3.0`. The updated README lists tested branches 7.4/8.2/8.3/8.4/8.5, recommends latest-patch PHP 8.4 or 8.5, and reports minimum patched versions 8.2.35/8.3.36/8.4.27/8.5.12 in an upstream runtime security notice. These are distinct minimum/tested/recommended statements. The advisory is retained as Braintree's dated claim, not an independently verified PHP security assessment or a runtime patch supplied by installing this SDK. All earlier PHP sections remain historical evidence. [[changelog-github-braintree-php]]

## PHP `6.40.1` Integer IDs and Dispute Messages

In `6.38.0` through `6.40.0`, the customer lookup rejected integer `12345` before HTTP. In `braintree_php@6.40.1`, the shared helper converts integers to strings before applying the existing character check. The separate zero checks in the table above still apply. Dispute and evidence not-found messages now include integer IDs instead of leaving them blank. See [[source-github-braintree-php]] and [[changelog-github-braintree-php]].

## Ruby `4.41.0` Token and Security Boundary

Ruby `braintree@4.41.0` at f3d70148cb0a68e8a20160b9a8e4e01e7d79d1df adds preferred_payment_method_token to client_token.generate. It shallow-copies options before defaults/remapping and sends the selected token as payment_method_id; symbol-key input wins when both symbol/string forms exist. This supersedes the 4.40.0 gap above for this version only, not frontend saved-payment support, customer authorization or merchant eligibility. [[source-github-braintree-ruby]]

Path-ID validation expands across 15 gateway classes using the existing helper, which validates value.to_s against nonempty ASCII letters/digits/underscore/hyphen. Invalid affected path inputs raise ArgumentError before HTTP, unlike Node/PHP package-specific errors/type rules. Some previously lowercase-only transaction checks now allow uppercase/underscore/hyphen; this is not uniformly a narrower character set. Body identifiers are not universally checked; do not sanitize one identity into another. GET/DELETE now append query hashes through an existing helper that rejects nested hashes but does not URL-encode key/value pairs or merge existing query strings. This is not general query-injection protection.

ACH search gains same_day/standard constants and refund options explicitly allow surcharge_amount. These are request/search surfaces, not ACH enablement, refund success or settlement timing guarantees. Prior 4.40.0 runtime/3DS/webhook behavior remains historical evidence, not newly introduced by 4.41.0. [[changelog-github-braintree-ruby]]

## Ruby `4.42.0` Reversal and External Vault

Ruby `braintree@4.42.0` adds `Transaction.reverse`/`reverse!` and gateway equivalents. The SDK validates the transaction path ID, accepts only `api_request_key` in reversal options and posts to `/transactions/{id}/reverse`. The changelog describes automatic void or full refund; the server chooses, not a local SDK status inspection or fallback. No partial-refund amount is accepted by this method. The ordinary result and bang resource/`ValidationsFailed` conventions remain; gateway eligibility and request-key processing are not guaranteed by the client code. [[source-github-braintree-ruby]]

External-vault card create/update signatures gain `mastercard_transaction_link_id`; unchanged Customer signatures inherit that card surface. Transaction create/sale and the declared card-verification signature gain `previous_mastercard_transaction_link_id`. Verification create directly posts its parameters rather than invoking that signature validator, so this is not evidence of newly enforced verification allowlisting. Six new error constants cover reversal availability and Mastercard external-vault validation. Existing network IDs, response TLID readers and all 4.40.0/4.41.0 knowledge remain separate historical evidence. [[changelog-github-braintree-ruby]]

## Related

- [[source-braintree-docs-guides-disputes-evidence-requirements-node]] - 2026-12-26 · Unversioned Node.js dispute evidence guide for merchants with Control Panel dispute access, covering reason codes, evidence categories and required finalization before the reply-by date
- [[source-braintree-docs-reference-request-dispute-add-file-evidence-node]] - 2026-12-26 · Unversioned Braintree Node.js request reference for merchants with Control Panel dispute access to attach an `EVIDENCE_DOCUMENT` upload to an open dispute, including compelling evidence categories and file size limits
- [[source-braintree-docs-reference-request-report-transaction-level-fees-node]] - 2026-12-26 · Unversioned Braintree Node.js Transaction Level Fees report request reference covering the required disbursement date and default merchant account when `merchantAccountId` is omitted
- [[source-braintree-docs-reference-request-transaction-update-details-node]] - 2026-12-26 · Unversioned Braintree Node.js transaction update request reference covering the required `transactionId`, eligibility limited to `submitted_for_settlement`, dynamic descriptor enablement and PayPal invoice number uniqueness
- [[source-braintree-docs-reference-response-address-node]] - 2026-12-26 · Unversioned Braintree Node.js server-side Address response reference for Create, Find and Update, including the 50-address limit per Vault customer and the `phoneNumber` deprecation notice recommending `international_phone` where the response map is named `internationalPhone`
- [[source-braintree-docs-reference-response-document-upload-node]] - 2026-12-26 · Unversioned Braintree Node.js server-side Document Upload response reference for `Document Upload: Create`, including file deletion after the date in `expiresAt`
- [[source-braintree-docs-reference-response-paypal-account-node]] - 2026-12-26 · Unversioned Node.js PayPal Account response reference covering third-party payment details and when a declined PayPal transaction leaves `email` unpopulated for a payment method not previously vaulted
- [[source-braintree-docs-reference-general-proxy-servers-node]] - 2026-12-26 · Unversioned Braintree Node.js server SDK guide stating that proxy configuration is unavailable in the Node SDK
- [[source-braintree-docs-reference-general-validation-errors-overview-node]] - 2026-12-26 · Unversioned Braintree Node.js server SDK guide to validation error hierarchy, attribute and base errors, and zero-based add-on and discount error lookup by request order, with a Ruby link for error result objects
- [[source-braintree-docs-start-hello-server-node]] - 2026-12-26 · Unversioned Braintree Node.js server setup guide covering client token generation, nonce-based sales with client device data and sandbox testing before live processing

- [[source-braintree-docs-reference-response-customer-node]] - 2026-09-16 unversioned Braintree Node.js website `Customer` response-reference route whose captured body supplies only a policy-based results-limitation note and no operation, containing-object list or property schema; not exact-package behavior, current result visibility, successful retrieval or payment-outcome proof


- [[source-braintree-docs-reference-response-transaction-line-item-node]] - 2026-09-16 unversioned Braintree Node.js website response-reference route identifying `Transaction Line Item`; the captured stub provides no field schema, containing-response list, example or action that returns the object, and preserves a policy-based results-limitation notice, so it is not exact package/runtime behavior, a complete result contract or transaction-execution proof

- [[source-braintree-docs-reference-response-transaction-level-fee-report-row-node]] - 2026-09-16 unversioned Braintree Node.js website response-reference route identifying the `Transaction Level Fee Report Row`; the snapshot provides no returning or generation action and no field schema, and says the report is beta for US merchants and the API is subject to change, so it is not exact package/runtime behavior or report-generation, fee-assessment, settlement, funding or reconciliation evidence

- [[source-braintree-docs-reference-response-venmo-account-node]] - 2026-09-16 unversioned Braintree Node.js website Venmo Account response-reference route with a select-merchant limited-release warning and blank containing-response list; not exact-package, response-schema, current-availability, enablement or payment-execution proof

- [[source-braintree-docs-reference-response-google-pay-card-node]] - 2026-09-16 unversioned Braintree Node.js-routed response-reference stub that redirects Google Pay Card readers to `AndroidPayCard` and preserves the Ruby SDK 3.0.1-and-later exception; not exact Node package behavior, a request contract or payment-outcome evidence

- [[source-braintree-docs-reference-request-credit-card-verification-create-node]] - 2026-09-16 unversioned Braintree Node.js website request reference for standalone credit-card verification without Vault storage, preserving the raw-card-data PCI condition and damaged standard-verification-plus-vault fallback; not exact-package, sale, authorization, settlement, funding, compliance or execution proof

- [[source-braintree-docs-reference-response-settlement-batch-summary-node]] - unversioned Braintree Node.js website response reference showing callback and Promise access to Settlement Batch Summary records plus an example-only record structure; not exact package behavior, account eligibility, current support, response completeness, report-generation proof, settlement, funding or reconciliation evidence

- [[source-braintree-docs-reference-response-credit-card-verification-node]] - 2026-09-16 unversioned Braintree Node.js website Credit Card Verification response reference for product-ID meaning and supplemental network diagnostics whose processor response code remains authoritative; its captured object/request lists and product-ID inventory are blank, and it is response evidence rather than exact package, request, charge, environment, enablement or individual-status proof

- [[source-braintree-docs-reference-response-payment-method-node]] - 2026-09-16 unversioned Braintree Node.js website response reference for orienting generic Payment Method objects to type-specific response pages and inspecting the returned default flag and runtime class; not a package-qualified implementation contract

- [[source-braintree-docs-reference-general-association-filtering-node]] - 2026-09-16 unversioned Braintree Node.js-routed website reference for select-merchant limited-release association filters that omit configured customer associations while leaving empty arrays or nulls in the response; the snapshot does not establish an exact package/runtime, environment availability or measured latency gain

- [[source-braintree-docs-guides-package-tracking-server-side-node]] - 2026-09-16 unversioned Node.js website example for creating transaction line items, submitting package metadata through `gateway.transaction.packageTracking()` and later retrieving package tracker fields; preserves an unresolved submitting-for-settlement versus settled-state conflict and is not exact package/runtime, eligibility, fulfillment or payment-outcome proof


- [[source-braintree-docs-guides-amex-direct-industry-specific-node]] - 2026-09-16 unversioned Braintree website Node.js guide to optional Travel/Cruise or Lodging data on Amex Direct transactions, preserving the processor-connection and one-industry-type conditions plus field/example locators; not current eligibility, exact package/runtime behavior, interchange treatment or payment-execution proof

- [[source-braintree-docs-guides-customers-node]] - 2026-09-16 unversioned Braintree website Node.js guide to the customer object's Vault-organizing purpose and create, update, ID-lookup and destructive delete lifecycle, preserving validation and card-verification conditions, primary-guide payment-method deletion and the dedicated delete authority's additional cancellation of all associated recurring billing subscriptions; not exact package behavior, current account enablement, API-success or payment-outcome proof, and no cancellation timing, refund, proration or paid-term effect is established

- [[source-braintree-docs-guides-venmo-submit-for-partial-settlement-node]] - 2026-09-16 unversioned Braintree Venmo-routed Node.js website guide for parent/child `submitForPartialSettlement()` requests, cumulative amount limits, terminal-parent restrictions and child-refund boundaries, with damaged lifecycle fields and no current-eligibility or settlement/funding proof

- [[source-braintree-docs-reference-general-class-level-vs-instance-methods-node]] - 2026-09-16 unversioned Node-routed website page for the PHP, Python and Ruby SDKs' historical shared class-level configuration versus configurable gateway-instance distinction; it says Node already defaulted to instance methods and was unaffected, while all displayed construction and sale examples are Ruby, so it supplies no exact Node package, method, constructor, runtime or environment behavior

- [[source-braintree-docs-reference-general-countries-node]] - 2026-09-16 unversioned Braintree Node.js website reference for country-name, alpha-2, alpha-3 and numeric inputs in displayed transaction-billing examples and the separate BIN-derived issuance-country `Unknown` fallback; the captured country-list section is empty, and the page is not package-, environment-, merchant-coverage- or payment-outcome authority

- [[source-braintree-docs-guides-server-side-tokenization-node]] - 2026-09-16 unversioned Node-routed website guide to non-vaulted raw-card tokenization through the Server SDK's GraphQL client, preserving the missing query-definition block plus example, schema, package-version and environment boundaries; not payment-execution proof

- [[source-braintree-docs-reference-general-level-2-and-3-processing-required-fields-node]] - 2026-12-26 · Braintree Node.js Level 2 and 3 sale fields, Visa and Mastercard amount validation, and settlement overrides requiring internal approval

- [[source-braintree-docs-reference-response-payment-method-nonce-node]] - 2026-09-16 Braintree Node.js website Payment Method Nonce response-reference snapshot whose substantive content is a gateway-returned credit/debit product-ID inventory with generally one-to-three-character IDs and repeated `I` and `MHD` mappings, so it is not a one-code-to-one-product lookup; it does not document nonce creation, lookup, lifespan, consumption, field presence on a particular returned nonce, SDK implementation or payment execution

- [[source-braintree-docs-reference-general-lodging-data-node]] - 2026-09-16 unversioned Braintree website Node.js lodging-data reference for optional transaction industry data and displayed `gateway.transaction.sale()` examples, preserving US Visa/Mastercard and merchant-account qualification, possible-interchange-outcome, table-versus-Node naming, validation and damaged-prose boundaries; not package-qualified SDK behavior, current eligibility or payment-execution proof

- [[source-braintree-docs-reference-response-masterpass-card-node]] - 2026-09-16 unversioned Braintree Node.js website Masterpass Card response reference for a generic gateway-returned credit/debit product-ID table with repeated code mappings; the captured containing-object list is blank, the title does not establish current Masterpass availability or applicability of every listed product, and response data is not SDK implementation or payment-outcome proof

- [[source-braintree-docs-reference-general-airline-itinerary-data-node]] - 2026-09-16 unversioned Braintree website Node.js reference for passing airline-industry data when creating a sale or capturing, plus sale and AS1 partial-settlement request examples, preserving airline-merchant, geography, payment-method/network, field and PayPal settlement-submission qualifications; not package-qualified SDK behavior or execution proof

- [[source-braintree-docs-reference-response-visa-checkout-card-node]] - 2026-09-16 Braintree Node.js website response-reference variant titled `Visa Checkout Card`; the captured body provides a generic credit/debit product-ID table with duplicate code labels but no populated containing-response list or object-property table, and is not current Visa Checkout/SRC support, client-integration, package-qualified SDK behavior or payment-execution proof

- [[source-braintree-docs-reference-response-android-pay-card-node]] - 2026-09-16 Node.js website response reference for the legacy Android Pay Card representation of Google Pay cards and its product-ID lookup; returned data is not current capability, package-implementation or payment-lifecycle proof

- [[source-braintree-docs-reference-response-credit-card-node]] - 2026-09-16 Braintree Node.js website Credit Card response reference for policy-qualified gateway-returned credit/debit product ID codes and their product-name lookup; the captured containing-object list is blank, and returned metadata is not SDK implementation, eligibility, payment-execution, authorization, capture, settlement or funding proof
- [[source-braintree-graphql-guides-customers]] - 2026-09-16 unversioned website GraphQL customer-object guide for create, update, delete and lookup operations, preserving the custom-field prerequisite and consequential deletion boundaries; distinct from language-SDK implementations and the exact commit-qualified schema
- [[source-braintree-graphql-guides-migrating]] - 2026-09-16 unversioned Braintree website guide for staged migration from legacy server-SDK identifiers and concepts to GraphQL IDs, payment-method terminology and transaction/tokenization actions; distinct from package-qualified SDK behavior, the commit-qualified GraphQL schema, merchant eligibility and migration or payment-execution proof
- [[source-braintree-graphql-guides-transactions]] - 2026-09-16 unversioned website GraphQL transaction guide for immediate charge, separate authorization/capture, internally conflicted PayPal-versus-PayPal-and-Venmo partial-capture scope, state-qualified reversal/refund/void, failure payloads and transaction lookup; distinct from language-SDK implementations and the exact commit-qualified GraphQL schema
- [[source-braintree-articles-guides-refund-authorizations]] - collected article on refund-authorization purpose, US and selected-Australia availability, some-market fee qualification, API-request versus overall-outcome semantics, release-qualified future processor responses, SDK-dependent decline handling, force-capture exception, and sandbox test locators
- [[source-braintree-premium-fraud-management-tools-server-side-node]] - captured Node.js server-side route for passing client-collected device data into customer, payment-method and transaction requests, with verification, custom-field and risk-response locators; its generic skip statement is page-qualified and does not resolve the retained Chargeback Protection-tool bypass conflict
- [[source-braintree-transaction-response-node]] - Node.js Transaction response record covering distinct result, processor-authorization, settlement, gateway-rejection, risk-data, status-history and supplemental network-response routes
- [[source-braintree-credit-cards-submit-for-partial-settlement-node]] - captured Braintree Node.js credit-card guide for limited-release partial settlement against a parent authorization, consequential amount, payment-method, lifecycle, refund and void limits, and unresolved availability and refund-authority conflicts
- [[source-braintree-credit-cards-server-side-node]] - collected Node.js-routed website guide for server-side credit-card transaction creation and card verification; the captured body states no exact SDK package version and is not current-support or payment-execution proof

- [[source-braintree-auth-oauth-flow-node]] - closed-beta Braintree Auth Node.js route for exchanging a connected merchant's authorization code with platform client credentials, using the resulting merchant-scoped access token, refreshing credentials and separately revoking access
- [[source-braintree-transaction-lifecycle]] - provider-level transaction-status route distinguishing authorization holds, settlement submission, processor settling, settled merchant-account movement, and separate bank-account funding timing
- [[source-braintree-control-panel-managing-authorizations]] - gateway authorization-management routes for recommended Vault reuse, discouraged payment-method-timed reauthorization, and merchant/processor-qualified pre-settlement or settlement-time amount adjustments

- [[source-braintree-merchant-advice-codes]] - optional Mastercard decline advice in transaction responses, including do-not-retry, stop-recurring, later-retry and exact wait-duration codes with separate authorization-retry restrictions preserved

- [[source-braintree-avs-cvv-responses]] - AVS postal/street and CVV match, mismatch, not-verified, not-provided, unsupported or nonparticipating, not-applicable and skipped response categories, plus AVS system-error semantics and an unreconstructed response-object evidence gap

- [[source-braintree-settlement-responses]] - 4000-class capture-request responses separating `4000 Settled`, `4002 Settlement Pending` and settlement declines, including the distinct disallowed PayPal pending-payment decline

- [[source-braintree-server-sdk-migration-guide-node]] - historical Node Server SDK migration route from version 2.24.0 or below to major version 3, covering runtime targets, gateway initialization, expiring-card search results and exception changes without implying current support

- [[source-braintree-upgrade]] - historical routes from Server-to-Server, Transparent Redirect and Braintree.js integrations toward client SDK tokenization and server-side payment-method nonce handling, including the collected Vault-continuity statement without asserting current support

- [[source-braintree-server-sdk-deprecation-policy]] - server SDK lifecycle categories, deprecation and processing-risk guidance, two-year update recommendation, and per-SDK README route for version-specific status and dates

- [[source-braintree-best-practices-node]] - 2026-12-26 · Node.js best practices for response codes, SDK versions, timeout recovery, TLS and browser testing

- [[source-braintree-result-objects-node]] - Node.js result-wrapper success and target-object semantics, search collection return boundary, failure categories, and validation-only `errors` population

- [[source-braintree-authorization-responses]] - processor authorization approvals, decline and network-response classes, hard-versus-soft handling, retry restrictions, and the some-market merchant-fee qualification

- [[source-braintree-exceptions-node]] - Node.js callback and Promise exception handling, distinct credential, authorization, lookup, server, timeout and availability categories, and the warning that a custom SDK timeout does not establish gateway-operation failure or safe retry

- [[source-braintree-transactions-guide-node]] - Node.js transaction guide distinguishing sale authorization, settlement submission, pre-settlement void, refund, parameter-scoped validation errors, and account-qualified dispute retrieval

- [[source-braintree-recurring-billing-plans-node]] - Node.js recurring-billing guide for plan templates, new-subscription inheritance, add-on and discount control boundaries, and subscription-time overrides

- [[source-braintree-recurring-billing-manage-node]] - Node.js subscription-management guide covering status-qualified updates, proration and failed-charge behavior, past-due retries, version-qualified retry settlement, and transaction-based refunds

- [[source-braintree-recurring-billing-testing-go-live-node]] - Node.js recurring-billing testing and production-transition route covering isolated credentials and settings, server-side production configuration, the client-token boundary, and real-payment production-test warnings

- [[source-braintree-recurring-billing-create-node]] - Node.js recurring-billing guide for vaulted payment-method and plan prerequisites, plan inheritance, and immediate, future-date or trial-dependent initial transaction flow

- [[source-braintree-transaction-line-item-find-all-node]] - Node.js transaction-ID retrieval of a Transaction Line Item collection, with callback and Promise result variables, the preserved policy notice, and unreconstructed damaged explanatory prose

- [[source-braintree-transaction-cancel-release-node]] - Braintree Marketplace-specific Node.js cancellation of a previously requested escrow release while `escrow_status` is `release_pending`, explicitly distinct from refund evidence

- [[source-braintree-transaction-release-from-escrow-node]] - Braintree Marketplace-specific Node.js escrow release by transaction ID, with the `held` prerequisite, master/sub-merchant fund distribution, next-business-day timing, and empty-handler evidence boundary

- [[source-braintree-transaction-submit-for-partial-settlement-node]] - Node.js multiple partial settlement against one parent authorization, with separate child transactions and child-only refund restrictions, plus a preserved payment-method availability conflict and damaged lifecycle-status rendering

- [[source-braintree-transaction-hold-in-escrow-node]] - Braintree Marketplace-specific Node.js hold-in-escrow invocation by transaction ID, limited to `authorized` or `submitted_for_settlement` transactions and preserving the empty-handler result boundary

- [[source-braintree-transaction-clone-transaction-node]] - Node.js creation of a new transaction by copying all original attributes except amount, with required amount and settlement-submission option input plus Braintree's preferred Vault-reuse alternative

- [[source-braintree-transaction-adjust-authorization-node]] - Node.js adjustment of an `authorized` transaction's amount, with lower-amount partial-reversal attempts, higher-amount incremental-authorization attempts, and the some-market merchant-fee qualification

- [[source-braintree-transaction-search-node]] - Node.js transaction search through `gateway.transaction.search()`, with callback `response.each()` consumption, criteria routes, the preserved policy limitation, refund-versus-credit scope, and timezone-qualified date searches

- [[source-braintree-subscription-create-node]] - Node.js subscription creation using a vaulted payment-method token or conditional nonce, with 3DS-first-transaction, merchant-account currency, plan-modification and start-date qualifications routed to exact raw sections

- [[source-braintree-subscription-update-node]] - Node.js updates to an existing subscription, including add-on and discount add-update-remove scope, conditional 3DS-enriched nonce guidance for the next transaction, and the option that removes all existing add-ons and discounts

- [[source-braintree-settlement-batch-summary-generate-node]] - Node.js date-scoped settlement batch summary reporting with single-custom-field grouping examples and callback or Promise access to summary records

- [[source-braintree-merchant-account-create-node]] - Node.js merchant-account creation examples covering individual/business identity, bank-oriented funding, terms acceptance, master-merchant association, callback arguments and a Promise-resolved result value, without establishing universal onboarding eligibility

- [[source-braintree-merchant-account-find-node]] - Node.js single merchant-account lookup by ID through `gateway.merchantAccount.find()`, with callback arguments and separate response-object and not-found routes

- [[source-braintree-merchant-account-all-node]] - Node.js merchant-account collection retrieval through `gateway.merchantAccount.all()`, with callback `forEach` consumption and displayed `currencyIsoCode` access, without importing account-creation or update behavior

- [[source-braintree-merchant-account-update-node]] - Node.js merchant-account update example using an account identifier, an individual first-name change and a `result.success` callback check, with a separate not-found route and no inferred wider update effects

- [[source-braintree-merchant-account-create-for-currency-node]] - Braintree Node.js currency-specific merchant-account creation for Braintree Auth merchants, with callback and Promise result handling plus unsupported-currency validation routes

- [[source-braintree-document-upload-create-node]] - Node.js document-upload creation with an `EvidenceDocument` kind and file-stream example, preserving the displayed result-variable mismatch and no inference that upload creation submits dispute evidence

- [[source-braintree-credit-card-verification-search-node]] - Node.js credit-card-verification search by verification, customer, card, payment-method, billing-address or creation-time criteria, with callback iteration, qualified timezone behavior and a preserved policy-based result-limitation notice

- [[source-braintree-search-results-node]] - Node.js search-result consumption through version-qualified no-callback object-mode streams or callback-provided `each` iteration, with lazy-fetch race behavior, maximum-count guidance and transaction-versus-other-search caps

- [[source-braintree-customer-search-node]] - Node.js customer search through `gateway.customer.search()`, with callback `response.each()` consumption, raw routes for filter examples and operator restrictions, the preserved results-limitation notice, and the unavailable all-customers Node call

- [[source-braintree-search-fields-node]] - Node.js search-field categories and operators, including the 255-character text limit and distinct non-time versus time-range boundary semantics

- [[source-braintree-address-find-node]] - Node.js lookup of one address by customer ID plus address ID, with `err`/`address` callback evidence, separate response-object navigation, and a shared customer-or-address not-found route

- [[source-braintree-payment-method-revoke-node]] - limited-release Node.js revocation of a payment-method grant, deleting the granted version from the receiving merchant's Vault without importing the separate payment-method deletion cascade

- [[source-braintree-payment-method-update-node]] - Node.js stored-payment-method updates by token, including shared or replacement billing-address behavior, PayPal/default-method restrictions, card verification with the AVS-update transaction/CVV rejection condition, and nonce-association and precedence rules

- [[source-braintree-payment-method-grant-node]] - limited-release Node.js Grant API route for giving another Braintree merchant controlled access to one customer payment method through a recipient access token and returned nonce

- [[source-braintree-subscription-retry-charge-node]] - Node.js manual retry of a past-due subscription charge, with the explicit example amount, displayed success access, and separate transaction-settlement submission route

- [[source-braintree-subscription-search-node]] - Node.js subscription search through `gateway.subscription.search()`, with callback and stream result consumption, qualified filter-example routes, the preserved results-limitation policy notice, and no reconstructed SDK version from the damaged rendering

- [[source-braintree-payment-method-create-node]] - Node.js existing-customer payment-method creation with required customer ID and nonce, default and billing-address behavior, payment-type limits on duplicate rejection, card-verification and Premium Fraud Management Tools guidance, and nonce-versus-raw-card precedence

- [[source-braintree-discount-all-node]] - Node.js `gateway.discount.all()` collection retrieval in callback form, with returned items accessed through `result.discounts`; the page does not establish discount creation or application behavior, and its recurring-billing See Also route is Ruby documentation

- [[source-braintree-add-on-all-node]] - Node.js `gateway.addOn.all()` collection retrieval in callback and Promise forms, with returned items accessed through `result.addOns`; linked response and recurring-billing references are Ruby routes, and the page does not establish add-on creation or application behavior

- [[source-braintree-plan-create-node]] - Node.js `gateway.plan.create()` reference with the merchant recurring-billing enablement prerequisite, required-input examples, and two add-on/discount creation routes; it does not establish subscription creation or effects on existing subscriptions

- [[source-braintree-plan-find-node]] - Node.js single-plan ID lookup through `gateway.plan.find()` in callback and Promise forms, with the missing-plan error route and no inferred result fields

- [[source-braintree-plan-update-node]] - Node.js plan updates by ID, including the destructive modification-token omission warning, add-on/discount add-update-remove routes, qualified override details, and the trial-period billing-day effect, without establishing propagation to existing subscriptions

- [[source-braintree-credit-card-delete-node]] - Node.js token-based credit-card deletion through `gateway.creditCard.delete()`, with an error-only callback and Braintree's qualified PCI SAQ D warning plus recommended payment-method alternative

- [[source-braintree-credit-card-find-node]] - Node.js token-based credit-card lookup through `gateway.creditCard.find()`, with callback arguments and Braintree's qualified PCI SAQ D warning plus recommended payment-method alternative

- [[source-braintree-credit-card-expiring-between-node]] - Node.js credit-card date-range retrieval through `gateway.creditCard.expiringBetween()`, with callback and incomplete stream examples plus unspecified boundary and timezone semantics

- [[source-braintree-credit-card-update-node]] - Node.js stored-credit-card update by token, with the qualified PCI SAQ D advisory, conditional card-verification scope, callback example, and nonce-versus-raw-card recommendation and precedence

- [[source-braintree-credit-card-create-node]] - Node.js `creditCard.create()` reference with a raw-card callback example, the qualified PCI SAQ D advisory and payment-method recommendation, and nonce-versus-raw-card precedence guidance

- [[source-braintree-plan-all-node]] - Node.js retrieval of the Plan-object collection through `gateway.plan.all()` in callback and Promise forms, without plan-creation, subscription-behavior, or enablement claims

- [[source-braintree-address-delete-node]] - Node.js customer-address deletion by customer ID plus address ID, including removal of that address from billing or shipping references on Vault payment methods and the not-found error route

- [[source-braintree-address-create-node]] - Node.js Vault address creation with required customer association, gateway-generated customer-scoped address IDs, the 50-address-per-customer limit, callback example, and not-found error route

- [[source-braintree-address-update-node]] - Node.js customer-scoped Vault address update using customer and address IDs, callback `err`/`result` handling, alternative customer/payment-method update routes, and the missing-address or missing-customer error route

- [[source-braintree-subscription-find-node]] - Node.js single-subscription ID lookup through callback or Promise, with preserved incomplete-prose and results-limitation boundaries plus the missing-subscription error route

- [[source-braintree-subscription-cancel-node]] - Node.js subscription cancellation by ID, including its stated credit-card billing effect, callback and Promise forms, missing-subscription error route, and edit/reactivation limit

- [[source-braintree-customer-update-node]] - Node.js customer updates with unchanged omitted attributes, existing-credit-card versus new-payment-method behavior, billing-address update semantics, default-payment-method selection, verification qualifications, and a retained missing non-card update route

- [[source-braintree-transaction-find-node]] - Node.js transaction-ID lookup through callback or Promise, preserved results-limitation policy notice, missing-transaction error route, and Braintree Marketplace-specific escrow-status example

- [[source-braintree-customer-find-node]] - Node.js single-customer lookup by customer ID, with an explicit evidence gap because the collected Node code block contains no usable invocation example

- [[source-braintree-customer-delete-node]] - Node.js customer deletion by customer ID, with cascading deletion of all associated payment methods and cancellation of all associated recurring billing subscriptions

- [[source-braintree-customer-create-node]] - Node.js customer creation alone or with payment-method and billing-address variants, optional case-insensitive merchant customer IDs, validation and card-verification qualifications, Control Panel-configured custom fields, and retained collected-document gaps

- [[source-braintree-payment-method-find-node]] - Node.js stored payment-method token lookup, preserved results-limitation policy notice, separate PayPal-account callback and Promise examples, and the PayPal-account not-found route

- [[source-braintree-payment-method-nonce-create-node]] - Node.js server-side payment-method nonce creation from a payment-method token, with Braintree's guidance that merchants should only create these nonces server-side for 3D Secure or Checkout with PayPal, plus the missing-payment-method error route

- [[source-braintree-payment-method-delete-node]] - Node.js token-based payment-method deletion, with immediate cancellation of every associated subscription and forfeiture of already-paid remaining days

- [[source-braintree-payment-method-nonce-find-node]] - Node.js non-consuming nonce lookup, returned 3D Secure information, server-side pre-transaction risk-check scope, and missing-nonce error route

- [[source-braintree-transaction-void-node]] - Node.js `transaction.void()` reference for `authorized` and `submitted for settlement` transactions, the cross-document warning that only certain PayPal `settlement pending` transactions are eligible (identified elsewhere as multiple partial settlements), and the if-possible authorization-reversal effect

- [[source-braintree-client-token-generate-node]] - Node.js `clientToken.generate()` reference, including response-token extraction and the customer-ID variant for returning-customer Drop-in saved-payment presentation

- [[source-braintree-transaction-submit-for-settlement-node]] - Node.js `transaction.submitForSettlement()` reference for explicit settlement submission, settlement-amount changes, select-merchant and processor authorization adjustments, and approval-gated Level 2/3 or shipping data at submission

- [[source-braintree-payment-method-nonces]] - Braintree SDK nonce and GraphQL single-use payment-method naming, client/server use routes, and the one-use plus three-hour unused-token lifespan

- [[source-braintree-transaction-refund-node]] - Node.js `transaction.refund()` reference for eligible transaction states, omitted-amount behavior, partial and escrow limits, and processor-decline versus settlement-failure routes

- [[source-braintree-transaction-sale-node]] - current Node.js `transaction.sale()` request guide for payment-source selection, immediate settlement submission, conditional vault storage, risk/fraud supporting-data prerequisites, merchant-account routing, descriptor constraints, and Marketplace escrow

- [[source-braintree-get-started]] - provider guide to the client-token initialization, client-side payment-method nonce, front-end-to-server nonce handoff, and server-side transaction-creation sequence

- [[source-github-braintree-node]] - Node.js server SDK implementation evidence
- [[changelog-github-braintree-node]] - Node.js package release ledger
- [[source-github-braintree-php]] - PHP server SDK implementation evidence
- [[changelog-github-braintree-php]] - PHP package release ledger
- [[source-github-braintree-ruby]] - Ruby server SDK implementation evidence
- [[changelog-github-braintree-ruby]] - Ruby package release ledger
- [[braintree-web-sdk]] - browser tokenization and nonce handoff
- [[braintree-android-sdk]] - native Android nonce handoff
- [[braintree-ios-sdk]] - native iOS nonce handoff
- [[paypal-braintree-integration]] - PayPal client approval and Braintree processing boundary
