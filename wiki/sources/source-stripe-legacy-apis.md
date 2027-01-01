---
title: "Stripe Legacy APIs"
type: source
date_ingested: 2026-04-20
date_updated: 2026-12-29
canonical_url: "https://docs.stripe.com/payments/charges-api"
original_format: webpage
raw_files:
  - "stripe-js-deprecated-confirm-setup-intent-element-2026-12-29.md"
  - "stripe-payments-payment-intents-migration-charges-2026-12-29.md"
  - "stripe-payments-payment-intents-migration-2026-12-29.md"
  - "stripe-js-deprecated-confirm-setup-intent-element-2026-11-07.md"
  - "stripe-invoicing-automatic-reconciliation-2026-11-07.md"
  - "stripe-connect-cloning-customers-across-accounts-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-03-25-remove-legacy-stripejs-methods-2026-11-07.md"
  - "stripe-api-tokens-2026-11-07.md"
  - "stripe-api-tokens-create-card-2026-11-07.md"
  - "stripe-api-sources-attach-2026-11-07.md"
  - "stripe-api-sources-create-2026-11-07.md"
  - "stripe-api-sources-detach-2026-11-07.md"
  - "stripe-api-sources-object-2026-11-07.md"
  - "stripe-api-sources-retrieve-2026-11-07.md"
  - "stripe-api-sources-update-2026-11-07.md"
  - "stripe-api-customer-bank-accounts-list-2026-11-07.md"
  - "stripe-api-customer-bank-accounts-update-2026-11-07.md"
  - "stripe-api-cards-2026-11-07.md"
  - "stripe-api-cards-create-2026-11-07.md"
  - "stripe-api-cards-delete-2026-11-07.md"
  - "stripe-api-cards-list-2026-11-07.md"
  - "stripe-api-charges-2026-11-07.md"
  - "stripe-api-charges-capture-2026-11-07.md"
  - "stripe-api-charges-create-2026-11-07.md"
  - "stripe-api-charges-update-2026-11-07.md"
  - "stripe-sources-2026-11-07.md"
  - "stripe-payments-payment-methods-transitioning-2026-11-07.md"
  - "stripe-payments-older-apis-2026-11-07.md"
  - "stripe-payments-payment-intents-migration-2026-11-07.md"
  - "stripe-payments-payment-intents-migration-charges-2026-11-07.md"
  - "stripe-payments-charges-api-2026-11-07.md"
  - "stripe-older-apis-2025.md"
  - "stripe-charges-api-legacy-2025.md"
  - "stripe-payment-intents-migration-2025.md"
  - "stripe-sources-api-2025.md"
  - "stripe-sources-to-payment-methods-migration-2025.md"
  - "stripe-charges-vs-payment-intents-2025.md"
  - "stripe-upgrade-integration-2025.md"
tags: [stripe, legacy, charges-api, sources-api, payment-intents, migration]
---

## December 29, 2026 · Confirm a Setup Intent with an Element

Starting in Stripe.js `dahlia`, calling the deprecated `stripe.confirmSetupIntent` with an Element throws an error. Browser integrations that handle next actions themselves should migrate to `stripe.confirmCardSetup` with `{handleActions: false}` as the third argument.

The historical overload took the SetupIntent client secret, an Element and optional data such as `payment_method_data.billing_details` when the customer submitted a save-payment-method form. The integration handled any next actions. The retained `stripe.handleCardSetup` cross-reference describes the historical alternative and does not establish Dahlia compatibility. The legacy form guidance recommends preventing resubmission and showing a waiting indicator, then displaying any error, restoring the form and hiding the indicator (lines 7–30).

On November 7, 2026, line 9 said Stripe had no plans to remove `confirmSetupIntent` support. On December 29, 2026, line 9 replaces that assurance with an explicit warning that calls throw starting in Stripe.js `dahlia`. Both dates retain deprecation and the third-argument `confirmCardSetup` opt-out for integrations handling next actions themselves. Line 13 changes the `stripe.handleCardSetup` link from `#stripe_handle_card_payment` to `#stripe_handle_card_setup_element` without changing the visible advice. The edit clarifies the version boundary and does not establish a December rollout.

Evidence — [[raw/stripe-js-deprecated-confirm-setup-intent-element-2026-12-29|Confirm a Setup Intent with an Element, December 29]] · December 29, 2026, lines 5–13 cover the Element overload, Dahlia error and migration. Lines 15–17 cover form recovery and lines 19–30 describe the inputs.

## December 29, 2026 · Charges versus Payment Intents APIs

Stripe expands the documented card brand values for code that reads `Charge` objects during migration from Charges to Payment Intents. The legacy and newer brand lists differ, so readers should avoid mapping values by position.

For incremental migration of multiple payment flows, Stripe recommends updating `Charge` readers first. `charge.payment_method_details` and `charge.billing_details` are available across API versions for Charges created through either API. Read the method ID separately from `charge.payment_method` (lines 31–46 and 54–61).

Stripe deprecates creating card payments through Charges and plans to remove support without specifying a date. New integrations cannot create payments through Charges. Use Checkout or Payment Intents. Charges lacks support for businesses in India, bank-requested card authentication and Strong Customer Authentication (lines 13–29).

On November 7, 2026, both brand rows listed seven values for each legacy field and seven for the common field (lines 51 and 67). On December 29, 2026, `charge.source.brand` and `charge.source.card.brand` add `Cartes Bancaires`, `Eftpos Australia`, `Girocard` and `Unknown`. The common `charge.payment_method_details.card.brand` list adds `cartes_bancaires`, `eftpos_au`, `link` and `unknown` (lines 51 and 67). Neither row establishes a mapping from `Girocard` to `link`. The edit expands the documented response vocabulary without establishing a rollout date or changing the payment creation restrictions or migration sequence (both dates, lines 21–35).

Evidence — [[raw/stripe-payments-payment-intents-migration-charges-2026-12-29|Charges versus Payment Intents APIs, December 29]] · December 29, 2026 lines 9–29 cover API selection and deprecation. Lines 31–35 cover migration order and field availability. Cards and bank accounts line 51 and Sources line 67 give the two brand comparisons.

## December 29, 2026 · Migrate to the Payment Intents API

Existing card integrations can migrate incrementally from Charges to Payment Intents. In the web Elements flow, the server creates a `PaymentIntent` and the browser calls `confirmCardPayment` to initiate the charge, eliminating the separate server-side Charge creation step.

