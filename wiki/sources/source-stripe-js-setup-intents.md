---
title: "Stripe.js — Setup Intents"
type: source
date_ingested: 2026-12-19
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/js/setup_intents"
raw_files:
  - "stripe-js-setup-intents-2026-12-29.md"
  - "stripe-js-setup-intents-handle-next-action-2026-11-07.md"
  - "stripe-js-setup-intents-2026-11-07.md"
tags: [stripe, stripe-js, setup-intents, payment-methods, elements, mandates]
---

## December 29, 2026 · Setup Intents

Use Stripe.js to confirm a SetupIntent and prepare a payment method for future use. The December 29, 2026 reference clarifies self-collected bank details and identifies `setup_intent.setup_failed` as the asynchronous microdeposit verification failure event.

- When collecting payment details before creating the Intent, supply both `elements` and `clientSecret` to `stripe.confirmSetup`. A previously collected `confirmParams.confirmation_token` excludes `elements`. With `redirect: "if_required"`, handle redirect-based success separately from non-redirect success, which resolves with `{setupIntent}`.
- For ACH Direct Debit or Canadian pre-authorized debit, call `stripe.verifyMicrodepositsForSetup` only when the SetupIntent has status `requires_action` and `next_action.type` is `verify_with_microdeposits`. Supply two positive integer amounts in cents or a six-character `descriptor_code` starting with `SM`. Check for both direct errors and asynchronous failure.

On November 7, 2026, the reference listed `checkings` for ACH, described an `idealBank` Element branch and mentioned Elements in both iDEAL and SEPA self-collection instructions, placed the SOFORT bank country at `payment_method.country` and named `payment_intent.payment_failed` for asynchronous setup verification failure (lines 233, 708–726, 750–763, 1075–1088, 1163–1169, 1294–1298). On December 29, 2026, it lists `checking`, omits the iDEAL Element branch, explicitly describes both self-collection paths without an Element, nests the country at `payment_method.sofort.country` and names `setup_intent.setup_failed` (lines 233, 708–743, 1048–1060, 1135–1143, 1268–1272). The ACH default remains `checking`, and the separate SEPA `iban` Element branch remains documented (November lines 233, 1039–1050 and December lines 233, 1012–1023).

Evidence — [[raw/stripe-js-setup-intents-2026-12-29|Setup Intents, December 29]] · December 29, 2026 lines 16–57, 215–233, 671–743, 1012–1060, 1131–1150, 1262–1282 and 1290–1311.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 · js/setup_intents/handle_next_action

The November 7, 2026 Stripe.js method reference confirms the existing server-first setup flow and expands its form recovery guidance. Call `stripe.handleNextAction({clientSecret})` in the browser to finish confirmation of a SetupIntent in `requires_action`. The method throws for any other status.

- **Handle a next action, lines 7–11 and 24–26.** Pass the SetupIntent’s own client secret as `options.clientSecret` in the server-finalized flow.
- **Handle a next action, lines 13–14.** Depending on the payment method and required action, the customer may temporarily leave the site and return to the `return_url` supplied when confirming the SetupIntent.
- **Handle a next action, lines 16–18.** The call may take several seconds. Stripe recommends preventing resubmission and showing a waiting indicator. If the call returns an error result, display the error to the customer, re-enable the form and hide the indicator. This differs from the exception thrown for an invalid SetupIntent status.
- **Handle a next action, lines 20–22.** A 3D Secure challenge may cause a context switch that screen-reader users find difficult to follow. Ensure that success and error messages are read aloud clearly.

## Overview