- Stripe recommends upgrading the API version and directs SDK users to upgrade their library. Before `2019-02-11`, read `requires_payment_method` as `requires_source` and `requires_action` as `requires_source_action`. Update Charge readers where applicable (lines 11–28).
- With automatic confirmation, fulfill on the server after `payment_intent.succeeded`. In the historical Payment Request Button flow, pass the token ID to `confirmCardPayment` and invoke the callback when its promise resolves. The callback alone does not establish payment success (lines 60–90 and 94–158). Stripe.js supports the Payment Request Button Element through Dahlia. Starting with Endive, `elements.create('paymentRequestButton')` throws an error. See [[#Integration Upgrade Map]].
- To save during checkout, supply the Customer ID and `setup_future_usage`. Choose `on_session` for customer-present use only or `off_session` for off-session or mixed use. Saving follows confirmation and any required customer actions. The new example omits the Customer ID, so it does not demonstrate automatic attachment. The guide also describes a separate attachment step (lines 187–207).
- To save without charging, create a `SetupIntent` on the server and pass its client secret to `confirmCardSetup` on the client. After successful setup, send the PaymentMethod ID to the server for attachment through the Payment Methods API where needed (lines 242–263).
- For later payments, explicitly select the Customer and saved instrument and flag off-session use when applicable. The earlier migration chapter records the legacy ID restrictions and the separate default-source fallback when `confirm=true` and `payment_method` is omitted. List saved methods through the Payment Methods API because new PaymentMethods are absent from `customer.sources` (lines 265–273).

On November 7, 2026, the guide already described server-side Intent creation, client confirmation, webhook fulfillment and no-charge setup in prose (lines 43–63, 82–104, 133–155 and 159–169). December 29, 2026 adds before-and-after cURL examples for Elements, the historical Payment Request Button flow and checkout saving. They show where to create the `PaymentIntent` and which legacy `/v1/charges` request disappears. The outside-checkout example contrasts a previous flow requiring no server code at that step with `POST /v1/setup_intents` (lines 43–78, 109–146, 187–226 and 244–255). The checkout example shows `setup_future_usage=off_session` without a Customer ID. Both dates retain the Customer ID condition for automatic saving (November line 133 and December lines 187–201). The `2019-02-11` link now points to the status changelog, with the same two renames (both dates, lines 23–26). These edits illustrate existing instructions and establish no new API requirement or rollout.

Evidence — [[raw/stripe-payments-payment-intents-migration-2026-12-29|Migrate to the Payment Intents API, December 29]] · December 29, 2026 lines 11–28 cover migration and versions, 30–172 cover one-time web flows, 174–273 cover saving and reuse, and 275–286 cover sandbox authentication tests.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

[[stripe]] reference for legacy Charges, Tokens and Sources and migration to Payment Intents, Setup Intents and Payment Methods. The gateway is the dedicated Charges guide. The separately captured guides below have their own dates and scopes.

## Key Takeaways

The [Older APIs overview](https://docs.stripe.com/payments/older-apis) captured 2026-04-20 and 2026-11-07 gives the same general guidance. It says Stripe stopped updating documentation for some replaced APIs, recommends the current Intent and Payment Methods APIs, and groups them as broader in payment-method coverage with SCA readiness, Terminal and future development. The comparison lists cards and ACH for the Charges, Tokens and Sources group. These are group-level comparisons. The separate April Charges comparison describes a broader historical Charges route for cards and all methods available through Sources.

- **Charges.** Both Older APIs captures say unsupported Charges can still be used pending upgrade. The April Charges comparison also says Charges was not being deprecated. The dedicated Charges guide and [Charges versus Payment Intents comparison](https://docs.stripe.com/payments/payment-intents/migration/charges), both captured 2026-11-07, deprecate **using Charges to create card payments**, state a plan to remove that support and bar new integrations from creating payments through Charges. New integrations are directed to Checkout or Payment Intents. The creation notice gives no removal date or general shutdown for Charge retrieval and refunds.
- **Sources for local methods.** Both Older APIs captures describe deprecated acceptance through Sources, a planned shutoff, required migration and more details by email. Local-payment-method availability through current APIs is a separate question.
- **Sources for cards and legacy Cards.** Both Older APIs captures describe Sources card acceptance as deprecated with no then-current shutoff plan. The separate [November transition guide](https://docs.stripe.com/payments/payment-methods/transitioning) instead plans to stop Sources card acceptance and legacy Cards support, requires migration for Sources card payments and says Stripe will send email. The dedicated [November Sources guide](https://docs.stripe.com/sources) broadly requires existing Sources users to migrate and bars new integrations from using Sources. The [detailed November card migration](https://docs.stripe.com/payments/payment-methods/migrate-from-legacy-cards-sources) separately covers ending creation of Card or Source objects, including creation through Tokens, and their use for payments. These notices leave specific timing, email delivery and account enforcement unverified.
- **Legacy ACH.** Both Older APIs captures describe older ACH as usable by existing users pending upgrade. The dedicated [November ACH with Charges guide](https://docs.stripe.com/ach-deprecated) blocks new legacy onboarding, directs new integrations to current ACH Direct Debit and recommends Payment Intents migration for existing integrations. The separate November card Charges guide does not cover ACH.

### November 2026 Tokens API overview

The [November 7 Tokens reference](https://docs.stripe.com/api/tokens) describes tokenization of sensitive card or bank-account details and personally identifiable information. The resulting token represents the information and goes to the server for use. Stripe recommends client-side tokenization through its supported payment integrations so sensitive card data does not touch the integrator’s server. For direct API tokenization, the integrator is responsible for applicable PCI requirements and protecting the secret key. The overview discusses both key types, with operation-specific key restrictions in the individual references (Tokens raw lines 37–41).

The reference says tokens cannot be stored or used more than once. It directs readers to Customer or External Account objects for later use of card or bank details. It lists six `POST /v1/tokens` variants for bank accounts, cards, CVC updates, persons, PII, and Connect accounts, and `GET /v1/tokens/{id}` to retrieve a token. See [[stripe-api-tokens]] for the dated operation routes. The separate legacy payment migration notices above describe the scope for legacy Card and Source creation (Tokens raw lines 7–41).

- [[raw/stripe-api-tokens-object-2026-11-07]] — Token Object schema, including single-use status and nullable card, bank account, and client fields.

- [[raw/stripe-api-tokens-retrieve-2026-11-07]] — Tokens Retrieve endpoint.

- [[source-stripe-api-tokens-create-cvc-update]] — Create a single-use CVC Update Token through the documented manual-confirmation route.

- [[source-stripe-api-tokens-create-account]] — Create an Account Token with the documented key and environment scope.

- [[source-stripe-legacy-apis#November 2026 legacy Connect customer cloning with Tokens]] — Dated legacy Connect shared-customer cloning and direct-charge scope.

#### November 2026 legacy Connect customer cloning with Tokens

The [November 7, 2026 Connect guide](https://docs.stripe.com/connect/cloning-customers-across-accounts) documents a deprecated way for multiple connected accounts to make direct charges using payment information saved on the platform. The guide warns that support might end without notice and sends existing integrations to [Share payment methods across multiple accounts for direct charges](https://docs.stripe.com/connect/direct-charges-multiple-accounts.md#clone-and-create-direct-charges). The legacy cloning procedure is unnecessary for charges on the platform itself (raw lines 5–27). See [[source-stripe-connect-charges#Direct and indirect charges]] for the separate charge-type guide.

The historical flow stores the original Customer and payment data with the platform's keys. For a direct charge, the platform creates a new token with `POST /v1/tokens`, naming the connected account in `Stripe-Account` and passing the platform Customer ID. The guide also describes supplying a stored card or bank account ID to choose a specific instrument instead of the default. It illustrates using the token as `source` when creating a separate Customer on the connected account. Charges on that Customer do not appear on the original platform Customer (raw lines 27–59 and 61–66).

The guide routes Sources integrations to Source creation and Payment Methods integrations to PaymentMethod cloning instead of the token step. It tells Payment Methods users to pass `payment_method` in place of `source`. The final historical example shows a connected-scoped PaymentIntent creation request with the Customer and instrument IDs returned by Customer creation. It supplies no confirmation, payment outcome or present compatibility evidence for the illustrated legacy Card identifier (raw lines 38–40 and 55–78). See [[#Sources → Payment Methods Migration]] for separately dated migration guidance.

- [[source-stripe-connect-charges#November 2026 Connect direct-charge PaymentMethod cloning]] — The separate November guide describes PaymentMethod cloning for connected-account direct charges.

### November 2026 Create a Card Token API

The [November 7 Card Token reference](https://docs.stripe.com/api/tokens/create_card) documents `POST /v1/tokens` for a single-use token representing a credit card’s details in the v1 API. The reference describes one use through Charge creation or Customer attachment. It requires access to raw card data APIs and points most integrations to Stripe's recommended payment integrations. The separate legacy payment migration notices above still apply within their stated scope (Card Token raw lines 5–9).

If a Customer is supplied, `card` must be the ID of a Card belonging to that Customer. Without a Customer, `card` is a card-details dictionary. The reference returns the created token or raises an error. The `2026-10-28.endive` example illustrates an unused non-live token and unchecked CVC. It shows no charge or verification result (Card Token raw lines 13–60 and 62–69).

- [[raw/stripe-changelog-2011-09-15-cards-validate-differently-creating-tokens-2026-11-07]] — 2011-09-15 historical Stripe API change. Cards validate differently when creating tokens.

## Card-payment flow in the dedicated Charges guide

 | Step | Charges API (legacy) | Payment Intents API |
 | --- | --- | --- |
 | 1 | Collect payment info via Elements | Create PaymentIntent server-side |
 | 2 | Tokenize via Stripe.js → token | Send client_secret to client |
 | 3 | Send token to server | Collect payment info via Elements |
 | 4 | Create Charge server-side | Handle 3DS client-side via Stripe.js |
 | 5 | Fulfill on success | Fulfill via webhook on success |

Charges API does **not** support: SCA, India businesses, bank-requested card authentication. In the legacy flow, browser Elements data is tokenized by Stripe.js; the token goes to the merchant server for Charge creation, and fulfillment follows **successful payment**, not mere token or Charge request creation. PaymentIntents are created server-side, the client receives a client secret and handles 3DS with Stripe.js/mobile SDK, and the dedicated guide directs fulfillment from success webhooks. These are actor and outcome boundaries, not executable authorization for a new Charges integration.

For the operation-level legacy card payment request and capture setting, see the November 7, 2026 Create a Charge API section below.

- [[raw/stripe-changelog-2013-07-05-customers-include-cards-sublist-default-card-field-2026-11-07]] — 2013-07-05 historical Stripe API change. Customers now include a cards sublist and default_card field.

- [[raw/stripe-changelog-2015-02-18-charges-have-source-field-accepts-source-card-2026-11-07]] — 2015-02-18 historical Stripe API note. Charges now have a source field that accepts a source or card.

## Other Details (Charges API)

- **Refunds**: the April Node example uses `stripe.refunds.create({ charge: id, amount?: cents })`; November shows equivalent server-side secret-key curl to `POST /v1/refunds` with a Charge ID and optional integer `amount` in the currency's minor unit. A refund request example is not evidence of successful refund.
- **Apple Pay (legacy)**: `PKPayment → createToken → Charge` (new path uses PaymentIntent)
- **Dynamic statement descriptor**: 22 char limit; dynamic portion appended with `*` separator; Stripe allots 10 chars each side; use Dashboard "shortened descriptor" (2–10 chars) to give more room to dynamic portion
- **Metadata**: supported; use with Radar rules; do not store PII or card details in metadata or Charge `description`. For PaymentIntents, read/update `metadata` and `description` on the **PaymentIntent**: the corresponding Charge fields are not guaranteed to stay consistent. A Charge metadata value is not a substitute for PaymentIntent state.
- **Declines**: inspect the failed-payment API error and, where provided, its Charge ID to retrieve `outcome`; `charge.failed` webhooks signal unsuccessful charges. Do not infer success from tokenization or an attempted request.

**Example surface:** November changes the refunds, descriptor and metadata illustrations from April Node SDK snippets to curl with a secret key; it does not say the SDK is deprecated. The Apple Pay legacy example still converts a `PKPayment` through `createTokenWithPayment` into a Token and then a server Charge. That example does not override the new-integration bar.

- [[raw/stripe-changelog-2019-02-19-changes-statement-descriptor-behaviors-charges-2026-11-07]] — 2019-02-19 archived Stripe API reference. Charge statement descriptor composition.

### Charges API create and capture deprecation

The [November 7, 2026 Charges API overview](https://docs.stripe.com/api/charges) calls a Charge a single attempt to move money into a Stripe account. It says PaymentIntent confirmation is the most common way to create a Charge and that Account Debits can also create one. It specifically deprecates standalone Charges Create and Capture, says Stripe will delete them soon, and directs affected integrations to a different payment flow. The reference gives no removal date (raw lines 7–31 and 56). See [[source-stripe-payment-intents#Asynchronous capture|Payment Intents asynchronous capture]] for that separate flow.

The Charges overview distinguishes `charge.captured` for capture of a previously uncaptured Charge from `charge.expired` when an uncaptured Charge expires. `charge.refunded` includes partial refunds. For details on a refund, the overview directs listeners to `refund.created`. `charge.updated` covers description or metadata updates and asynchronous capture. See raw lines 33–54 for the full event list.

### Capture a legacy Charge API

The [November 7, 2026 Capture a Charge reference](https://docs.stripe.com/api/charges/capture) deprecates this method and announces removal without giving a date. It directs affected integrations to a different flow such as Payment Intents. The example request uses `POST /v1/charges/{id}/capture` with a required Charge ID. The optional `amount` cannot exceed the original amount. A successful call returns the Charge with `captured: true`. The reference documents errors for refunded, expired or already captured charges and invalid capture amounts (raw lines 5–7, 16–22, 143–149 and 180–182).

The secret-key cURL example uses `2026-10-28.endive` and shows a test-mode Charge. Its sample setup creates a Charge without explicitly setting `capture=false`, so the shown setup does not establish an uncaptured starting Charge (raw lines 9–22, 50–63). See raw lines 151–178 for the other optional fields and [[source-stripe-auth-and-capture#Authorize and capture|Authorize and capture]] for the separate PaymentIntent flow.

### Create a legacy Charge API

The [November 7, 2026 Create a Charge reference](https://docs.stripe.com/api/charges/create) documents `POST /v1/charges`, deprecates the method, and directs existing integrations using it to a different flow such as Payment Intents. It announces removal without a date. The secret-key cURL example uses a test token and API version `2026-10-28.endive`. The pictured test-mode Charge has `captured: true` and `paid: true` (raw lines 5–18, 46–69).

This legacy endpoint defaults `capture` to `true`. Setting it to `false` requests an authorization or preauthorization for later capture. The reference gives seven days as the default uncaptured-charge expiry. Cards, bank accounts and attached Sources require the associated Customer ID as well as the `source` ID. Taking an application fee requires an OAuth key or the `Stripe-Account` header (raw lines 108–125, 147–148). The endpoint documents returning a Charge on success or raising an error, with invalid or expired cards and insufficient available balance among common causes (raw lines 168–170). See [[source-stripe-auth-and-capture#Authorize and capture|Authorize and capture]] for the separate PaymentIntent flow.

### Update a Charge API

The [November 7, 2026 Update a Charge reference](https://docs.stripe.com/api/charges/update) documents `POST /v1/charges/{id}` with a required Charge ID. It changes supplied parameters and leaves omitted parameters in place. A successful update returns a Charge, and invalid update parameters raise an error (raw lines 5–7, 16–23, 125–129 and 149–151).

- Set `customer` only if the Charge has no associated Customer. Supply `transfer_group` only if it has not been set (raw lines 127–129 and 146–147).
- Changing the Charge's `receipt_email` sends a new receipt to the updated address, per the endpoint reference. See [[source-stripe-email-receipts#Shared: Receipts Pull from Charge|Email receipts]] for the related receipt flow (raw lines 140–141).
- The reference accepts `fraud_details.user_report` of `fraudulent` or `safe` as fraud feedback. See [[source-stripe-radar-lists#Card fraud feedback|Radar card fraud feedback]] for the separate blocklist consequences of reporting a Charge as fraudulent (raw lines 134–135).

The secret-key cURL example uses API version `2026-10-28.endive` and illustrates a metadata change on a test-mode Charge. See raw lines 9–23 and 62–65 for the example and 137–138 for metadata clearing.

## Charges vs Payment Intents: Historical comparison

The use-case table comes from the 2026-04-20 Charges versus Payment Intents comparison. It describes an existing simpler cards use case for merchants with mainly US or Canadian customers, lists both APIs on Web, iOS and Android, and describes legacy Charges as supporting cards and all methods on Sources. The 2026-11-07 capture of that comparison replaces the table with the card-creation deprecation and new-integration bar, names India businesses, bank-requested authentication and SCA as unsupported on Charges, and describes hosted, embedded and Elements-backed Checkout. The historical table supplies no new-integration permission.

 |  | Charges API | Payment Intents API |
 | --- | --- | --- |
 | Use case | Simple card acceptance for mainly US/Canada customers | Multiple methods and cards requiring authentication |
 | SCA ready | No | Yes |
 | Terminal (in-person) | No | Yes |
 | New features | No | Yes (only here) |

**Charge object read migration.** Both comparison captures advise updating existing Charge readers before incrementally changing payment creation flows. The guide says the two top-level fields `charge.payment_method_details` and `charge.billing_details` are available across API versions for Charges created through either API. The method identifier is the separate `charge.payment_method` field. Availability of those top-level fields establishes neither nested schema parity across versions nor non-null data on a particular Charge.

 | Old card/bank-account shape | Old Sources shape | Common Charge read |
 | --- | --- | --- |
 | `charge.source` | `charge.source` | `charge.payment_method_details` |
 | `charge.source.id` | `charge.source.id`, or `charge.source.three_d_secure.card` for a 3DS Source | `charge.payment_method` |
 | `charge.source.name` | `charge.source.owner.name` | `charge.billing_details.name` |
 | `charge.source.address_zip` | `charge.source.owner.address.postal_code` | `charge.billing_details.address.postal_code` |
 | `charge.source.brand: "MasterCard"` | `charge.source.card.brand: "MasterCard"` | `charge.payment_method_details.card.brand: "mastercard"` |
 | `charge.source.tokenization_method: "android_pay"` | `charge.source.card.tokenization_method: "android_pay"` | `charge.payment_method_details.card.wallet.type: "google_pay"` |

**Historical 3DS row.** Both comparisons place `charge.source.object == 'source' && charge.source.type == 'three_d_secure'` beside `charge.payment_method_details.card.three_d_secure.succeeded`. The former tests the legacy object shape and type. The latter is a historical boolean. The separate [3DS Charge changelog](https://docs.stripe.com/changelog/2020-08-27/updates-3d-scure-charge-object) says `succeeded` and `authenticated` were removed in favor of `result`, and links Charge and SetupAttempt REST definitions for API version `2024-06-20`. See [[source-stripe-3d-secure-authentication-flow]] for the November enum evidence. The Source type check does not establish authentication or equate to `three_d_secure.result=authenticated`. The enum reports authentication outcome. Payment authorization, capture, success and settlement are separate.

- [[raw/stripe-changelog-2019-02-11-renames-save-source-to-customer-save-payment-method-2026-11-07]] — 2019-02-11 archived Stripe API reference. PaymentIntent payment-method saving fields.

## Sources → Payment Methods Migration

**Key conceptual shift**: `Source` is stateful (has `status`); `PaymentMethod` is stateless — the PaymentIntent owns the state.

The [transition guide](https://docs.stripe.com/payments/payment-methods/transitioning) covered local methods in the April 20, 2026 capture and centers on cards in the November 7, 2026 capture. Both show the routes below. The November method table covers deprecated legacy cards and ACH Direct Debit supported through legacy Tokens, with Sources unsupported for ACH Debit. It calls the table non-comprehensive and continues to direct other Sources integrations to migrate to Payment Methods. See April lines 8–32 and 73–96 and November lines 9–33 and 76–87.

**Transition paths** (complexity order):

 | Path | Complexity | Server | Client |
 | --- | --- | --- | --- |
 | Stripe Checkout | Low | Create CheckoutSession | Not needed |
 | Payment Element | Medium | Create PaymentIntent | Render Payment Element with client_secret |
 | Own form | High | Create PaymentIntent | Custom form + JS SDK |

**Key details:**

- The 2026-04-20 local-payment-method transition says incomplete customer authorization after 48 hours moves the PaymentIntent from `requires_action` to `requires_payment_method` and permits another confirmation attempt. The 2026-11-07 card-oriented transition lists `succeeded`, `requires_payment_method` and `requires_action`, with possible 3DS for incomplete authorization. It requires server retrieval or server webhook verification and omits the 48-hour example. A browser return alone does not verify status.
- **Webhooks.** The mapping has no replacement for `source.chargeable`, `source.failed` or `source.canceled`. Both `charge.succeeded` and `charge.failed` are still sent, and `charge.dispute.created` stays in both mappings. The PaymentIntent mapping uses `payment_intent.succeeded` and `payment_intent.payment_failed`. The Checkout comparison names `payment_intent.succeeded` for payment success, and the Checkout event mapping names `checkout.session.completed` for Session completion. A completed Session can have a pending payment. The customer can retry payment within the same Session until expiry, when `checkout.session.expired` is sent. Verify the paid outcome server-side. See April lines 26–32 and 60–71, November lines 27–33 and 63–74, and [[stripe-checkout#Key Webhooks|Checkout webhook handling]].
- **Reusable local Sources.** The April local-method guide says saved Alipay, Bacs Direct Debit and SEPA Direct Debit Sources do not migrate automatically. It describes converting them with the Dashboard data migration tool. The November transition overview omits this compatibility section.
- **Saved legacy cards**. The 2026-04-20 transition describes a compatible saved Card as a Payment Methods view of the same object and shows its ID in `payment_method` with the matching Customer. The separate November detailed card migration says unmigrated Card/Source IDs can no longer be passed in `payment_method`, and describes the transitional PaymentIntent `source` parameter, explicitly undocumented, plus `customer` if attached. Its tool for migrating existing Cards to PaymentMethods is private preview. The November transition overview also omits the April saved-card compatibility section and points to the distinct detailed card guide.
- **Charge IDs, refunds and errors.** The transition guide describes retaining Charge references and also recommends recording the PaymentIntent ID. Both captures accept either a PaymentIntent ID or the Charge ID from `latest_charge` for a refund request. April presents the Charge ID first, and November presents the PaymentIntent ID first. Both allow either identifier. Verify refund status separately. Inspect PaymentIntent errors at creation and after customer authorization. The codes can differ from corresponding Sources errors. See April lines 34–58 and November lines 35–61.

- [[source-stripe-api-cards-object#December 2024 Acacia Card and Source redisplay controls]] — 2024-12-18.acacia reference. Card and Source allow_redisplay and qualified PaymentMethod Update linkage.

### Legacy Cards API expiry event

The [November 7, 2026 Cards API overview](https://docs.stripe.com/api/cards) says `customer.source.expiring` occurs when a card or source will expire at the end of the month. It applies to legacy integrations using Card or Source objects. Stripe says the event does not occur with the PaymentMethod API. The Cards API overview marks the API deprecated and directs readers to PaymentMethods (raw lines 46–54). See raw lines 7–27 for linked operations and 29–50 for the separate external-account and other customer-source events.

### Create a legacy card and choose the default

The deprecated [November 7, 2026 Create a Card API](https://docs.stripe.com/api/cards/create) requires a Customer or Recipient owner and directs users to PaymentMethods. If the owner has no default card, the new Card becomes the default. An existing default stays in place. To change a Customer's default explicitly, the reference points to Customer Update with a new `default_source` (raw lines 5–11).

The Customer-only example sets up a Customer, then submits the test token `tok_visa` to `/v1/customers/{CUSTOMER_ID}/sources` using API version `2026-10-28.endive`. It illustrates a returned Card. The parameters require the owner ID and a `source` token or card-details dictionary (raw lines 13–27 and 61–72). See the separate PaymentIntent migration section below for the conditional `customer.default_source` fallback.

### Delete a legacy card and update the default

The [November 7, 2026 Delete a Card API reference](https://docs.stripe.com/api/cards/delete) gives separate Customer and Recipient rules for deleting a legacy Card (raw lines 5–11).

- **Customer.** Deleting the default Card makes the most recently added remaining source the default. Deleting the last source sets `default_source` to `null`.
- **Recipient.** Deleting the default card makes the most recently added remaining card the default. Deleting the last card sets `default_card` to `null`.

Stripe suggests considering a guard against removing all saved cards for Customers on paid subscriptions so a default card remains for the next invoice-payment attempt. This is integration advice. The Customer example uses `DELETE /v1/customers/{customer_id}/sources/{id}` with API version `2026-10-28.endive`. It requires the Customer and Card IDs and illustrates the returned `DeletedCard` with `deleted: true` (raw lines 13–45).

## Integration Upgrade Map

 | Legacy | Recommended | Key benefit |
 | --- | --- | --- |
 | Card Element | Payment Element | 100+ payment methods; dynamic presentment by location/currency |
 | Legacy Checkout | Checkout or Payment Links | Adaptive Pricing, Dynamic payment methods, embed or redirect |
 | Payment Request Button | Express Checkout Element | Apple Pay + Amazon Pay + Google Pay + Link + PayPal simultaneously |
 | Manual payment methods | Dynamic payment methods | Dashboard-managed; Stripe selects eligible methods per transaction |

The 2026-11-07 [Payment Request Button page](https://docs.stripe.com/stripe-js/elements/payment-request-button) marks the Element deprecated and directs readers to Express Checkout Element and its migration guide. The [2026-09-30 Endive changelog](https://docs.stripe.com/changelog/endive/2026-09-30/deprecate-payment-request-button) says Stripe.js through Dahlia supports the Element and that `elements.create('paymentRequestButton')` throws starting with Endive, including React `PaymentRequestButtonElement` integrations. The change concerns the Element. See [[stripe-express-checkout-element#Migrating from Payment Request Button Element|Express Checkout Element migration]].

## Related Pages

- [[stripe]] — Stripe company page (API Deprecations table)
- [[source-stripe-payment-intents]] — current Payment Intents API
- [[stripe-payment-intents]] and [[stripe-payment-methods]] — payment and instrument contexts
- [[stripe-ach-direct-debit]] — current ACH Direct Debit and migration routes

- [[source-stripe-api-cards-object]] — Card object and payout-specific field distinctions.

## Sources API Concepts

The dedicated Sources captures describe the historical stateful `Source` workflow. On April 20, 2026, Stripe planned to remove local-method support and required migration of those methods to the Payment Methods API. It recommended migrating Sources card use and said it then had no card-removal plan. On November 7, 2026, the dedicated guide described the page as superseded by the transition guide and Payment Methods API reference. It broadly planned to remove Sources support, required existing Sources users to migrate to Payment Intents and Payment Methods, and said new integrations cannot use Sources. It directed new integrations to [payment method integration options](https://docs.stripe.com/payments/payment-methods/integration-options.md).

> [!note] November 7, 2026 card-support notices
> The Older APIs overview still said it did not then plan to turn off Sources card support. The card-oriented transition guide planned to stop Sources card support and support for legacy Cards and required existing Sources card users to migrate. The dedicated Sources notice applies to the Sources API broadly. These captures leave the shutdown date, account-level enforcement and actual delivery of migration emails unresolved.

Four characteristics classify the legacy payment methods documented for Sources.

 | Characteristic | Values | Notes |
 | --- | --- | --- |
 | Pull vs Push | Merchant debit after customer consent, or customer sends funds | Cards illustrate pull. iDEAL, Sofort and ACH Credit Transfers illustrate push. |
 | Flow | none / redirect / code verification / receiver | Depending on the method, a Source can require no additional action (the card example excludes 3D Secure), customer approval after a redirect, a verification code submitted by the merchant, or customer funding of the receiver account. |
 | Usage | `single_use` / `reusable` | Charge a single-use Source directly once, after which it is `consumed`. A reusable Source must be attached to a Customer for repeated use. Charging it directly consumes it. |
 | Confirmation | synchronous / asynchronous | A synchronous Charge immediately reports `succeeded` or `failed`. An asynchronous Charge starts `pending`. Stripe sends a status-change webhook, which the integration must be able to receive to confirm success or failure. |

**Chargeable and Receiver flows.** The historical guides describe a Charge request after the Source becomes chargeable to complete the payment. Their general passage says that an uncharged Source is canceled and the authenticated payment refunded automatically. The Receiver passage separately says that if received funds have not been fully charged, Stripe charges them on the merchant’s behalf and credits the merchant’s balance after 60 days. The two passages describe their respective scopes.

**Historical method table.** The Sources table lists deprecated local methods in the Sources context, including Alipay, Bancontact, giropay, iDEAL, Przelewy24, WeChat Pay, Sofort and Multibanco. Both captures have malformed table alignment and link the ACH debit authentication and microdeposit entries to ACH with Charges. The separate November transition matrix explicitly lists ACH Direct Debit as supported on Tokens and unsupported on Sources. ACH Credit Transfers are the distinct push example. See [[stripe-ach-direct-debit]] for the current ACH Direct Debit route.

- [[raw/stripe-api-sources-2026-11-07]] — Legacy Sources family, state events and receiver refund locators. See the separately dated migration guidance.

- [[#March 2026 Dahlia Stripe.js legacy method removals]] — Dated removal of the Stripe.js `createSource` and `retrieveSource` helpers.

- [[raw/stripe-changelog-2018-07-27-subscriptions-no-longer-support-modifying-source-2026-11-07]] — 2018-07-27 archived Stripe API reference. Subscription payment source update restrictions.

- [[source-stripe-legacy-apis#March 2026 Dahlia Stripe.js legacy method removals]] — 2026-03-25.dahlia Stripe.js release. Dated Stripe.js methods removed and client or API migration routes.

- [[source-stripe-legacy-apis#November 2026 deprecated Sources invoice reconciliation]] — Historical ACH Credit Transfer Sources invoice reconciliation and current guide handoff.

- [[raw/stripe-js-deprecated-sources-2026-11-07]] — November 2026 raw reference — Sources.

- [[raw/stripe-js-payment-request-events-on-source-2026-11-07]] — November 2026 raw reference — Source event.

### November 2026 deprecated Sources invoice reconciliation

The [November 7, 2026 capture](https://docs.stripe.com/invoicing/automatic-reconciliation) expressly deprecates the Sources integration for ACH Credit Transfers. It directs existing integrations to [the Payment Methods transition](https://docs.stripe.com/payments/payment-methods/transitioning.md) and [the Sources-based ACH Credit Transfer migration guide](https://docs.stripe.com/payments/customer-balance/migrating-from-sources.md). Use [[source-stripe-customer-balance-reconciliation#Automatic reconciliation|Customer cash-balance reconciliation]] for the separate PaymentMethods integration (reconciliation raw lines 5–16).

In the historical flow, an eligible invoice can create and attach a reusable `ach_credit_transfer` Source with a customer-specific US virtual payment address for USD ACH credits or domestic wires. Stripe matches an invoice number in the transfer memo first, then the oldest exact-amount invoice, then payable invoices starting with the oldest. Fulfilling an invoice emits `invoice.paid`. Inspect the Customer's Sources and receiver for the funds. The guide separately shows marking an outside payment as paid out of band (reconciliation raw lines 33–48 and 98–104).

The guide says unmatched funds can remain on the Source. In the documented overpayment case it applies the invoice amount and leaves the excess on the receiver. A configured underpayment margin can credit the difference. Where funds are sufficient, the existing flow can claim them from the invoice with **Charge customer** or the Pay API specifying the Source. ACH credit transfer and check refunds require the customer to supply a return account. A refund starts pending, can succeed or fail, and `refund.failed` requires returning the funds outside Stripe (reconciliation raw lines 106–126).

The sandbox simulation encodes an amount in the Source owner's email. Invoice association requires an invoice frozen from editing, described here as one hour after webhook delivery or when the invoice email is sent. The example instructs retrieval by Source ID and then shows a Customer Sources list-shaped fixture with its own IDs and receiver amounts. That fixture illustrates the guide's matching paid-invoice scenario and leaves the single-Source response shape unverified (reconciliation raw lines 128–195).

### November 2026 Attach a Source API

The [November 7 Attach reference](https://docs.stripe.com/api/sources/attach) documents `POST /v1/customers/{id}/sources`. Supply the Customer ID and the ID of an existing Source in `chargeable` or `pending` status. The API returns the attached Source and accepts an optional metadata map (raw lines 5–25 and 74–85). Pending Sources can be attached under this reference. The older Charge workflow above waits for a chargeable Source.

The `2026-10-28.endive` secret-key example first creates a Customer and ACH Credit Transfer Source. Its test response shows a reusable receiver Source with a Customer and `status=chargeable`, with funds received and zero charged. Attachment does not establish a charge or a change to the Customer's default source (raw lines 9–25 and 29–72). See [[#November 2026 Source Object]] for the legacy object and [[source-stripe-payment-methods#Attach a PaymentMethod API]] for the separate current operation.

### November 2026 Create a Source API

The [November 7 Create reference](https://docs.stripe.com/api/sources/create) documents `POST /v1/sources` in the legacy Sources API. `type` is required unless both `customer` and `original_source` are supplied. If the original instrument is a non-Source object such as a Card, supply its Customer. A supplied `token` overrides matching Source parameters (raw lines 5–18, 76–77 and 95–117). See [Cloning card Sources](https://docs.stripe.com/sources/connect.md#cloning-card-sources) for the separate route.

The `amount` is required for a `single_use` Source and unsupported for the receiver type, where the amount may be determined when funds land. Stripe generally infers `flow` unless a type supports multiple flows. `receiver` parameters apply only to receiver flow, `redirect` parameters are required for redirect flow, and `source_order` is required before charging a transactional credit Source. An incompatible `usage` returns an error (raw lines 70–87 and 101–127).

The `2026-10-28.endive` secret-key request shows ACH Credit Transfer. Its non-live response is `pending`, `reusable` and `receiver`, with no funds received or charged in the illustration (raw lines 9–66). See [[#Sources API Concepts]] for the dated migration and new-integration boundary.

### November 2026 Detach a Source API

The [November 7 Detach reference](https://docs.stripe.com/api/sources/detach) documents `DELETE /v1/customers/{customer_id}/sources/{id}`. Supply both the Customer and Source IDs. The endpoint detaches the Source, changes its status to `consumed` so it can no longer create a charge, and returns the detached object (raw lines 5–7, 18–24 and 73–80). This operation belongs to the legacy Sources flow.

The `2026-10-28.endive` secret-key example lists Customer and ACH Credit Transfer Source creation without an attachment step. Its test-mode response shows `consumed` while still displaying a `customer` ID and `usage=reusable`. The fixture leaves the post-detach association representation unresolved. The reference supplies no repeat-call or reattachment contract (raw lines 9–24, 28–71 and 73–80). See [[#November 2026 Source Object]] for Source states.

### November 2026 Source Object

The [November 7 Source object reference](https://docs.stripe.com/api/sources/object) describes the legacy `source` object. Only a `chargeable` Source can create a Charge. The other statuses are `canceled`, `consumed`, `failed` and `pending`. The separate [[#November 2026 Attach a Source API|Attach API]] accepts `pending` or `chargeable` Sources. Transactional-credit Sources require `source_order` before charging (Object raw lines 111–118, Attach raw line 7).

`single_use` Sources require `amount` in the currency's smallest unit and `currency`. An incompatible `usage` returns an error. The object provides `client_secret` for retrieval with a publishable key and describes `customer` as the ID associated with attachment. Authentication details are scoped to the applicable `code_verification`, `receiver` or `redirect` flow. See raw lines 63–73 for the Source's own nullable `allow_redisplay` field and `unspecified` default, and lines 120–138 for the type-specific attributes (Object raw lines 75–94, 102–109 and 140–141).

The non-live ACH Credit Transfer fixture shows `pending`, `reusable` and `receiver` with zero received, charged or returned. The object reference leaves live availability and migration timing to the separate dated Sources notices (Object raw lines 9–53).

- [[source-stripe-legacy-apis#November 2026 Detach a Source API]] — The object says `customer` is absent if a Source has not been attached (object raw line 91). The non-live Detach response still shows a Customer ID with `consumed`, leaving its post-detach meaning unresolved (Detach raw lines 66–69).

- [[raw/stripe-changelog-2017-08-15-sources-specify-no-authentication-redirect-required-2026-11-07]] — 2017-08-15 historical Stripe API note. Sources can now specify that an authentication redirect isn't required.

- [[raw/stripe-changelog-2018-02-06-sources-provide-recommended-use-3d-secure-2026-11-07]] — 2018-02-06 archived Stripe API reference. Legacy Source card 3DS advisory enum, including issuer recommendation.

### November 2026 Retrieve a Source API

The [November 7 Retrieve reference](https://docs.stripe.com/api/sources/retrieve) documents `GET /v1/sources/{id}` for the current data of a previously created legacy Source. Use the required Source ID from creation. A valid identifier returns a Source, and a publishable-key retrieval also requires the Source's `client_secret` (raw lines 5–7, 18–22 and 72–82). See [[source-stripe-api-authentication]] for general API authentication and [[#November 2026 Source Object]] for Source fields.

The `2026-10-28.endive` example creates an ACH Credit Transfer Source and retrieves it with a secret-key placeholder. Its test response shows a `pending`, `reusable` receiver Source and zero funds received, charged or returned. The reference leaves invalid-ID and authentication error details unspecified (raw lines 9–22, 26–70 and 72–82). The Sources migration and new-integration notices above govern the legacy context.

### November 2026 Update a Source API

The [November 7 Update reference](https://docs.stripe.com/api/sources/update) documents `POST /v1/sources/{id}` for a legacy Source. The ID is required. The endpoint applies supplied parameters and leaves omitted parameters unchanged. It takes `metadata` and `owner`, and permits type-specific changes for selected methods. Success returns the Source. Invalid update parameters raise an error (raw lines 5–9, 18–25 and 77–99).

The schema also lists `amount`, `mandate` and `source_order`. The order records items and shipping and is required before charging transactional credit Sources such as the listed Klarna example. Empty metadata values clear a key or the full map, depending on which field is empty (raw lines 82–95).

The `2026-10-28.endive` secret-key request changes only metadata on an ACH Credit Transfer Source. Its test-mode fixture shows `pending` and `reusable`, with no amount charged. See [[#Sources API Concepts]] for the dated migration and new-integration scope and [[#November 2026 Source Object]] for the separate lifecycle fields (raw lines 11–25 and 29–75).

## Migration Guide (Charges → Payment Intents)

The [migration guide](https://docs.stripe.com/payments/payment-intents/migration) captured 2026-04-20 and 2026-11-07 describes parallel adoption while transitioning an existing cards/Charges integration. It recommends upgrading the API version and client SDK, updating Charge reads where applicable, migrating the payment flow and saved-card handling, and validating authentication in a sandbox. Before API version 2019-02-11, `requires_source` and `requires_source_action` correspond to `requires_payment_method` and `requires_action`. The iOS and Android links route to separate guides. The November quickstart link is for Checkout Sessions with Payment Element and its own confirmation flow. Parallel adoption guidance does not extend to new Charges payment creation.

- **One-time Elements card payment.** The server creates the PaymentIntent and passes its client secret. Stripe.js `confirmCardPayment` initiates the Charge. For automatic confirmation, fulfill server-side after `payment_intent.succeeded`. Legacy Checkout can migrate to Checkout or Elements. The Stripe.js v2 route first moves collection to Elements.
- **Historical Payment Request Button.** The two migration captures pass the token event's ID into `confirmCardPayment` and invoke the completion callback after its promise resolves. Use the server success webhook to establish paid fulfillment. This Element path is version-limited by the through-Dahlia and Endive warning above. The version notice does not remove lower-level Payment Request or `confirmCardPayment`.
- **Save in the payment flow.** Supply the Customer identity and `setup_future_usage` on the PaymentIntent. Use `on_session` for reuse only with the customer present or `off_session` for reuse outside or in both contexts. Both migration captures describe attachment after confirmation and any required actions, then include a separate attach instruction. The November create and confirm references clarify automatic attachment with the qualifying customer and setup, and separate attachment after completion where no Customer was given. The create reference distinguishes `customer` and `customer_account`.
- **Save without charging.** Create a SetupIntent server-side and confirm using its client secret and `confirmCardSetup` instead of `createToken` or `createSource`. Customer action may be required. On successful setup use `setupIntent.payment_method`. A supplied Customer or Account identity attaches the method on success per the November SetupIntent create reference. Where separate attachment is needed, use the Payment Methods API. Bare attachment without either setup flow does not optimize the instrument for future use. Successful setup does not establish a paid transaction. See [[source-stripe-payment-methods#Attach a PaymentMethod API]] for the dated Attach endpoint and the intent-based setup recommendation.
- **Charge later and list saved methods.** The migration guide asks for the Customer and selected saved Card, Source or PaymentMethod ID, with the legacy parameter qualification above and an off-session flag when applicable. The [November PaymentIntent create reference](https://docs.stripe.com/api/payment_intents/create#create_payment_intent-payment_method) documents a migration fallback specifically when `confirm=true` and `payment_method` is omitted: it attaches `customer.default_source`. Provide the chosen instrument explicitly. List via the Payment Methods API, since new PaymentMethods are not duplicated in `customer.sources`.
- **Sandbox fixtures.** The test cases cover authentication on setup or first use (`4000002500003155`), always required (`4000002760003184`), authentication followed by `insufficient_funds` (`4000008260003178`), and optional 3DS2 unless sandbox Radar requests it (`4000000000003055`). These are simulated outcomes.

### March 2026 Dahlia Stripe.js legacy method removals

The March 25, 2026 Dahlia hosted Stripe.js changelog removes seven browser methods and says calling one throws an error. It gives these migration routes.

| Removed browser method | Replacement and example input |
| --- | --- |
| `handleCardPayment` | `confirmCardPayment`. Move the positional `cardElement` argument after `clientSecret` into `payment_method.card`. |
| `confirmPaymentIntent` | `confirmCardPayment`. The example keeps the `payment_method.card` object shape. |
| `handleFpxPayment` | `confirmFpxPayment`. The example keeps the `payment_method.fpx` object shape. |
| `handleCardSetup` | `confirmCardSetup`. Move the positional `cardElement` after `clientSecret` into `payment_method.card`. |
| `confirmSetupIntent` | `confirmCardSetup`. The example keeps the `payment_method.card` object shape. |
| `createSource`, `retrieveSource` | Migrate to the Payment Methods API. See [[#Sources API Concepts\|Sources API Concepts]] and [[#Sources → Payment Methods Migration\|Sources transition routes]]. |

The note leaves the exact thrown error and hosted build selection unspecified. Its evidence covers the named Stripe.js methods. See [[source-github-stripe-js#Client Surface and Migration|Stripe.js package client surface and migration]] for separately pinned package evidence, the Sources API section above for dated REST notices, and [[stripe-index#Stripe API changelog navigation|API changelog navigation]] for release lookup.

- [[source-stripe-js-appendix-payment-response]] — November 2026 Stripe guide — The PaymentResponse object.

- [[raw/stripe-js-deprecated-confirm-payment-intent-2026-11-07]] — November 2026 raw reference — Confirm a Payment Intent.

- [[raw/stripe-js-deprecated-confirm-payment-intent-element-2026-11-07]] — November 2026 raw reference — Confirm a Payment Intent with an Element.

- [[raw/stripe-js-deprecated-confirm-setup-intent-2026-11-07]] — November 2026 raw reference — Confirm a Setup Intent.

- [[raw/stripe-js-deprecated-handle-card-payment-2026-11-07]] — November 2026 raw reference — Handle card payment.

- [[raw/stripe-js-deprecated-handle-card-payment-element-2026-11-07]] — November 2026 raw reference — Handle card payment with an Element.

- [[raw/stripe-js-deprecated-handle-card-setup-2026-11-07]] — November 2026 raw reference — Handle card setup.

- [[raw/stripe-js-deprecated-handle-card-setup-element-2026-11-07]] — November 2026 raw reference — Handle card setup with an Element.

- [[raw/stripe-js-deprecated-handle-fpx-payment-2026-11-07]] — November 2026 raw reference — Handle an FPX payment.

- [[raw/stripe-js-deprecated-sources-create-source-2026-11-07]] — November 2026 raw reference — Create a Source.

- [[raw/stripe-js-deprecated-sources-create-source-data-2026-11-07]] — November 2026 raw reference — Create source.

- [[raw/stripe-js-deprecated-sources-retrieve-source-2026-11-07]] — November 2026 raw reference — Retrieve a Source.

#### November 2026 archive of the legacy SetupIntent Element overload

The archived positional overload `stripe.confirmSetupIntent(clientSecret: string, element: Element, data?: object)` used an Element plus optional payment method data, including billing details, to confirm a SetupIntent from a save-payment-method form. The integration handled next actions. The archived migration text directs integrations that retain that responsibility to `confirmCardSetup` with `{handleActions: false}` as the **third** argument (2026-11-07 overload raw lines 5–13 and 19–30). The historical UI notes call for preventing resubmission while waiting and restoring the form when showing an error (raw lines 15–17).

The overload page carries the old assurance that removal was unplanned. The March 25, 2026 Dahlia changelog above names `confirmSetupIntent` as removed and says calling it throws. Its migration table covers the separate object-form example. See [[stripe-setup-intents#Lifecycle and confirmation|SetupIntent lifecycle]] and the [[source-stripe-api-setup-intents-confirm#Credentials, method and next actions|separate REST Confirm contract]], where server `use_stripe_sdk` has its own scope.

### List a Customer's legacy cards

The [November 7, 2026 List Cards API](https://docs.stripe.com/api/cards/list) returns legacy Card objects stored on a Customer through `GET /v1/customers/{CUSTOMER_ID}/cards`. The reference says the Customer object shows its 10 most recent **sources** and points to the paginated Cards endpoint to find additional **cards**. See raw lines 5–15 and 56–69 for the preview boundary and pagination parameters. The secret-key cURL example uses API version `2026-10-28.endive` (raw lines 9–54). Use the Payment Methods API route above for listing PaymentMethods.

- [[source-stripe-legacy-apis#List a Customer's legacy bank accounts]] — See the documented Customer sources visibility discrepancy.

### List a Customer's legacy bank accounts

The separate [2026-11-07 List Bank Accounts API reference](https://docs.stripe.com/api/customer_bank_accounts/list) documents `GET /v1/customers/{CUSTOMER_ID}/bank_accounts` for a Customer's stored bank accounts. Its `2026-10-28.endive` fixture uses `limit=3` and shows a list envelope with one bank account and `has_more: false`. `limit` accepts 1–100 and defaults to 10. `starting_after` navigates to the next page and `ending_before` to the previous one (List API lines 7–44, 46–59).

> [!warning] Customer source visibility
> The List Bank Accounts reference says the Customer shows its 10 most recent **sources** by default (List API line 7). The same-date [[raw/stripe-api-customers-object-2026-11-07|Customer object reference]] says its `sources` field is omitted by default and can be requested with `expand` (Customer object lines 130–131). The captures leave bare Customer-response inclusion unresolved. The explicit List route and its pagination are documented separately.

Use the Payment Methods API route above for modern PaymentMethods and [[source-stripe-ach-deprecated#Customer Bank Accounts API overview]] for the separate Connected Account external-account context.

### Update a Customer's legacy bank account

The separate [2026-11-07 Update Bank Account API reference](https://docs.stripe.com/api/customer_bank_accounts/update) uses `POST /v1/customers/{CUSTOMER_ID}/sources/{BANK_ACCOUNT_ID}` with both IDs required. The bank account must belong to the Customer. Edit `account_holder_name`, `account_holder_type` (`individual` or `company`), or `metadata`. The reference says other bank-account details are immutable. It returns the Bank Account object (Update API lines 5–7, 16–23, 48–66).

The `2026-10-28.endive` request illustrates changing `metadata[order_id]` and returning a bank account with `status: new`. The prerequisite fixture creates only the Customer. The request assumes an existing bank account ID and does not illustrate attachment or verification (Update API lines 9–46). See [[source-stripe-ach-deprecated#Customer Bank Accounts API overview]] for the endpoint family and separate Connected Account scope, and the migration routes above for PaymentMethods.

## Companion evidence locators

- November Sources transition lines 5–17, 27–49 and 51–85 cover planned card-route changes, server verification, refunds, events and method mapping. November detailed card migration lines 15–21, 39–64 and 474–484 cover legacy object creation, transitional card IDs and the private-preview migration tool.
- November PaymentIntent create lines 432–444, 647–650 and 672–685 and confirm lines 639–654 cover attachment and the conditional default-source fallback. SetupIntent create lines 378–386, confirm lines 5–11 and PaymentMethod attach lines 5–11 cover the no-charge setup and attach boundaries.
- The November Charges comparison lines 31–68 retain the Charge read table. The 3DS changelog lines 7–21 and November authentication guide lines 73–80 and 499–505 define the separate authentication result.

## Raw Sources

- [[raw/stripe-js-deprecated-confirm-setup-intent-element-2026-12-29|December 29, 2026 · Confirm a Setup Intent with an Element]]

- [[raw/stripe-payments-payment-intents-migration-charges-2026-12-29|December 29, 2026 · Charges versus Payment Intents APIs]]

- [[raw/stripe-payments-payment-intents-migration-2026-12-29|December 29, 2026 · Migrate to the Payment Intents API]]

- [[raw/stripe-js-deprecated-confirm-setup-intent-element-2026-11-07|Legacy SetupIntent browser Element overload (2026-11-07)]]
- [[raw/stripe-invoicing-automatic-reconciliation-2026-11-07|Deprecated Sources invoice reconciliation, captured 2026-11-07]]
- [[raw/stripe-connect-cloning-customers-across-accounts-2026-11-07|Connect legacy customer cloning with Tokens, captured 2026-11-07]]
- [[raw/stripe-changelog-dahlia-2026-03-25-remove-legacy-stripejs-methods-2026-11-07|March 2026 Dahlia Stripe.js legacy method removals changelog]]
- [[raw/stripe-api-tokens-2026-11-07|Tokens API family, captured 2026-11-07]]
- [[raw/stripe-api-tokens-create-card-2026-11-07|Create a Card Token API, captured 2026-11-07]]
- [[raw/stripe-api-sources-attach-2026-11-07|Attach a Source API, captured 2026-11-07]]
- [[raw/stripe-api-sources-create-2026-11-07|Create a Source API, captured 2026-11-07]]
- [[raw/stripe-api-sources-detach-2026-11-07|Detach a Source API, captured 2026-11-07]]
- [[raw/stripe-api-sources-object-2026-11-07|Source object API, captured 2026-11-07]]
- [[raw/stripe-api-sources-retrieve-2026-11-07|Retrieve a Source API, captured 2026-11-07]]
- [[raw/stripe-api-sources-update-2026-11-07|Update a Source API, captured 2026-11-07]]
- [[raw/stripe-api-customer-bank-accounts-list-2026-11-07|2026-11-07 List a Customer’s bank accounts API reference]]
- [[raw/stripe-api-customer-bank-accounts-update-2026-11-07|2026-11-07 Update a Customer’s bank account API reference]]
- [[raw/stripe-api-cards-2026-11-07|Legacy Cards API overview, 2026-11-07]]
- [[raw/stripe-api-cards-create-2026-11-07|Create a legacy Card API, 2026-11-07]]
- [[raw/stripe-api-cards-delete-2026-11-07|Delete a legacy Card API, 2026-11-07]]
- [[raw/stripe-api-cards-list-2026-11-07|List a Customer's legacy Cards API, 2026-11-07]]
- [[raw/stripe-api-charges-2026-11-07|Charges API overview, 2026-11-07]]
- [[raw/stripe-api-charges-capture-2026-11-07|Capture a legacy Charge API, 2026-11-07]]
- [[raw/stripe-api-charges-create-2026-11-07|Create a legacy Charge API, 2026-11-07]]
- [[raw/stripe-api-charges-update-2026-11-07|Update a Charge API, 2026-11-07]]
- [[raw/stripe-sources-2026-11-07|November 7, 2026 dedicated Sources API guide]] — broader deprecation notice, migration and new-integration boundary, and historical Source and Charge mechanics.
- [[raw/stripe-payments-payment-methods-transitioning-2026-11-07|November 7, 2026 Sources and Tokens transition guide]] — Full same-URL overview for card-route migration, server verification, events and legacy mapping.
- [[raw/stripe-payments-older-apis-2026-11-07|November 2026 Older APIs overview]] — same-route full capture and grouped comparison.
- [[raw/stripe-payments-payment-intents-migration-2026-11-07|November 2026 Payment Intents migration]] — existing integration migration and the historical Payment Request Button procedure.
- [[raw/stripe-payments-payment-intents-migration-charges-2026-11-07|November 2026 Charges versus Payment Intents comparison]] — scoped write-side deprecation and Charge read mappings.
- [[raw/stripe-payments-charges-api-2026-11-07]] — 2026-11-07 full Charges page (160 lines); scoped card-payment-creation deprecation and new-integration bar.
- [[raw/stripe-older-apis-2025]] — 2026-04-20 overview and grouped comparison. See the dated Sources, Charges and ACH qualifications above.
- [[raw/stripe-charges-api-legacy-2025]] — Charges API: flow comparison, refunds, Apple Pay, statement descriptors, metadata, declines
- [[raw/stripe-payment-intents-migration-2025]] — Charges→PaymentIntents migration: incremental approach, confirmCardPayment, setup_future_usage, confirmCardSetup, off-session flagging, test cards
- [[raw/stripe-sources-api-2025|April 20, 2026 dedicated Sources API guide]] — Sources API concepts: 4 characteristics (pull/push, flow, usage, sync/async), 4 flow types, single-use vs reusable, async pending→webhook pattern; deprecated local-payment-method acceptance is scoped to the Sources API route
- [[raw/stripe-sources-to-payment-methods-migration-2025]] — Sources/Tokens→PaymentMethods migration: 3 paths (Checkout/Element/own form), stateless PaymentMethod vs stateful Source, 48h requires_action timeout, webhook mapping, reusable legacy method migration tool, legacy card backward-compat
- [[raw/stripe-charges-vs-payment-intents-2025]] — Charges vs PaymentIntents: 3 API options, Charges = US/Canada simple cards not SCA-ready, PI = all methods + SCA + Terminal; charge object read migration field mapping; brand/Google Pay rename
- [[raw/stripe-upgrade-integration-2025]] — Integration upgrade map: Card Element→Payment Element, Legacy Checkout→Checkout/Payment Links, Payment Request Button→Express Checkout Element, Manual→Dynamic payment methods

## Related raw API references

- [[raw/stripe-payments-migrations-2026-11-07|payments/migrations · 2026-11-07]]