The November 7, 2026 [[stripe]] browser reference describes confirmation, method-specific setup, retrieval, next actions and bank-account collection for [[stripe-setup-intents|SetupIntents]]. Setup prepares a payment method for future use. Customer authorization of setup and the later payment have separate lifecycles. See [[source-stripe-js#Direct PaymentIntent and SetupIntent browser methods|the full browser reference]], [[source-stripe-js-payment-intents|the separate Payment Intents browser chapter]] and [[source-stripe-api-setup-intents-confirm|the server REST confirmation endpoint]]. The examples in this capture are title-only.

## Generic Payment Element or manual setup

`stripe.confirmSetup(options)` confirms a SetupIntent with data from the Payment Element or supplied manually in `confirmParams`. It attempts required actions such as a 3DS dialog or bank authorization redirect.

- `options.elements` is required if no `clientSecret` is supplied. Supply the SetupIntent's `clientSecret` when the Elements instance does not contain it. When payment details are collected before creating the Intent, both Elements and clientSecret are required. A previously collected `confirmParams.confirmation_token` is mutually exclusive with `elements`. See raw lines 14–39 and [[source-stripe-js-confirmation-tokens]].
- Element-collected billing details override values in `confirmParams.payment_method_data.billing_details`. Supply the values of any billing fields disabled with `never` in the Payment Element. Explicit `payment_method_data.allow_redisplay` overrides the Elements-derived value (40–51).
- The default is a successful confirmation redirect to `confirmParams.return_url`. Under `redirect: "if_required"`, the redirect is limited to redirect-based methods. A successful non-redirect confirmation resolves with `{setupIntent}`. Handle the two paths separately. The method may take seconds, so prevent duplicate submission and display a waiting indicator. Show returned errors, restore the form and hide waiting state (16–23, 52–63).

## Card and bank debit setup contracts

Where a method documents new, existing and already-attached PaymentMethod variants, the new method may be created/attached during confirmation, an existing method may be identified by ID, and an already-attached method can be confirmed without additional method data. Read the appropriate branch, because collection requirements differ by method.

| Method | Documented setup contract and raw locator |
| --- | --- |
| `confirmCardSetup` | Accepts card/cardNumber Element with billing details, an existing PaymentMethod or card token, or previously attached method. `handleActions` defaults true, and false delegates or defers next actions. Supply return_url for manually handled redirect actions. 3DS may appear in a modal, so announce success or error messages for screen readers (69–169). |
| `confirmUsBankAccountSetup` (ACH) | Records authorization for future ACH payments. Recommended prior collection via `collectBankAccountForSetup` attaches the method. Existing and attached alternatives and self-collected account/routing numbers, holder type and account type are described. In the self-collected branch name is required, with first and last names at least two characters each. Email permits mandate and microdeposit emails. The account type defaults to checking if omitted (171–245, especially 215–233). |
| `confirmAcssDebitSetup` | The Canadian debit modal collects bank-account details and verification, accepts the mandate, and confirms on customer submission. With an existing method the modal collects a new mandate. `skipMandate: true` skips displaying mandate confirmation, with the explicit existing-method example describing skipping on-page modal UI. This display option does not establish an exemption from mandate or authorization requirements. The chapter separately links additional integration prerequisites. Both new-method and self-collected branches require name and email, with first and last names each at least two characters. Self-collected fields include account, institution and transit numbers (247–373, especially 284–292, 325–341, 349–361). |
| `confirmAuBecsDebitSetup` | Accepts an `auBankAccount` Element or self-collected BSB and account number. Both collected branches require name and email. Existing and attached method alternatives are described separately (375–469). |
| `confirmBacsDebitSetup` | Self-collected bank account number and sort code, with name and email expressly required and billing address line1, city, country and postal_code listed. The existing method branch uses an ID. The capture does not enumerate requiredness for the address fields (471–552). The separate [[stripe-bacs-direct-debit#Product Support]] route records that the Payment Element cannot create Bacs SetupIntents and directs that flow to Checkout setup mode. This restriction belongs to the Payment Element path; the direct self-collected method confirmation above has separate scope. |
| `confirmSepaDebitSetup` | Uses an `iban` Element or self-collected `sepa_debit.iban`, and both collected branches require name and email. Existing method ID is a separate branch. The self-collected section's introductory prose mentions an Element while its data describes an IBAN object (1011–1104). |

Several debit setup methods explicitly refer to additional integration prerequisites outside this reference. The branch-specific billing inputs do not establish universal billing requirements across all setup methods.

## Redirect, wallet and derived mandate setup

| Method | Documented setup contract and raw locator |
| --- | --- |
| `confirmBlikSetup` | For future BLIK recurring payments, the described creation data contains an empty payment_method.blik object and billing details, with the customer's six-digit BLIK code in `payment_method_options.blik.code`. By default it handles the banking-app authorization action, and handleActions false delegates required customer actions (554–593). See [[source-stripe-blik-set-up-payment]]. |
| `confirmCashappSetup` | Records authorization for future payments, with new/existing/already-attached method routes. The new and existing method sections specify return_url. handleActions false allows application-handled QR display or authorization redirect (595–669). |
| `confirmIdealSetup` | Uses iDEAL bank details to set up a SEPA Direct Debit method for future payments. Default authorization redirect returns to return_url, with handleActions false for manual redirects. The `idealBank` Element branch and self-collected bank-data branch specify name and email requirements, while the existing-method branch separately lists its ID and return_url (671–782). The [[source-stripe-payment-element#September 2025 Clover Stripe.js deprecated Element removal]] records that the separately dated 2025-09-30 Clover hosted release removes `idealBank` and says references to it cause integration failures. The November archived Element branch does not establish hosted availability. |
| `confirmKlarnaSetup` | Redirects the customer for setup authorization and back to return_url. The self-collected branch requires email and billing address country. Existing and attached method branches are described separately (784–861). |
| `confirmPayPalSetup` | Automatically redirects the customer for setup authorization and returns to the specified return_url. New and existing-method branches list return_url, with an attached-method example title. Separately captured PaymentIntent confirmation distinguishes an optional return_url for an already-set-up PayPal method, which does not establish the same setup contract (863–928). See [[source-stripe-paypal-set-up-future-payments]] and the Payment Intents browser chapter. |
| `confirmPayToSetup` | Sends an agreement-authorization request to the customer. Default handleActions true waits with automatic handling, while false delegates polling for SetupIntent updates. New method data requires either pay_id or account_number with bsb_number. Email is required for PayID. Existing and attached methods are separate variants (930–1009, especially 962–976). See [[source-stripe-payto]] for product and off-session scope. |
| `confirmSofortSetup` | Uses SOFORT details to set up a SEPA Direct Debit method, defaults to authorization redirect and supports manual redirect with handleActions false. Existing method ID and return_url are a separate branch. The self-collected branch lists name and email as required and places the bank-country code literally at `payment_method.country`. The shape is retained as archived instead of inferring a nested key (1106–1188). |
| `confirmTwintSetup` | Defaults to authorization redirect and return_url, with handleActions false for manual handling. New-method data lists payment_method.type = twint, while existing and attached-method alternatives have their own return_url descriptions (1190–1271). |

The setup methods describe saving or authorizing the method, with no live bank or wallet support or future charge outcome demonstrated. The dated PayPal and PayTo *payment* confirmation routes have distinct contracts.

## Retrieve, verify and complete next actions

- `stripe.retrieveSetupIntent(clientSecret)` reads the corresponding SetupIntent using its own client secret (1273–1286).
- `stripe.collectBankAccountForSetup(options)` opens an on-page ACH bank account collection and verification modal and attaches the PaymentMethod to the SetupIntent. The input is its clientSecret and params with payment_method_type (for example, us_bank_account) and payment_method_data. Billing name is required, first and last names at least two characters each, while email enables the mandate and microdeposit emails. The archive lists billing address as well. Collection and attachment are separate from the authorization recorded by `confirmUsBankAccountSetup` (1345–1387).
- `stripe.verifyMicrodepositsForSetup(clientSecret, data?)` applies to ACH/Canadian pre-authorized debit future-payment setups. Call only when the SetupIntent is in requires_action and next_action.type is verify_with_microdeposits. The documented input alternatives are two positive integer cent amounts or a six-character descriptor code beginning with SM (1288–1314).
- `stripe.handleNextAction({clientSecret})` is the browser continuation after server-first SetupIntent confirmation with requires_action and throws in another status. Depending on the required action, the customer may be redirected and return to the return_url supplied at confirmation. Handle the wait/error UI and audible success/error messages for potential 3DS challenges (1316–1343). See [[source-stripe-finalize-payments-server#2026-05-11 setup variant|the separate dated server-confirmation setup variant]].

> [!warning] Archived asynchronous error wording
> The November SetupIntent microdeposit section says failure may occur synchronously as a direct error response. It explicitly names `payment_intent.payment_failed` for asynchronous verification failure and links an acceptance-of-payment guide (1297–1298). Its method and status conditions concern a SetupIntent. The corresponding [[source-stripe-api-setup-intents-verify-microdeposits|server REST verification endpoint]] has separate scope. The earlier [[source-stripe-ach-set-up-payment#Setup, verification, and reuse|May ACH save-for-future guide]] explicitly documents `setup_intent.succeeded` and `setup_intent.setup_failed` for setup verification outcome (its historical raw lines 676–678). Preserve the November wording discrepancy with that dated ACH authority. The November chapter alone leaves the asynchronous SetupIntent event unresolved.

## Related

- [[stripe-setup-intents]] — SetupIntent lifecycle, owner and attempt diagnostics.
- [[stripe-elements]] — Payment Element and deferred setup.
- [[source-stripe-js]] — dated broader browser reference. Chapter lines 5–1387 are identical to its source excerpt at 14233–15615.
- [[source-stripe-js-payment-intents]] — distinct payment-confirmation browser reference.

## Raw Sources

- [[raw/stripe-js-setup-intents-2026-12-29|December 29, 2026 · Setup Intents]]

- [[raw/stripe-js-setup-intents-handle-next-action-2026-11-07|js/setup_intents/handle_next_action · 2026-11-07]]

- [[raw/stripe-js-setup-intents-2026-11-07|Stripe.js Setup Intents chapter (2026-11-07)]]

## Related raw API references
- [[raw/stripe-js-setup-intents-retrieve-setup-intent-2026-11-07|js/setup_intents/retrieve_setup_intent · 2026-11-07]]

- [[raw/stripe-js-setup-intents-payment-method-2026-11-07|js/setup_intents/payment_method · 2026-11-07]]
