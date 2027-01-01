# Stripe S65 answer checks

Two questions per capture. Each answer was checked in full source review or raw coverage review. A missing companion in the Stripe.js audit triggered full expansion. All 102 captures received an independent audit of both answers and navigation before installation.

## S2474 · Adds ACH debit controls through Spending Mandates and Financial Account flow settings

`wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-ach-debit-controls-spending-mandates-financial-account-flow-settings.md` → `raw/stripe-changelog-endive-2026-12-16-ach-debit-controls-spending-mandates-financial-account-flow-settings-2026-12-29.md`

**For “Adds ACH debit controls through Spending Mandates and Financial Account flow settings”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 capture of Stripe’s `2026-12-16.preview` release note documents how integrations updating Treasury Financial Accounts of type `storage` can configure `flow_settings.received_debits.ach` to enable or disable external ACH debits, require matching active mandates and set a per-debit limit. ACH debits remain enabled without a mandate by default. The controls exclude microdeposit ACH debits of 1 USD or less (lines 9–11, 27). Before requiring mandates, create one for each expected vendor’s ACH Company ID and the financial address it debits. A mandate limit overrides the account limit, and a missing required match causes `no_mandate` for covered debits (lines 13, 19–21, 29). Use the corresponding SDK or send `Stripe-Version: 2026-12-16.preview` without an SDK, upgrade webhook endpoint versions and test, including Connect if applicable (lines 217–224).

PASS · Question one passes. Raw lines 9–13 and 27–29 establish who configures external ACH debit controls, the storage account restriction, defaults, mandate matching and limit precedence. Lines 217–224 support the preview version and upgrade instructions.

**What is a consequential limit or exception in “Adds ACH debit controls through Spending Mandates and Financial Account flow settings” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 29, 2026 capture of Stripe’s `2026-12-16.preview` release note specifies that external ACH debit controls on Treasury Financial Accounts of type `storage` do not affect microdeposit ACH debits of 1 USD or less, even when mandates are required (lines 9–11, 27–29). Before setting `flow_settings.received_debits.ach.mandate_behavior` to `required`, create a Spending Mandate for every expected vendor using the originator’s ACH Company ID and the financial address it debits. Stripe rejects other ACH debits lacking a matching active mandate with `no_mandate`. Check the matching mandate’s transaction limit first because it overrides the account limit. Exceeding the applicable limit causes `transaction_limit_exceeded` (lines 13, 17–21, 29).

PASS · Question two passes. Raw lines 9–13, 17–21 and 27–29 establish the inclusive 1 USD microdeposit exception, vendor mandate setup before enforcement, matching mandate limit precedence and the applicable failure reasons.

## S2475 · Adds phone number collection to the Address Element in Checkout Sessions

`wiki/stripe-index.md` → `wiki/concepts/stripe-address-element.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-add-address-element-phone-collection-to-checkout.md` → `raw/stripe-changelog-endive-2026-12-16-add-address-element-phone-collection-to-checkout-2026-12-29.md`

**For “Adds phone number collection to the Address Element in Checkout Sessions”, which action or information is documented, who can use it and under what conditions?**

The December 16, 2026 release note for `2026-12-16.endive` documents phone collection for developers using Elements with the Checkout Sessions API in `payment` or `subscription` mode. Set `phone_number_collection.enabled` to `true` when creating the Checkout Session, then set `fields.phone` to `always` on either the Billing Address Element or the Shipping Address Element. Only one can collect the number at a time, and customers must enter it when shown (lines 9 and 13). For this API upgrade, use the corresponding SDK version or include `Stripe-Version: 2026-12-16.endive` in direct API requests (lines 19–24).

PASS · Pass. Raw lines 9 and 13 establish the Elements integration with Checkout Sessions, payment and subscription modes, Session creation setting and choice of billing or shipping Address Element. Lines 19–24 support the versioned upgrade guidance.

**What is a consequential limit or exception in “Adds phone number collection to the Address Element in Checkout Sessions” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

Under the December 16, 2026 `2026-12-16.endive` release note, developers using Elements with Checkout Sessions in `payment` or `subscription` mode must choose a single Address Element for phone collection. Enable `phone_number_collection.enabled` when creating the Session and set `fields.phone` to `always` on only the billing or shipping Element. Customers cannot skip the phone field when it appears (lines 9 and 13).

PASS · Pass. Raw lines 9 and 13 establish that only one Address Element can collect a phone number at a time and customers must provide it when shown. The answer correctly explains how to enable collection and configure only the chosen Element.

## S2476 · Adds browser binding to Customer Portal Configurations

`wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-add-browser-binding-to-billing-portal-configurations.md` → `raw/stripe-changelog-endive-2026-12-16-add-browser-binding-to-billing-portal-configurations-2026-12-29.md`

**For “Adds browser binding to Customer Portal Configurations”, which action or information is documented, who can use it and under what conditions?**

Stripe’s December 16, 2026 release note for `2026-12-16.endive`, captured December 29, documents how integrators can bind new hosted Customer Portal sessions to the first browser that opens them. Set `features.browser_binding.enabled` to `true` when creating or updating a Customer Portal Configuration. It defaults to `false`, and updates leave existing sessions unchanged. Another browser sees the same session URL as expired (lines 2, 9–13, 25). For this release, use the corresponding SDK or send `Stripe-Version: 2026-12-16.endive` on direct API requests. Upgrade webhook endpoint versions and test the integration, including Connect if applicable (lines 73–78).

PASS · Pass. Raw lines 2, 9–13 and 25 support the capture date, integrator action, configuration field, default, first-browser binding and unchanged existing sessions. Lines 73–78 support the Endive version and conditional upgrade and testing instructions.

**What is a consequential limit or exception in “Adds browser binding to Customer Portal Configurations” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

Under Stripe’s December 16, 2026 `2026-12-16.endive` release note, captured December 29, enabling `features.browser_binding.enabled` on Customer Portal Configuration creation or update does not protect existing sessions retroactively. The setting defaults to `false`. For new sessions with binding enabled, the first browser to open the URL determines the binding. Even the customer sees the session as expired in another browser (lines 2, 9–13, 25). Customers who switch browsers may need a new session. Depending on the integration, they can use an existing recovery flow or return to your site and sign in to create one (line 17).

PASS · Pass. Raw lines 9–13 and 17 establish that configuration updates leave existing sessions unchanged, another browser sees a bound session as expired, and customers switching browsers may need a new session through an integration-dependent recovery flow or renewed sign-in.

## S2478 · Adds a specific failure reason for transaction limit errors on Payout Intents

`wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-adds-a-specific-failure-reason-for-transaction-limit-errors-on-payout-intents.md` → `raw/stripe-changelog-endive-2026-12-16-adds-a-specific-failure-reason-for-transaction-limit-errors-on-payout-intents-2026-12-29.md`

**For “Adds a specific failure reason for transaction limit errors on Payout Intents”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 capture documents Stripe Money Management v2 `2026-12-16.endive`. Integrations handling `PayoutIntent` failures can check `next_action.handle_failure.failure_reason` for `transaction_limit_exceeded` when the payout exceeds the sender’s amount limit for the selected rail. Stripe previously classified this as an unknown failure. If the optional `failure_message` is present, show users the limit details and resolution guidance (lines 9–15). To adopt the version, upgrade the corresponding SDK or set `Stripe-Version: 2026-12-16.endive` on direct API requests, update webhook endpoint versions and test, including Connect if applicable (lines 91–96).

PASS · Pass. Lines 9–15 and 23–27 establish the PayoutIntent failure handler, exact field path, new reason and previous unknown classification. Lines 91–96 support the 2026-12-16.endive upgrade instructions and conditional Connect testing.

**What is a consequential limit or exception in “Adds a specific failure reason for transaction limit errors on Payout Intents” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 29, 2026 capture for `2026-12-16.endive` ties the amount limit to the sender and selected payout rail. It gives no universal numeric threshold. Integrations handling `PayoutIntent` failures should identify this condition through `next_action.handle_failure.failure_reason` equal to `transaction_limit_exceeded`. The accompanying `failure_message` is optional, so use it to show users how to resolve the failure only when available (lines 9–15, 23–27, 93).

PASS · Pass. Lines 9–15 establish that the limit belongs to the sender and depends on the selected rail. The capture specifies no universal numeric threshold. Lines 11–15 and 23–27 support checking the failure reason and displaying resolution details when the optional message is available.

## S2479 · Adds appeal method to the Dispute object

`wiki/stripe-index.md` → `wiki/concepts/stripe-disputes.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-adds-appeal-method-to-the-dispute-object.md` → `raw/stripe-changelog-endive-2026-12-16-adds-appeal-method-to-the-dispute-object-2026-12-29.md`

**For “Adds appeal method to the Dispute object”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 capture documents how developers using Stripe API `2026-12-16.endive` can read `Dispute.evidence_details.appeal_method` to tell whether a dispute reached the appeal stage and whether they submitted the appeal manually, Smart Disputes submitted it automatically or it remains unsubmitted. Read `evidence_details.submission_method` for the original chargeback response. The release describes reporting and does not establish eligibility to appeal (lines 2, 9–15 and 23).

PASS · Question one passes. Lines 9–15 and 23 establish the field path, API version, appeal stage and submission methods, and distinguish the original chargeback response. The answer correctly avoids inferring appeal eligibility.

**What is a consequential limit or exception in “Adds appeal method to the Dispute object” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 29, 2026 capture for Stripe API `2026-12-16.endive` lists `not_applicable` separately from `not_submitted`. Developers should preserve both values when interpreting `Dispute.evidence_details.appeal_method` and avoid treating either as proof that an appeal can be filed (lines 2, 9–11 and 23). To adopt the field, upgrade to the corresponding SDK or send `Stripe-Version: 2026-12-16.endive` without an SDK. Upgrade webhook endpoint versions and test the integration, including Connect if used (lines 71–76). The SDK instructions allow 72 hours to roll back the Workbench version upgrade (lines 80–153).

PASS · Question two passes. Lines 9–11 and 23 support preserving the distinct not_applicable and not_submitted values. Lines 71–76 and 80–153 support the upgrade, webhook, testing and SDK-specific rollback guidance.

## S2480 · Makes card Payout Method creation using Outbound Setup Intents generally available

`wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-adds-card-parameters-to-osi-and-pom-api.md` → `raw/stripe-changelog-endive-2026-12-16-adds-card-parameters-to-osi-and-pom-api-2026-12-29.md`

**For “Makes card Payout Method creation using Outbound Setup Intents generally available”, which action or information is documented, who can use it and under what conditions?**

The December 16, 2026 Stripe release `2026-12-16.endive` documents that integrations with additional access can submit raw card details through `payout_method_data.card` when creating or updating an Outbound Setup Intent to create or modify a v2 card Payout Method. A preview API version is no longer required for this use. Contact Stripe support to request access (lines 9–15, 23, 73).

PASS · Pass. Raw lines 9–15 and 23 establish that integrations with additional access can submit raw card details through `payout_method_data.card` on Outbound Setup Intent creation or update to create or modify v2 card Payout Methods. Lines 15 and 73 support the preview qualification and release version.

**What is a consequential limit or exception in “Makes card Payout Method creation using Outbound Setup Intents generally available” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 16, 2026 Stripe release `2026-12-16.endive` removes the preview API version requirement for passing card details when creating or updating Outbound Setup Intents. General availability still requires additional access. Contact Stripe support to request it. When upgrading, use the corresponding SDK version or include `Stripe-Version: 2026-12-16.endive` in direct API requests (lines 11–15, 71–73).

PASS · Pass. Raw lines 11–15 confirm that the preview API version requirement ended while additional access remained necessary. Stripe directs readers to contact support. Lines 71–73 support the corresponding SDK or direct request version instructions.

## S2481 · Adds the Off Session Payments v2 API

`wiki/stripe-index.md` → `wiki/concepts/stripe-off-session-payments.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-adds-off-session-payments-resource-in-api-v2-public-preview.md` → `raw/stripe-changelog-endive-2026-12-16-adds-off-session-payments-resource-in-api-v2-public-preview-2026-12-29.md`

**For “Adds the Off Session Payments v2 API”, which action or information is documented, who can use it and under what conditions?**

Stripe’s December 16, 2026 public preview lets integrators create and manage a v2 `OffSessionPayment` to charge a saved payment method when the customer is absent. Stripe recommends it for recurring and unscheduled off-session payments and recommends `Checkout Sessions` for on-session payments. Integrators using `Payment Intents` with `off_session=true` can migrate those payments and keep their collection and setup flow. Thin events distinguish individual attempts from payment success or failure (lines 9–21, 29–37). Use the corresponding SDK or send `Stripe-Version: 2026-12-16.preview` without an SDK (lines 141–146). The December 29 capture establishes the preview announcement, leaving individual account access and live rollout unconfirmed (lines 1–2, 9).

PASS · Pass. Lines 9–21 and 29–37 support the off-session use case, lifecycle tracking, payment recommendations and optional migration with existing collection and setup flows. Lines 141–146 establish the version requirements. The capture leaves account access and live rollout unconfirmed.

**What is a consequential limit or exception in “Adds the Off Session Payments v2 API” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

For the December 16, 2026 `OffSessionPayment` public preview, Stripe’s SDK instructions give integrators 72 hours after the Workbench upgrade to roll back the API version. Check the current version, install the listed SDK beta, upgrade webhook endpoint versions and test before performing the Workbench upgrade. Test Connect too if you use it (lines 150–223). Without an SDK, send `Stripe-Version: 2026-12-16.preview`, upgrade webhook endpoint versions and run the applicable tests. The REST instructions do not specify a rollback window for changing the request header (lines 139–148).

PASS · Pass. Lines 150–223 establish the SDK-specific upgrade sequence, conditional Connect testing and 72-hour API version rollback window after the Workbench upgrade. Lines 139–148 separately document the REST request header and testing instructions without specifying a rollback window for header changes.

## S2482 · Adds PaymentRecord support to Refunds

`wiki/stripe-index.md` → `wiki/concepts/stripe-refunds.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-adds-payment-record-support-for-refunds-in-public-preview.md` → `raw/stripe-changelog-endive-2026-12-16-adds-payment-record-support-for-refunds-in-public-preview-2026-12-29.md`

**For “Adds PaymentRecord support to Refunds”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 capture of Stripe’s `2026-12-16.preview` changelog documents that integrations for accounts with Off-Session Payments API or Orchestration access can pass `payment_record` to create a Refund or filter the Refund list. They can reconcile payments without storing a separate PaymentIntent or Charge ID. The expandable response property contains the Payment Record ID or `null` if none exists. The preview version alone does not grant access. Without access, requests passing `payment_record` return `parameter_unknown` and Refund objects omit the property. For manually reported payments made outside Stripe, report the refund on the Payment Record because its ID cannot be used to create the refund (lines 2, 9–19, 27, 75–80).

PASS · Pass. Raw lines 9–19 and 27 support Refund creation, list filtering, reconciliation, the expandable nullable property and the account access requirements. Lines 75–80 confirm the preview version and upgrade guidance.

**What is a consequential limit or exception in “Adds PaymentRecord support to Refunds” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

Stripe’s `2026-12-16.preview` changelog, captured December 29, 2026, says that even accounts with Off-Session Payments API or Orchestration access cannot create a refund by Payment Record ID for a manually reported payment made outside Stripe. Record that refund by reporting it on the Payment Record. Without either form of account access, selecting the preview version alone does not enable the feature. Requests passing `payment_record` return `parameter_unknown` and Refund objects omit the property. An eligible account instead receives `null` when no Payment Record exists (lines 2, 9, 13–19, 27, 77).

PASS · Pass. Raw lines 13–19 require reporting refunds on the Payment Record for manually reported payments made outside Stripe and describe the error and omitted property without access. Line 9 distinguishes a missing Payment Record from an omitted property.

## S2483 · Adds semantic events

`wiki/stripe-index.md` → `wiki/concepts/stripe-thin-events.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-adds-semantic-events.md` → `raw/stripe-changelog-endive-2026-12-16-adds-semantic-events-2026-12-29.md`

**For “Adds semantic events”, which action or information is documented, who can use it and under what conditions?**

Stripe’s December 16, 2026 release note for `2026-12-16.endive` documents over 100 semantic thin v2 events delivered through event destinations. Developers whose integrations filter broad `*.updated` events can optionally subscribe directly to milestones such as `v1.account.requirements_changed`. The note reports typed classes for all promoted events in the latest official Stripe SDKs at the time (lines 9–17).

PASS · Pass. Raw lines 9–17 support over 100 semantic thin v2 events, delivery through event destinations, optional milestone subscriptions for integrations filtering broad `*.updated` events, and typed classes in the latest official SDKs at the time.

**What is a consequential limit or exception in “Adds semantic events” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

For `2026-12-16.endive`, the December 16, 2026 SDK instructions give developers 72 hours to roll back the API version after upgrading in Workbench. Check the current version, upgrade the corresponding SDK, update webhook endpoint versions and test before completing the Workbench upgrade. Test Connect too if used (lines 346–419). Without an SDK, the REST instructions specify `Stripe-Version: 2026-12-16.endive` on API requests, along with the webhook endpoint upgrade and applicable tests (lines 335–342).

PASS · Pass. Raw lines 346–419 confirm the SDK versions, testing sequence, conditional Connect testing and 72-hour API version rollback window after the Workbench upgrade. Lines 335–342 separately support the request header for integrations without an SDK, webhook endpoint upgrades and applicable tests.

## S2484 · Adds SEPA instant network support for Global Payouts

`wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-adds-sepa-instant-network-support-for-outbound-flows.md` → `raw/stripe-changelog-endive-2026-12-16-adds-sepa-instant-network-support-for-outbound-flows-2026-12-29.md`

**For “Adds SEPA instant network support for Global Payouts”, which action or information is documented, who can use it and under what conditions?**

The December 16, 2026 Global Payouts `2026-12-16.preview` release documents two uses of SEPA Instant. If your integration already sends EUR transfers to eligible bank accounts, request `sepa_instant` in `to.payout_method_options.bank_account.preferred_networks` when creating an `OutboundTransfer` to send funds in near real time (lines 9–15, 25). Separately, to estimate payout fees before sending, create an `OutboundPaymentQuote` with SEPA Instant as the preferred network. The estimate can include SEPA Instant network fees (lines 11, 17, 25). Upgrade to the corresponding SDK version or include `Stripe-Version: 2026-12-16.preview` in direct API requests. Upgrade webhook endpoint versions and test the integration, including Connect if applicable (lines 69–74).

PASS · Pass. Raw lines 9–17 and 25 support the two creation operations, EUR transfers to eligible bank accounts, the preferred network field and possible network fee estimates. Lines 69–74 support the preview upgrade and testing instructions.

**What is a consequential limit or exception in “Adds SEPA instant network support for Global Payouts” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 16, 2026 Global Payouts `2026-12-16.preview` release describes near-real-time transfers for integrations already sending EUR to eligible bank accounts. Treat `sepa_instant` on `OutboundTransfer` creation as a network preference, without assuming guaranteed delivery time or account eligibility. For a fee estimate before sending, create an `OutboundPaymentQuote` with that preference. The estimate may include SEPA Instant network fees, so check the returned `estimated_fees[].network_fee_details.network` (lines 11–17, 25). The preview upgrade instructions specify the corresponding SDK version or `Stripe-Version: 2026-12-16.preview` for direct requests, webhook endpoint upgrades and testing, including Connect where applicable (lines 69–74).

PASS · Pass. Raw lines 11–17 and 25 support treating SEPA Instant as a preference without guaranteeing delivery time or eligibility and checking the quoted network fee details before sending. Lines 69–74 support the version and testing conditions. The chapter accurately distinguishes the Ruby and .NET change statements at lines 29 and 63 from their upgrade instructions at lines 81 and 147.

## S2486 · Adds support for Wero, a pan-European payment method

`wiki/stripe-index.md` → `wiki/concepts/stripe-wero.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-adds-support-for-wero-a-pan-european-payment-method.md` → `raw/stripe-changelog-endive-2026-12-16-adds-support-for-wero-a-pan-european-payment-method-2026-12-29.md`

**For “Adds support for Wero, a pan-European payment method”, which action or information is documented, who can use it and under what conditions?**

The December 16, 2026 release note for `2026-12-16.endive`, captured December 29, documents how integrators can offer `wero` to customers in Belgium, France, Germany, Luxembourg and the Netherlands. Customers pay through a banking app or by scanning a QR code. Integrators include `wero` in `allowed_payment_method_types` when creating or updating a `PaymentIntent` or creating a Checkout Session, or in `payment_method_types` when creating a payment link. Wero supports manual capture (lines 2, 9–19). To adopt this API version, upgrade the corresponding SDK or send `Stripe-Version: 2026-12-16.endive` without an SDK, upgrade webhook endpoint versions and test the integration, including Connect if used (lines 97–104).

PASS · Pass. Lines 9–19 establish the integration methods, operation-specific fields, customer countries and manual capture support. Lines 97–104 establish the API version and upgrade conditions. Lines 108–181 support the chapter’s SDK-specific rollback qualification.

**What is a consequential limit or exception in “Adds support for Wero, a pan-European payment method” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 16, 2026 `2026-12-16.endive` release note, captured December 29, limits Wero to customers in Belgium, France, Germany, Luxembourg and the Netherlands. Apply that customer-country limit when offering `wero` through Payment Intents, Checkout Sessions or payment links. The broader EU description does not establish eligibility throughout the EU or confirm that a particular Stripe account can accept Wero (lines 2, 9–11, 17–19, 101).

PASS · Pass. Lines 9 and 17–19 establish that the five-country customer restriction governs the broader EU description. The answer correctly applies that restriction without inferring account eligibility or live availability. Lines 2 and 101 establish the capture date and API version.

## S2490 · Makes settlement currency management generally available in the Balance Settings API

`wiki/stripe-index.md` → `wiki/concepts/stripe-payouts.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-balance-settings-api-settlement-currency-management-ga.md` → `raw/stripe-changelog-endive-2026-12-16-balance-settings-api-settlement-currency-management-ga-2026-12-29.md`

**For “Makes settlement currency management generally available in the Balance Settings API”, which action or information is documented, who can use it and under what conditions?**

Stripe’s December 16, 2026 changelog announces general availability of settlement currency management through the `Balance Settings API`. You can view and update settlement currencies for your own account or, as a Connect platform, your connected accounts. Platforms can enable additional currencies for connected accounts without adding a bank account. Payouts still require one. In `2026-12-16.preview`, responses always include `payments.default_settlement_currency` and `payments.settlement_currencies`. These previously optional properties add no request requirements or mandatory integration changes (lines 9–15). To adopt that version, SDK users upgrade to the corresponding SDK version. Callers who do not use an SDK include `Stripe-Version: 2026-12-16.preview` in API requests. Update webhook endpoint versions and test the integration, including Connect if applicable (lines 65–70).

PASS · Question one passes. Raw lines 9–15 support viewing and updating settlement currencies for your own or connected accounts, the bank account qualification and the two required response properties in `2026-12-16.preview`. Lines 65–70 support the SDK and direct request upgrade paths, webhook upgrades and testing.

**What is a consequential limit or exception in “Makes settlement currency management generally available in the Balance Settings API” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

Stripe’s December 16, 2026 changelog says Connect platforms can enable additional settlement currencies for connected accounts through the `Balance Settings API` without adding a bank account. Payouts still require a bank account, so enabling a currency alone does not satisfy the payout prerequisite (lines 9–13). In `2026-12-16.preview`, `payments.default_settlement_currency` and `payments.settlement_currencies` changed from optional to required response properties. This adds no request requirements and requires no integration changes (lines 15–23).

PASS · Question two passes. Raw lines 9–13 establish that platforms can enable additional settlement currencies for connected accounts without adding a bank account, while payouts still require one. Lines 15–23 confirm that the required response properties add no request requirements or mandatory integration changes.

## S2492 · Makes us_bank_account.token parameter generally available

`wiki/stripe-index.md` → `wiki/concepts/stripe-ach-direct-debit.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-bank-account-token-to-payment-method.md` → `raw/stripe-changelog-endive-2026-12-16-bank-account-token-to-payment-method-2026-12-29.md`

**For “Makes us_bank_account.token parameter generally available”, which action or information is documented, who can use it and under what conditions?**

Stripe’s December 16, 2026 `2026-12-16.endive` release documents general availability of `us_bank_account.token`. Integrators can supply a bank account token obtained through manual entry in a Financial Connections Session to create a `us_bank_account` payment method. The REST API covers PaymentMethod creation and PaymentIntent or SetupIntent creation, confirmation and update. It also covers test ConfirmationToken creation and Treasury for platforms v1 OutboundPayment creation (lines 5–13 and 17–21). Use the corresponding SDK or specify `Stripe-Version: 2026-12-16.endive` on direct API requests (lines 65–74).

PASS · Pass. Lines 5–13 and 17–21 establish general availability for 2026-12-16.endive, the Financial Connections manual-entry token, payment method creation and the listed REST operations. Lines 69–74 support the SDK and direct API upgrade guidance.

**What is a consequential limit or exception in “Makes us_bank_account.token parameter generally available” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 16, 2026 `2026-12-16.endive` changelog limits its ConfirmationToken entry to the test creation helper. For a bank account token obtained through manual entry in a Financial Connections Session, integrators should use `payment_method_data.us_bank_account.token` with that helper. The note does not establish live ConfirmationToken creation support. For Treasury for platforms v1 OutboundPayment creation, use `destination_payment_method_data.us_bank_account.token` instead (lines 9–13 and 17–21).

PASS · Pass. Lines 9–13 and 17–21 identify the test ConfirmationToken creation helper and its payment_method_data.us_bank_account.token field. The answer correctly avoids inferring live support and gives the distinct destination_payment_method_data.us_bank_account.token field for Treasury for platforms v1 OutboundPayment creation.

## S2493 · Adds timestamp support to Subscription billing cycle anchor updates

`wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-billing-cycle-anchor-timestamp-update.md` → `raw/stripe-changelog-endive-2026-12-16-billing-cycle-anchor-timestamp-update-2026-12-29.md`

**For “Adds timestamp support to Subscription billing cycle anchor updates”, which action or information is documented, who can use it and under what conditions?**

Stripe’s December 16, 2026 changelog, captured December 29, documents how an integration using `2026-12-16.preview` can choose a billing cycle anchor independently of the request time. For a flexible-mode Subscription update, set `billing_cycle_anchor.type` to `timestamp`, supply the Unix time in `billing_cycle_anchor.timestamp` and use `proration_behavior` to control proration. The integration can preview the upcoming invoice with `subscription` and `subscription_details.billing_cycle_anchor`, or set `billing_cycle_anchor` when resuming a paused Subscription. Use the preview version header for direct REST requests or the corresponding beta SDK (lines 1–2, 9–19, 29–33, 113–118, 122–195).

PASS · Pass. Raw lines 9–19 and 29–33 establish the integration’s flexible-mode Subscription update, Unix timestamp fields, proration control, invoice preview and paused Subscription resume. Lines 113–118 and 122–195 support the preview API and SDK instructions.

**What is a consequential limit or exception in “Adds timestamp support to Subscription billing cycle anchor updates” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 16, 2026 preview changelog, captured December 29, requires flexible `billing_mode` for a Subscription timestamp update. Before submitting the update, check the linked billing-period reset guide for valid timestamps. The changelog gives no numeric validity range. To inspect the invoice impact first, create a preview Invoice with the Subscription ID in `subscription` and the proposed anchor in `subscription_details.billing_cycle_anchor`. Use `Stripe-Version: 2026-12-16.preview` for direct REST requests or the matching beta SDK, upgrade webhook endpoint versions and test, including Connect if used (lines 1–2, 15–21, 113–118, 122–195).

PASS · Pass. Raw lines 15–21 establish the flexible billing prerequisite, invoice preview parameters and route to timestamp validity rules. The changelog supplies no numeric validity range. Lines 113–118 and 122–195 support version selection, webhook upgrades and testing, including Connect when applicable.

## S2494 · Adds BLIK support for deferred payments in the Payment Element

`wiki/stripe-index.md` → `wiki/concepts/stripe-blik.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-blik-deferred-payments.md` → `raw/stripe-changelog-endive-2026-12-16-blik-deferred-payments-2026-12-29.md`

**For “Adds BLIK support for deferred payments in the Payment Element”, which action or information is documented, who can use it and under what conditions?**

The December 16, 2026 Endive release (`2026-12-16.endive`) documents BLIK support for integrators using the Payment Element to collect payment details before creating a `PaymentIntent`. Integrators finalizing payments on the server must use a `ConfirmationToken`. The legacy server-side integration using `stripe.createPaymentMethod` does not support BLIK (lines 9 and 13).

PASS · Pass. Raw line 9 documents deferred BLIK support for Payment Element integrators collecting details before PaymentIntent creation. Line 13 establishes the server-side ConfirmationToken requirement and legacy exclusion. Both API links identify 2026-12-16.endive.

**What is a consequential limit or exception in “Adds BLIK support for deferred payments in the Payment Element” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

For deferred BLIK payments in the Payment Element, the December 16, 2026 Endive release (`2026-12-16.endive`) excludes the legacy server-side integration using `stripe.createPaymentMethod`. If you collect payment details before creating a `PaymentIntent` and finalize the payment on the server, use a `ConfirmationToken` (lines 9 and 13).

PASS · Pass. Raw lines 9 and 13 support the deferred payment scope, the exclusion of stripe.createPaymentMethod in the legacy server-side integration and the instruction to use a ConfirmationToken for server-side finalization.

## S2495 · Adds the Contracts API for negotiated billing agreements

`wiki/stripe-index.md` → `wiki/concepts/stripe-billing-contracts.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-contracts-api.md` → `raw/stripe-changelog-endive-2026-12-16-contracts-api-2026-12-29.md`

**For “Adds the Contracts API for negotiated billing agreements”, which action or information is documented, who can use it and under what conditions?**

The December 16, 2026 release note documents the Contracts API in public preview. Integrators using `2026-12-16.preview` can bill a customer under one negotiated agreement by creating a `draft` contract with recurring prices, scheduled fees or pricing overrides and activating it to start billing (lines 9–15, 21). Use the corresponding SDK release or, without an SDK, send `Stripe-Version: 2026-12-16.preview`. Upgrade webhook endpoint versions and test the integration, including Connect if used (lines 213–218, 222–295). The December 29 capture does not establish access for any particular account.

PASS · Pass. Lines 9–15 and 21 support negotiated customer billing, the three term types and draft activation. Lines 213–218 and 222–295 support the version-specific upgrade and testing instructions. The answer correctly avoids assuming account access.

**What is a consequential limit or exception in “Adds the Contracts API for negotiated billing agreements” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

In Stripe’s December 16, 2026 Contracts API public preview (`2026-12-16.preview`), an integrator can delete a contract only while it is a draft. To stop an active contract, cancel it. Stripe prorates charges by default unless the integrator sets `proration_behavior` to `none` on cancellation. The contract reaches `ended` only after its remaining billing completes (lines 9, 15). When checking contract terms, request them with `include` and use List contract terms for the remainder if `terms.has_more` is `true` (line 17).

PASS · Pass. Lines 9 and 15 establish the preview version, draft-only deletion, active contract cancellation, default proration, the explicit opt-out and the transition to `ended` after remaining billing completes. Line 17 supports the `include` requirement and conditional retrieval of remaining terms.

## S2496 · Adds support for creating disabled event destinations

`wiki/stripe-index.md` → `wiki/concepts/stripe-event-destinations.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-create-disabled-event-destinations.md` → `raw/stripe-changelog-endive-2026-12-16-create-disabled-event-destinations-2026-12-29.md`

**For “Adds support for creating disabled event destinations”, which action or information is documented, who can use it and under what conditions?**

The December 16, 2026 Endive release note documents how Stripe API v2 integrators can set `status` to `disabled` on `V2.Core.EventDestination#create` before the endpoint is ready. Stripe makes no delivery attempts until the integrator enables the destination. Setting `enabled` or omitting `status` enables delivery immediately (lines 9–13, 21). For `2026-12-16.endive`, use the corresponding SDK release or send `Stripe-Version: 2026-12-16.endive` on direct requests. Upgrade the webhook endpoint API version and test the integration, including Connect if used (lines 69–74, 78–153).

PASS · Pass. Raw lines 9–13 and 21 establish the optional creation parameter, its values and delivery behavior for Stripe API v2 integrators. Lines 69–74 and 78–153 support the version, SDK, webhook and conditional Connect upgrade guidance.

**What is a consequential limit or exception in “Adds support for creating disabled event destinations” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

Under the December 16, 2026 Stripe API v2 release `2026-12-16.endive`, omitting `status` when creating an event destination still creates an enabled destination. The optional parameter leaves existing integrations unaffected. If the endpoint is unready, explicitly set `status` to `disabled` in the create request and enable the destination when ready. There are no delivery attempts until then (lines 9–13, 21). Use the corresponding SDK release or specify `Stripe-Version: 2026-12-16.endive` on direct API requests. The SDK upgrade instructions give a 72-hour window to roll back the API version after upgrading in Workbench (lines 69–74, 78–85, 89–151).

PASS · Pass. Raw lines 9–13 and 21 establish that omission creates an enabled destination and explicitly setting disabled prevents delivery attempts until enablement. Lines 69–74 and 78–151 support the version instructions and the SDK-specific Workbench rollback window.

## S2497 · Adds error results to Elements updates

`wiki/stripe-index.md` → `wiki/concepts/stripe-elements.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-elements-update-error-handling.md` → `raw/stripe-changelog-endive-2026-12-16-elements-update-error-handling-2026-12-29.md`

**For “Adds error results to Elements updates”, which action or information is documented, who can use it and under what conditions?**

The December 16, 2026 Endive release note documents how developers using Stripe.js `dahlia` or later can inspect the resolved `elements.update()` result for an optional `error` on handled API or session-validation failures. Success resolves with `{}`. Developers can also inspect `event.error` on `update-end`, including in earlier Stripe.js versions where the method returns `undefined` (lines 9–11). Invalid options can throw synchronously, and unexpected asynchronous failures can reject the Promise. Display an error or keep payment submission disabled when an update fails. Elements remain mounted, but options may have changed and the displayed amount may differ from the requested amount (lines 13–17).

PASS · Pass. Lines 9–11 establish the resolved result for handled API and session-validation failures in Stripe.js `dahlia` and later, the empty success object and the `update-end` fallback for earlier versions. Lines 13–17 support the additional failure and handling qualifications.

**What is a consequential limit or exception in “Adds error results to Elements updates” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

A failed `elements.update()` can leave options partially applied. The December 16, 2026 Endive release note warns Stripe.js developers that mounted Elements may display an amount different from the requested amount. Do not assume rollback. Display an error or keep payment submission disabled (line 17). For handled API and session-validation failures, inspect the resolved result’s `error` in Stripe.js `dahlia` and later or use `event.error` on `update-end`. Use the event in earlier versions because the method returns `undefined`. Also account for synchronous throws from invalid options and possible Promise rejection on unexpected asynchronous failures (lines 9–13).

PASS · Pass. Line 17 establishes that Elements remain mounted, options may have changed and neither rollback nor the displayed amount is guaranteed. It supports displaying an error or keeping submission disabled. Lines 9–13 support the version-specific checks, synchronous throws and possible Promise rejection.

## S2498 · Adds support for proof of registration when creating v1 Accounts

`wiki/stripe-index.md` → `wiki/concepts/stripe-connect-accounts.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-enable-proof-of-registration-submission-upon-account-creation.md` → `raw/stripe-changelog-endive-2026-12-16-enable-proof-of-registration-submission-upon-account-creation-2026-12-29.md`

**For “Adds support for proof of registration when creating v1 Accounts”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 capture of Stripe’s `2026-12-16.endive` release note documents how a Connect platform can submit a connected account’s proof of registration in the v1 `Account` creation request. Upload the document first and pass its `File` ID in `documents.proof_of_registration.files`. A signer still requires a subsequent account update. To use this version, upgrade to the corresponding SDK or send `Stripe-Version: 2026-12-16.endive` on direct requests (lines 1–2, 9–17, 73–78).

PASS · Pass. Raw lines 1–2, 5, 9–15 and 25 establish the capture date, version and creation flow. A Connect platform can upload the connected account’s proof first and pass its File ID in `documents.proof_of_registration.files` at creation. Lines 73–78 support the SDK and direct request guidance.

**What is a consequential limit or exception in “Adds support for proof of registration when creating v1 Accounts” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 29, 2026 capture of Stripe’s `2026-12-16.endive` release note says a Connect platform cannot supply `documents.proof_of_registration.signer.person` when creating a v1 connected `Account` because the `Person` does not yet exist. The platform can upload the document beforehand and include its `File` ID in `documents.proof_of_registration.files` at creation, but must update the `Account` afterward if a signer is needed (lines 1–2, 9–17, 25).

PASS · Pass. Raw lines 11 and 15–17 distinguish file submission from signer submission. The platform cannot provide `documents.proof_of_registration.signer.person` at creation because the Person does not yet exist. If a signer is needed, the platform must update the Account afterward.

## S2499 · Adds SEPA Instant network support for Global Payouts

`wiki/stripe-index.md` → `wiki/concepts/stripe-global-payouts.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-global-payouts-sepa-instant-network-support.md` → `raw/stripe-changelog-endive-2026-12-16-global-payouts-sepa-instant-network-support-2026-12-29.md`

**For “Adds SEPA Instant network support for Global Payouts”, which action or information is documented, who can use it and under what conditions?**

Stripe’s December 16, 2026 release note for `2026-12-16.endive` documents near-real-time Global Payouts to eligible EU recipients. The sender requests the SEPA Instant bank account capability when creating or updating a v2 `Account` with the `recipient` configuration, tracks its status through recipient capability events, then selects `sepa_instant` as the preferred network when creating an `OutboundPayment` or `PayoutIntent`. `PayoutIntent` fee estimates can include network fees (lines 9–15, 25–30). To adopt the version, upgrade the corresponding SDK or include `Stripe-Version: 2026-12-16.endive` on direct API requests, upgrade webhook endpoint versions and test the integration, including Connect if used (lines 103–108).

PASS · Pass. Lines 9–15 and 25–30 support the sender’s capability request, status tracking, preferred network selection and possible PayoutIntent network fees for eligible EU recipients. Lines 103–108 support the version upgrade and testing guidance.

**What is a consequential limit or exception in “Adds SEPA Instant network support for Global Payouts” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 16, 2026 `2026-12-16.endive` release note limits its near-real-time Global Payouts description to eligible EU recipients. The sender should configure the recipient’s v2 `Account` for SEPA Instant and track the requested capability through recipient capability events before choosing `sepa_instant` as the preferred network on an `OutboundPayment` or `PayoutIntent`. A network preference does not establish payout completion or guarantee an arrival time (lines 9–15, 25–30).

PASS · Pass. Lines 9–15 and 25–30 support the eligible EU recipient boundary and configuration before network selection. The documented preference and near-real-time description establish neither payout completion nor guaranteed arrival time.

## S2500 · Adds contract details to invoices, invoice items, and line items

`wiki/stripe-index.md` → `wiki/concepts/stripe-invoicing.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-invoice-parent-contract-details.md` → `raw/stripe-changelog-endive-2026-12-16-invoice-parent-contract-details-2026-12-29.md`

**For “Adds contract details to invoices, invoice items, and line items”, which action or information is documented, who can use it and under what conditions?**

Stripe’s December 16, 2026 API preview, captured December 29, 2026, documents how integrations can identify invoices, invoice items and line items generated by a contract. When `parent.type` is `contract_details`, read `parent.contract_details.contract` for the contract ID. Pass `contract` to `Invoice#create_preview` for the contract’s next invoice or filter `Invoice#list` by `contract` (lines 2, 9–15, 21–23, 31–32). Use the corresponding SDK version or, without an SDK, send `Stripe-Version: 2026-12-16.preview`. Upgrade webhook endpoint versions and test the integration, including Connect if used (lines 139–144).

PASS · Pass. Lines 9–15, 21–23 and 31–32 support identifying contract-generated objects, previewing the next invoice and filtering invoices by contract. Lines 139–144 establish the preview version, SDK or request-header instructions, webhook upgrade and conditional Connect testing.

**What is a consequential limit or exception in “Adds contract details to invoices, invoice items, and line items” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 16, 2026 Stripe API preview, captured December 29, 2026, removes the assumption that `subscription_details` is the only public `InvoiceItem.parent.type` value. Integrations using `2026-12-16.preview` must check `parent.type` before reading `parent.subscription_details`. If a contract generated the item, handle `contract_details` and read `parent.contract_details.contract` for its contract ID. Apply the new branch to contract-generated invoices and invoice line items wherever the integration switches on `parent.type` (lines 2, 9–13, 19–21, 40). Upgrade to the matching SDK or send `Stripe-Version: 2026-12-16.preview` without an SDK, update webhook endpoint versions and test, including Connect if used (lines 139–144).

PASS · Pass. Lines 9–13, 19–21 and 40 establish the expanded InvoiceItem.parent.type enum, the check before reading subscription details and the contract branch for all three object types. Lines 139–144 support the upgrade instructions. The chapter correctly limits the 72-hour rollback guidance to the SDK instructions on lines 148–223.

## S2501 · Adds a Radar free trial indicator to Payment Intents and Setup Intents

`wiki/stripe-index.md` → `wiki/concepts/stripe-radar.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-is-free-trial-radar-options.md` → `raw/stripe-changelog-endive-2026-12-16-is-free-trial-radar-options-2026-12-29.md`

**For “Adds a Radar free trial indicator to Payment Intents and Setup Intents”, which action or information is documented, who can use it and under what conditions?**

The December 16, 2026 Stripe release documents `radar_options.is_free_trial` for integrations creating or confirming a `PaymentIntent` or `SetupIntent` with API version `2026-12-16.endive`. Use the corresponding SDK or specify that version on direct API requests. If you use free trial abuse prevention, set `true` for trial starts so Radar can evaluate and potentially block transactions unlikely to produce a payment after the trial. Explicit `true` and `false` override inference. The latest explicit value persists if omitted, and Radar infers status only when no value has ever been set (lines 9–15, 23–24, 79–84).

PASS · Pass. Raw lines 9–15, 23–24 and 79–84 establish the API version, both Intent types, creation and confirmation, SDK or direct request guidance, and conditional abuse prevention advice. Blocking remains a possible outcome.

**What is a consequential limit or exception in “Adds a Radar free trial indicator to Payment Intents and Setup Intents” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

Under Stripe’s December 16, 2026 API version `2026-12-16.endive`, omitting `radar_options.is_free_trial` when confirming a `PaymentIntent` or `SetupIntent` preserves any value supplied at creation. To correct a trial designation, explicitly send `false` at confirmation. Radar uses the latest explicit value, including `false`, over subscription trial settings or metadata. It continues to infer trial status only if the integration has never set the parameter (lines 9–11, 23–24, 81).

PASS · Pass. Raw lines 9–11, 23–24 and 81 establish that omission preserves an earlier value, explicit false can correct a prior trial designation at confirmation, and inference continues only when no explicit value has ever been supplied.

## S2504 · Makes Terminal app deployment by API generally available

`wiki/stripe-index.md` → `wiki/concepts/stripe-terminal-apps-on-devices.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-launches-the-terminal-deploy-api-for-general-availability.md` → `raw/stripe-changelog-endive-2026-12-16-launches-the-terminal-deploy-api-for-general-availability-2026-12-29.md`

**For “Makes Terminal app deployment by API generally available”, which action or information is documented, who can use it and under what conditions?**

Stripe’s December 16, 2026 release note for `2026-12-16.endive` documents general availability of API deployment and removal of Android apps on compatible Terminal readers for users with Apps on Devices access. App versions are subject to review before deployment. Users can activate, pause and advance progressive deployments to reader groups. Review approval and successful reader deployment are separate webhook outcomes. Preview users no longer need the Deploy API beta flag, but still need Apps on Devices access. Dashboard deployment is unchanged (lines 9–16, 23–37).

PASS · Pass. Raw lines 9–16 and 23–37 support API deployment and removal on compatible readers, required Apps on Devices access, app review, progressive rollout controls, distinct review and deployment outcomes, removal of the preview flag and unchanged Dashboard deployment.

**What is a consequential limit or exception in “Makes Terminal app deployment by API generally available” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

Before upgrading a preview integration to Stripe’s December 16, 2026 release `2026-12-16.endive`, retain Apps on Devices access even though the Deploy API beta flag is no longer required. Check response parsing. Device Asset Versions always include `status`, so fixed validators must accept `awaiting_review`, `approved`, `rejected`, `archived`, `ready_for_upload`, `validating`, `failed` and `expired`. Deploy Plans always include `current_rollout_stage`. Older non-progressive plans without recorded stage statistics now include current stage data in both `current_rollout_stage` and `activated_rollout_stages`. Replace logic that identifies those plans by a missing current stage or an empty activated stage list (lines 37–40). Upgrade webhook endpoint versions and test the integration, including Connect where applicable (lines 275–280).

PASS · Pass. Raw lines 37–40 support all eight status values, the required current rollout stage and the revised identification logic for older non-progressive plans without recorded stage statistics. Lines 275–280 support webhook endpoint version upgrades and integration testing, including Connect when applicable.

## S2509 · Adds support for non-controlled connected accounts in the Accounts v2 API

`wiki/stripe-index.md` → `wiki/concepts/stripe-accounts-v2.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-non-controlled-accounts-in-accounts-v2.md` → `raw/stripe-changelog-endive-2026-12-16-non-controlled-accounts-in-accounts-v2-2026-12-29.md`

**For “Adds support for non-controlled connected accounts in the Accounts v2 API”, which action or information is documented, who can use it and under what conditions?**

The December 16, 2026 release note for `2026-12-16.endive`, captured December 29, says Accounts v2 list results now include previously excluded connected accounts that the platform doesn’t exclusively control. Platforms can retrieve these accounts and make limited updates. Check `defaults.responsibilities.application_controller` to identify whether the caller (`self`), another application (`other`) or no application (`null`) controls the account (lines 1–2, 9–15, 26). To adopt this version, upgrade the SDK or send `Stripe-Version: 2026-12-16.endive` without an SDK, upgrade webhook endpoint API versions and test the integration, including Connect if used (lines 114–121).

PASS · Pass. Lines 1–2, 9–15 and 26 establish the dated release, newly included accounts, platform retrieval, limited updates and caller-relative controller values. Lines 114–121 support the version upgrade and testing instructions.

**What is a consequential limit or exception in “Adds support for non-controlled connected accounts in the Accounts v2 API” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

For non-controlled connected accounts, the December 16, 2026 `2026-12-16.endive` release note captured December 29 says `v2.core.account.updated` omits change details. The receiving platform or app should retrieve the account through Accounts v2 to get its current state. The separate thin events `v2.core.account.connected` and `v2.core.account.disconnected` report when the account connects to or disconnects from that platform or app (lines 1–2, 9, 17–22).

PASS · Pass. Lines 9 and 17–22 establish that updates for non-controlled accounts omit change details and require retrieval for current state. The separate thin events report connection and disconnection from the platform or app.

## S2510 · Adds one-time Vipps payments

`wiki/stripe-index.md` → `wiki/concepts/stripe-payment-methods.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-one-time-vipps-payments-public-preview.md` → `raw/stripe-changelog-endive-2026-12-16-one-time-vipps-payments-public-preview-2026-12-29.md`

**For “Adds one-time Vipps payments”, which action or information is documented, who can use it and under what conditions?**

Stripe’s December 16, 2026 release note, captured December 29, documents a public preview for accepting one-time Vipps payments through Payment Intents, Checkout Sessions and Payment Links. Eligible businesses in Australia, Canada, all EEA countries except Iceland, Hong Kong, Japan, Singapore, Switzerland, the United Kingdom and the United States can use it. Listed currencies include `dkk`, `eur`, `gbp`, `nok`, `sek` and `usd`. All Connect charge types are supported. Set `type` to `vipps` when creating a `PaymentMethod` (lines 9–17). On `2026-12-16.preview`, one-time payments need no special preview header, and existing `vipps_preview=v1` integrations can keep it. Recurring payments remained in private preview. Contact your Stripe account team about access (lines 23–25).

PASS · Pass. Raw lines 1–9 and 11–17 establish the dated one-time Vipps public preview, supported integration paths, eligible business locations, Iceland exclusion, listed currencies, PaymentMethod type and Connect scope. Lines 23–25 support the recurring payment distinction and version-specific header guidance.

**What is a consequential limit or exception in “Adds one-time Vipps payments” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 16, 2026 Stripe release note captured December 29 limits the Vipps public preview to one-time payments. Businesses interested in recurring payments must pursue separate private preview access by contacting their Stripe account team (lines 21–23). For one-time payments on `2026-12-16.preview`, integrators can omit the special preview header or retain an existing `vipps_preview=v1` header (line 25). When upgrading without an SDK, still send `Stripe-Version: 2026-12-16.preview`. SDK users should upgrade to the corresponding SDK version. Upgrade webhook endpoint versions and test the integration, including Connect if used (lines 105–110).

PASS · Pass. Raw lines 21–25 distinguish recurring private preview access through the Stripe account team from one-time payments on `2026-12-16.preview` and preserve the existing header exception. Lines 105–110 support the separate SDK and REST upgrade instructions, webhook version updates and conditional Connect testing.

## S2511 · Adds external network token support for card payments

`wiki/stripe-index.md` → `wiki/concepts/stripe-network-tokens.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-opens-external-network-token-support-for-card-payments-to-public-preview.md` → `raw/stripe-changelog-endive-2026-12-16-opens-external-network-token-support-for-card-payments-to-public-preview-2026-12-29.md`

**For “Adds external network token support for card payments”, which action or information is documented, who can use it and under what conditions?**

Stripe’s December 16, 2026 release note, captured December 29, documents public preview support for businesses that vault Visa or Mastercard network tokens themselves or use a third-party vault. They can submit tokens through the API or SDKs without private preview access. Use the matching SDK or send `Stripe-Version: 2026-12-16.preview` on direct requests, upgrade webhook endpoint versions and test, including Connect if applicable (lines 2, 9, 25, 95–102, 106–179). When creating a `PaymentMethod`, pass the token details in `card.network_token` and supply `card.last4` if omitting the full card number. At charge time, use `payment_method_options.card.network_token` on a `PaymentIntent` or `SetupIntent` for the cryptogram and electronic commerce indicator (lines 11–17).

PASS · Pass. Lines 1–2, 9–17 and 25 establish the release and capture dates, supported networks, vault arrangements, access conditions and parameter paths. Lines 95–102 and 106–179 support the preview version, SDK upgrades, webhook version changes and testing instructions, including Connect when applicable.

**What is a consequential limit or exception in “Adds external network token support for card payments” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

In Stripe’s December 16, 2026 public preview (`2026-12-16.preview`), captured December 29, businesses submitting externally vaulted Visa or Mastercard tokens without the full card number must provide the underlying card’s last four digits in `card.last4` when creating a `PaymentMethod`. Stripe can’t derive those digits from the token and may display them to cardholders on invoices (lines 2, 9–13, 25, 99). If the business supplies both the token and full card number, Stripe tries the token first and falls back to the card number only for eligible decline codes. Check `Charge.payment_method_details.card.network_token` after payment to determine whether Stripe used the token (lines 19–21).

PASS · Pass. Lines 9–13 establish that businesses omitting the full card number must supply the underlying card’s last four digits in `card.last4` when creating a PaymentMethod. Lines 19–21 confirm token-first processing when both credentials are supplied, fallback only for eligible decline codes and the Charge field used to check token use after payment.

## S2512 · Adds an endpoint for creating Outbound Setup Intents from Financial Connections Accounts

`wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-outbound-setup-intents-create-from-financial-connections.md` → `raw/stripe-changelog-endive-2026-12-16-outbound-setup-intents-create-from-financial-connections-2026-12-29.md`

**For “Adds an endpoint for creating Outbound Setup Intents from Financial Connections Accounts”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 capture of Stripe’s `2026-12-16.preview` release note documents how integrators who use Financial Connections to collect and verify bank details can create an Outbound Setup Intent. Call `/v2/money_management/outbound_setup_intents/create_from_financial_connections` with the Financial Connections Account ID in `financial_connections_account`. Set `usage_intent` to `transfer` for transfer use or omit it for the `payment` default (lines 9–15, 23). Use the corresponding SDK version or send `Stripe-Version: 2026-12-16.preview` without an SDK. Upgrade webhook endpoint versions and test the integration, including Connect if used (lines 71–76).

PASS · Pass. Raw lines 9–15 and 23 establish who can create the Outbound Setup Intent, the endpoint and the Financial Connections Account ID parameter. Lines 71–76 support the preview version, SDK alternative, webhook upgrades and conditional Connect testing.

**What is a consequential limit or exception in “Adds an endpoint for creating Outbound Setup Intents from Financial Connections Accounts” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

Stripe’s `2026-12-16.preview` release note, captured December 29, 2026, specifies that omitting `usage_intent` defaults to `payment`. Integrators who collected and verified bank details through Financial Connections and intend to set up transfers should explicitly pass `usage_intent` as `transfer` alongside the Financial Connections Account ID in `financial_connections_account` when creating the Outbound Setup Intent (lines 9–15). Use the matching preview SDK or, without an SDK, send `Stripe-Version: 2026-12-16.preview` (lines 71–73).

PASS · Pass. Raw lines 9–15 establish that usage_intent defaults to payment when omitted and that integrators setting up transfers should explicitly specify transfer. Lines 71–73 support the matching SDK or preview request header.

## S2513 · Adds card testing and bot signals to the Payment Evaluations API

`wiki/stripe-index.md` → `wiki/concepts/stripe-radar.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-payment-evaluations-card-testing-and-bot-signals.md` → `raw/stripe-changelog-endive-2026-12-16-payment-evaluations-card-testing-and-bot-signals-2026-12-29.md`

**For “Adds card testing and bot signals to the Payment Evaluations API”, which action or information is documented, who can use it and under what conditions?**

The December 16, 2026 release note for `2026-12-16.endive`, captured December 29, documents how integrators can check for potential card testing and automated activity before sending payments to their processor. When creating a Payment Evaluation, include `card_testing` or `bot`, or both, alongside `fraudulent_payment` in `requested_signals`. Requesting `bot` additionally requires Radar Pro and a Radar Session in `client_device_metadata_details.radar_session`. The evaluation’s `signals` object contains the corresponding signal fields (lines 2, 9–15, 23–24, 81).

PASS · Question one passes. Lines 9–15 and 23–24 document how integrators request signals before sending payments to a processor, the required `fraudulent_payment` signal and the additional Radar Pro and Radar Session conditions for `bot`. Lines 2 and 81 confirm the capture date and API version.

**What is a consequential limit or exception in “Adds card testing and bot signals to the Payment Evaluations API” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

For `2026-12-16.endive`, the December 16, 2026 release note captured December 29 requires integrators requesting either new signal to include `fraudulent_payment` in `requested_signals` when creating a Payment Evaluation. Request `bot` only if you have Radar Pro and supply a Radar Session in `client_device_metadata_details.radar_session`. The note attaches those two additional conditions specifically to `bot`. To adopt this version, upgrade the corresponding SDK or send `Stripe-Version: 2026-12-16.endive` on direct requests, update webhook endpoint versions and test the integration, including Connect if used (lines 2, 11, 23–24, 79–84).

PASS · Question two passes. Line 11 requires `fraudulent_payment` with either new signal and specifically requires Radar Pro and `client_device_metadata_details.radar_session` for `bot`. Lines 79–84 support the SDK or direct request upgrade steps, webhook version update and testing, including Connect when used.

## S2514 · Adds failure details to payment records and payment attempt records

`wiki/stripe-index.md` → `wiki/concepts/stripe-payment-records.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-payment-record-failure-details.md` → `raw/stripe-changelog-endive-2026-12-16-payment-record-failure-details-2026-12-29.md`

**For “Adds failure details to payment records and payment attempt records”, which action or information is documented, who can use it and under what conditions?**

Stripe’s December 16, 2026 release note, captured December 29, 2026, documents how developers using `2026-12-16.preview` can inspect `PaymentAttemptRecord.failure_details` to diagnose individual failures, including Off-Session Payments API attempts. `PaymentRecord.failure_details` reflects only the latest attempt. If an attempt didn’t fail, its details are null or omitted. Use `code` as the primary reason and `decline_code` when available (lines 1–2, 9–20, 28). Upgrade to the corresponding SDK or send `Stripe-Version: 2026-12-16.preview` without an SDK. Update webhook endpoint versions and test the integration, including Connect if used (lines 76–81, 85–158).

PASS · Pass. Lines 9–20 and 28 support developer access to failure details for individual attempts, including Off-Session Payments API attempts, and the latest-attempt scope of PaymentRecord. Lines 76–81 and 85–158 support the preview version and upgrade instructions.

**What is a consequential limit or exception in “Adds failure details to payment records and payment attempt records” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

In Stripe’s December 16, 2026 `2026-12-16.preview` release note, captured December 29, 2026, a successful retry leaves `PaymentRecord.failure_details` null or omitted because it reflects the latest attempt. Developers investigating an earlier failure should read that attempt’s `PaymentAttemptRecord.failure_details`, which retains the failure. Use `code` as the primary reason because `decline_code` can be absent even for a card decline (lines 1–2, 9–16, 20, 28). The preview instructions specify the corresponding SDK or, without an SDK, `Stripe-Version: 2026-12-16.preview` (lines 76–78).

PASS · Pass. Lines 9–16 and 20 support inspecting the earlier PaymentAttemptRecord after a successful retry and using code as the primary reason because decline_code can be absent even for card declines. Lines 76–78 confirm the preview version and SDK or request-header instructions.

## S2515 · Makes Pix bank transaction and QR code properties generally available

`wiki/stripe-index.md` → `wiki/concepts/stripe-pix.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-pix-payment-details-qr-code-preview-removal.md` → `raw/stripe-changelog-endive-2026-12-16-pix-payment-details-qr-code-preview-removal-2026-12-29.md`

**For “Makes Pix bank transaction and QR code properties generally available”, which action or information is documented, who can use it and under what conditions?**

The December 16, 2026 `2026-12-16.endive` release documents general availability for developers reading Pix payment responses. It marks `payment_method_details.pix.bank_transaction_id` as required on `Charge`, `PaymentAttemptRecord` and `PaymentRecord`, along with `data`, `expires_at`, `hosted_instructions_url`, `image_url_png` and `image_url_svg` under `PaymentIntent.next_action.pix_display_qr_code`. Existing preview users need no integration changes. Ruby, Python, PHP and Node.js users can omit presence checks for these properties. Java, Go and .NET SDKs are unaffected (lines 7–22, 26–66, 70–74).

PASS · Pass. Lines 7–30 establish general availability for Pix payments, the three bank transaction ID paths, the five PaymentIntent QR code fields and the existing preview-user exception. Lines 32–66 confirm the SDK distinctions. Line 74 confirms the API version.

**What is a consequential limit or exception in “Makes Pix bank transaction and QR code properties generally available” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 16, 2026 `2026-12-16.endive` change concerns Pix response fields. It adds no request inputs. Only the Ruby, Python, PHP and Node.js SDKs change these types from optional to required. Java, Go and .NET are unaffected, and existing preview users need no integration changes (lines 9–22, 26–66). Developers adopting this API version should upgrade the corresponding SDK or send `Stripe-Version: 2026-12-16.endive` without an SDK, upgrade webhook endpoint versions and test, including Connect if used. The SDK instructions allow rollback for 72 hours after the Workbench upgrade (lines 68–88, 92–154).

PASS · Pass. Lines 9–22 and 26–66 establish the response-field changes and distinguish Ruby, Python, PHP and Node.js from unaffected Java, Go and .NET SDKs. Lines 68–154 support the upgrade instructions, conditional Connect testing and 72-hour Workbench rollback window in the SDK instructions.

## S2517 · Adds settlement currency management to the Balance Settings API

`wiki/stripe-index.md` → `wiki/concepts/stripe-payouts.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-settlement-currency-management-via-balance-settings-ga.md` → `raw/stripe-changelog-endive-2026-12-16-settlement-currency-management-via-balance-settings-ga-2026-12-29.md`

**For “Adds settlement currency management to the Balance Settings API”, which action or information is documented, who can use it and under what conditions?**

The December 16, 2026 `2026-12-16.endive` release documents how you can view and update settlement currencies for your own account and how Connect platforms can do so for connected accounts. Update `payments.settlement_currencies` through Balance Settings. The API returns each currency’s status and `payments.default_settlement_currency`. A platform can enable additional currencies without adding a bank account, but the connected account still needs one to receive payouts (lines 9–15, 25–26). Use the corresponding SDK version or send `Stripe-Version: 2026-12-16.endive` on direct requests, upgrade webhook endpoint versions and test the integration, including Connect where applicable (lines 81–86).

PASS · Pass. Lines 9–15 and 25–26 establish own-account and connected-account scope, the writable settlement currency field and the returned default currency and statuses. Lines 81–86 support the version and integration upgrade instructions.

**What is a consequential limit or exception in “Adds settlement currency management to the Balance Settings API” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

Under the December 16, 2026 `2026-12-16.endive` Balance Settings release, a Connect platform can enable additional settlement currencies on a connected account through `payments.settlement_currencies` without adding a bank account. The connected account still needs a bank account to receive payouts. Add one if the account lacks a payout bank account, even when the settlement currency is already enabled (lines 9, 13–15, 25–26).

PASS · Pass. Lines 9, 13–15 and 25–26 establish that a platform can enable additional settlement currencies for a connected account without adding a bank account. The account still requires a bank account to receive payouts, and the answer explains how to meet that prerequisite.

## S2518 · Adds support for revising subscription invoices

`wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-invoices.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-subscription-invoice-revisions.md` → `raw/stripe-changelog-endive-2026-12-16-subscription-invoice-revisions-2026-12-29.md`

**For “Adds support for revising subscription invoices”, which action or information is documented, who can use it and under what conditions?**

The December 16, 2026 Endive release note says users with accounts eligible for the public preview can revise finalized subscription invoices in the Dashboard or through the Invoices API. To create a draft revision through the API, pass `from_invoice` when creating an invoice. The note links to `2026-12-16.preview`, but users whose API version already supports `from_invoice` need no upgrade (lines 9 and 13).

PASS · Pass. What’s new, line 9, identifies eligible accounts, finalized subscription invoices and both revision channels. Impact, line 13, confirms how to create a draft revision with `from_invoice` and when no API upgrade is needed.

**What is a consequential limit or exception in “Adds support for revising subscription invoices” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 16, 2026 Endive release note limits revisions of finalized subscription invoices to accounts eligible for the public preview. Check the linked Edit subscription invoices guide for eligibility and limitations. Although the parameter reference uses `2026-12-16.preview`, you can keep your existing API version if it already supports `from_invoice`. Pass that parameter when creating an invoice to create a draft revision (lines 9 and 13).

PASS · Pass. Lines 9 and 13 establish the public preview eligibility boundary, direct readers to Edit subscription invoices for eligibility and limitations, and distinguish the linked `2026-12-16.preview` reference from the upgrade exception for versions already supporting `from_invoice`.

## S2519 · Adds an error code for invalid billing cycle anchor timestamp

`wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-subscriptions-billing-cycle-anchor-timestamp-error.md` → `raw/stripe-changelog-endive-2026-12-16-subscriptions-billing-cycle-anchor-timestamp-error-2026-12-29.md`

**For “Adds an error code for invalid billing cycle anchor timestamp”, which action or information is documented, who can use it and under what conditions?**

The December 16, 2026 Stripe API release `2026-12-16.endive`, captured December 29, documents `billing_cycle_anchor_invalid_timestamp` for integrations that update a subscription’s `billing_cycle_anchor` to a timestamp more than one price interval from the current time. Developers can check `error.code` in the update response. The code can also appear when creating an invoice preview. The release documents error handling without establishing account eligibility for timestamp resets (lines 2, 9–17, 65–72).

PASS · Pass. Raw lines 2, 9–15 and 65–72 support the capture date, API version, affected integrations, subscription update trigger, error.code check and possible invoice preview error. The answer makes no account eligibility claim.

**What is a consequential limit or exception in “Adds an error code for invalid billing cycle anchor timestamp” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

In Stripe API `2026-12-16.endive`, the December 16, 2026 release note captured December 29 specifies a distance of more than one price interval from the current time as the trigger for `billing_cycle_anchor_invalid_timestamp` on subscription updates. If your integration sets `billing_cycle_anchor`, check the update response’s `error.code`. Retrying with a timestamp within one price interval is an example of recovery, with no guarantee that the timestamp meets all validity rules. The note points to the billing-period reset guide for those rules (lines 2, 9–17, 69).

PASS · Pass. Raw lines 9–17 and 69 support the versioned threshold of more than one price interval from the current time, the update response check and retrying within one interval as an example. The answer correctly leaves further timestamp validity rules to the linked guide.

## S2522 · Makes Terminal server-driven surcharging available in public preview

`wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-terminal-server-driven-surcharging-preview.md` → `raw/stripe-changelog-endive-2026-12-16-terminal-server-driven-surcharging-preview-2026-12-29.md`

**For “Makes Terminal server-driven surcharging available in public preview”, which action or information is documented, who can use it and under what conditions?**

The December 16, 2026 release note describes a public preview of surcharging for Stripe Terminal server-driven integrations, previously limited to private-preview accounts. Developers who want to try it use the corresponding preview SDK or send `Stripe-Version: 2026-12-16.preview` without an SDK, upgrade webhook endpoint versions and test, including Connect where applicable. No action is needed otherwise (lines 9, 22, 109–114). During card collection, developers can provide `collect_config.surcharge_notice`. After collection, check the Reader’s `action.collect_payment_method.surcharge.status` and `action.collect_payment_method.surcharge.maximum_amount` for that PaymentMethod. At confirmation, set `confirm_config.surcharge.amount` and configure `confirm_config.surcharge.consent`. Private-preview users should replace `confirm_config.amount_surcharge` with the new amount field (lines 13–15, 24–26).

PASS · Question one passes. Lines 9–15 and 22–26 establish the public preview, optional adoption, collection and confirmation fields, and private-preview migration. Lines 109–114 support the API version, SDK alternative, webhook upgrades and testing conditions.

**What is a consequential limit or exception in “Makes Terminal server-driven surcharging available in public preview” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

In the December 16, 2026 Terminal server-driven public preview for `2026-12-16.preview`, integrations receive `currency` only when surcharge data is present. After collection or confirmation, read `action.collect_payment_method.currency` or `action.confirm_payment_intent.currency` respectively on the Reader. The `terminal.reader.action_updated` and `terminal.reader.action_succeeded` events also carry the currency. If the Reader action’s PaymentIntent belongs to a connected account, Stripe omits the currency from these results. Retrieve the PaymentIntent separately and read its currency, as private-preview integrations previously did for all surcharges (lines 16–18, 22–27, 109–112).

PASS · Question two passes. Lines 16–18 and 27 establish when currency appears on the Reader and in webhook events, when it is omitted and why connected-account PaymentIntents require separate retrieval. Lines 9 and 109–112 establish the preview scope and version.

## S2523 · Adds reject and unreject methods to Accounts v2

`wiki/stripe-index.md` → `wiki/concepts/stripe-accounts-v2.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-v2-reject-unreject-apis.md` → `raw/stripe-changelog-endive-2026-12-16-v2-reject-unreject-apis-2026-12-29.md`

**For “Adds reject and unreject methods to Accounts v2”, which action or information is documented, who can use it and under what conditions?**

The December 16, 2026 `2026-12-16.endive` release documents Accounts v2 `Reject` for platforms responsible for losses on their connected accounts. Rejection stops the account from accepting payments and moving money out of its balance. The platform can still update it and can preserve Stripe balance payouts by including `preserve_operations` set to `["payouts"]` on every `Reject` call, subject to other payout restrictions. Global Payouts recipients without the `merchant` configuration cannot be rejected. The release adds the Account `rejection` property and lets the platform use `Unreject` to reverse its own v1 or v2 rejection while Stripe restrictions remain in force (lines 9–15). Existing v1 `Reject` integrations need no change. To adopt the release, use the corresponding SDK or specify `Stripe-Version: 2026-12-16.endive` without an SDK, upgrade webhook endpoint versions and test the integration, including Connect where applicable (lines 19, 105–112).

PASS · Pass. Question one preserves the platform’s loss responsibility, rejection effects, payout option, Global Payouts exclusion and scope of reversal. Raw lines 9–15 establish these conditions, line 19 confirms v1 continuity and lines 105–112 support the version and upgrade instructions.

**What is a consequential limit or exception in “Adds reject and unreject methods to Accounts v2” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

Under the December 16, 2026 `2026-12-16.endive` Accounts v2 release, a platform responsible for connected-account losses must repeat `preserve_operations` with `["payouts"]` on every `Reject` call if it wants Stripe balance payouts to remain enabled. Calling `Reject` again replaces the previous `reason` and `preserve_operations` values, even when the platform only intends to change the reason. Other payout restrictions still apply (lines 9, 12–13). The platform cannot reject Global Payouts recipients without the `merchant` configuration. It can use `Unreject` to reverse its own v1 or v2 rejection, but Stripe-imposed restrictions remain in place (lines 14–15). Existing v1 `Reject` integrations need no migration (line 19).

PASS · Pass. Question two correctly explains that each Reject call replaces both values and that preserving Stripe balance payouts requires repeating the option every time. Other payout restrictions remain. Raw lines 9 and 12–15 support the eligibility and reversal limits, and line 19 confirms that migration is optional.

## S3301 · Stripe.js reference

`wiki/stripe-index.md` → `wiki/concepts/stripe-elements.md` → `wiki/sources/source-stripe-js.md` → `raw/stripe-js-2026-12-29.md`

**For “Stripe.js reference”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference guides web developers collecting customer details and confirming payments or setups. Load the hosted script from `https://js.stripe.com`, await execution and initialize with a publishable key. Only Connect uses `stripeAccount` to act for a connected account. Only v3 permits API version overrides (lines 9–80). For deferred Payment and Express Checkout Elements, supply `mode` and `currency`, include `amount` for payment or subscription and omit it for setup. Use up to eight minor-unit digits with a USD 0.50 equivalent minimum, allowing zero for subscription trials or coupons. Await `elements.submit()` (lines 224–239, 1152–1158). From `dahlia`, inspect the resolved `elements.update()` result for handled API and session-validation errors. `update-end` also exposes these errors on earlier versions where the method returns `undefined`. Invalid options can throw synchronously and unexpected failures can reject the Promise. Elements remain mounted after failure but some options may have changed (lines 717–722, 1130–1144 and December 16 changelog, lines 9–17). Deferred `confirmPayment` and `confirmSetup` need Elements and the matching Intent secret. Both redirect after success by default. With `if_required`, handle redirects separately from successful non-redirect results of `{paymentIntent}` or `{setupIntent}` (lines 11182–11243, 14608–14653). Before JavaScript or React Checkout Session confirmation, read and display `total.total.amount` or all three of `total.total.minorUnitsAmount`, `currency` and `minorUnitsAmountDivisor` or confirmation throws. Check `canConfirm`, which from `endive` also excludes pending updates and ongoing confirmation. Check `status.paymentStatus` on completion because processing can continue (lines 3822–3845, 3973–3974, 4396–4407, 6979–6986). Private-preview compact form navigation requires a nonnegative change-event view index with `canNavigate` true (lines 5331–5341).

PASS · Question one passes. December lines 9–80, 224–239, 1152–1158, 11182–11243 and 14608–14653 establish browser initialization, deferred collection and Intent confirmation requirements. Lines 717–722 and 1130–1144, together with companion lines 9–17, support the version-specific update results, event alternative and failure qualifications. Lines 3822–3845, 3973–3974, 4396–4407 and 5331–5341 support Checkout readiness, payment status and private-preview navigation conditions.

**What changed from November 7 to December 29 in “Stripe.js reference”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

November 7, 2026 described `elements.update()` resolving after all rendered Elements applied changes and showed `handler()`. December 29 documents a result object from `dahlia` and `handler(event)`. Check either for handled API and session-validation errors. Earlier versions return `undefined` but support `update-end` error handling. Success gives an empty object. Invalid options can throw synchronously, unexpected failures can reject the Promise and mounted Elements may retain partial changes (November 719–722, 1150–1161, December 717–722, 1130–1144 and December 16 changelog, lines 9–17). Deferred Payment and Express Checkout still require payment and subscription amounts but explicitly exclude setup amounts. Payment Element adds `auto` layout. Express Checkout’s zero `maxRows` changes from unlimited wording to one row with automatic overflow (November 233, 1219, 1993–1996, December 233, 1188, 1964–1967). Embedded Checkout now specifies exactly one secret source and adds `never` alongside `if_required` for `onComplete`. Private-preview compact `setView()` changes from positive `enabled` indexes to nonnegative `canNavigate` indexes (November 3351–3358, 5230–5240, December 3353–3364, 5331–5341). Checkout now requires enabled phone collection for phone inputs. Clear earlier updates with `null` before relying on one mounted phone-collecting Address Element or confirmation fails. Omit the confirmation phone option there. Express Checkout still uses the wallet. JavaScript and React Checkout confirmation still throw unless developers read and display `total.total.amount` or all three of `total.total.minorUnitsAmount`, `currency` and `minorUnitsAmountDivisor` (November 3714, 3828–3835, 3857, 6749–6756, December 3720–3724, 3838–3845, 3867–3869, 4777–4784, 6979–6986). React now documents immediate children with nullable hooks and instance-based `onReady` except for Express Checkout’s event payload (November 7050, 7165, 8877, 9399, December 7282, 7398, 9245, 9765). Boleto replaces private-beta manual handling with automatic voucher display unless opted out. Customer Balance still requires `handleActions: false`. Insufficient balance without funding now explicitly yields `payment_intent_customer_balance_insufficient_funds` with `requires_payment_method` in `error.payment_intent`. Funding moves under `data.payment_method_options.customer_balance`. Previously listed `id_bank_account` remains only in conditional instructions, leaving support unresolved (November 11745–11749, 11826–11882, December 12115–12120, 12197–12255). Setup microdeposit failure changes from `payment_intent.payment_failed` to `setup_intent.setup_failed` for `requires_action` with `verify_with_microdeposits`. Immediate errors remain possible. December replaces legacy support assurances with `dahlia` card and FPX errors and specifies the Button Element cutoff at `endive` or React Stripe.js 7.0.0. Migrate to Express Checkout (November 15522–15526, 16693, 16804, 16915, 16992, 17068, 17095, December 15864–15868, 17049, 17160, 17271, 17348, 17424, 17451). These edits do not establish a December rollout or live eligibility.

PASS · Question two passes. November lines 719–722 and 1150–1161 versus December lines 717–722 and 1130–1144 establish the revised update contract. Companion lines 9–17 confirm earlier-version event handling and partial changes after failure. The comparisons for embedded Checkout, phone collection, React callbacks, Boleto, Customer Balance, setup verification and legacy methods match the cited passages. December lines 12240–12253 preserve the unresolved Indonesian funding discrepancy. The answer correctly avoids inferring rollout dates or live eligibility.

## S3311 · Supported locales

`wiki/stripe-index.md` → `wiki/concepts/stripe-elements.md` → `wiki/sources/source-stripe-js-appendix-supported-locales.md` → `raw/stripe-js-appendix-supported-locales-2026-12-29.md`

**For “Supported locales”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js appendix lets developers look up which language tags to use when configuring Elements or Checkout. Both products list `auto` for Stripe to detect the browser locale and mark Arabic (`ar`) and Hebrew (`he`) as supported (L7–12, L27). For Brazilian Portuguese in Elements, use `pt-BR` because `pt` displays European Portuguese there. In Checkout, `pt` displays Brazilian Portuguese (L41–42, L55).

PASS · Pass. December 29 L7–12, L27, L41–42 and L55 support developer configuration, browser locale detection, Arabic and Hebrew support in both products, and the distinction between `pt` and `pt-BR` in Elements and Checkout.

**What changed from November 7 to December 29 in “Supported locales”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe labeled both `pt` and `pt-BR` as Portuguese (Brazil) for Elements and Checkout (L41–42). On December 29, 2026, the table labeled `pt` simply Portuguese and clarified that it displays European Portuguese in Elements and Brazilian Portuguese in Checkout. Developers targeting Brazilian Portuguese in Elements should use `pt-BR`, which retained its label and support marks (L41–42, L55). Arabic and Hebrew had Elements marks and blank Checkout cells on November 7 (L12, L27). December 29 marks both languages for both products (L12, L27). The Filipino label corrected “Philipines” to “Philippines” with unchanged support marks (both dates L24). The captures document revised guidance and support markings without establishing a rollout date or a runtime change.

PASS · Pass. Both captures L12, L24, L27 and L41–42 confirm the changed Checkout marks, corrected Filipino spelling and revised Portuguese label. December 29 L55 establishes the product-specific guidance. The answer correctly avoids inferring a rollout date or runtime change.

## S3322 · Set the view on the embedded form

`wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-js-custom-checkout-checkout-form-set-view.md` → `raw/stripe-js-custom-checkout-checkout-form-set-view-2026-12-29.md`

**For “Set the view on the embedded form”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference documents `checkoutForm.setView(viewIndex)` for developers with access to the private-preview compact layout. The method sets the embedded form’s active view only when `options[layout]` is `'compact'` (lines 7–10). Choose a nonnegative integer index from the `views` array in the form’s `change` event. Index zero is valid if that entry has `canNavigate: true`, as required for every target view (lines 12–15).

PASS · Pass. December 29 lines 7–10 establish that developers need access to the private-preview compact layout to set the embedded form’s active view. Lines 12–15 require a nonnegative index into the change event’s views array and canNavigate: true on the target, including index zero.

**What changed from November 7 to December 29 in “Set the view on the embedded form”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe.js documented a positive integer index into the embedded form’s `change` event `views` array and required `enabled: true` on the target (lines 12–15). On December 29, 2026, it documented a nonnegative integer index and required `canNavigate: true` (lines 12–15). Developers selecting a view with `checkoutForm.setView()` should allow index zero and check the target’s `canNavigate` flag. Both references limit the method to `options[layout]` set to `'compact'`, a private preview (lines 7–10 in both captures). The edit does not establish an SDK rollout date or removal of the `enabled` field.

PASS · Pass. November 7 lines 12–15 specify a positive integer and enabled: true. December 29 lines 12–15 specify a nonnegative integer and canNavigate: true. Both captures retain the signature and compact-only private-preview restriction at lines 7–10. The answer correctly distinguishes the documented change from an SDK rollout or removal of enabled.

## S3325 · Create a Billing Address Element

`wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-js-custom-checkout-create-billing-address-element.md` → `raw/stripe-js-custom-checkout-create-billing-address-element-2026-12-29.md`

**For “Create a Billing Address Element”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference documents `checkout.createBillingAddressElement(options?: object)` for developers creating a Billing Address Element in web Checkout. The first saved contact is selected automatically, and the name field defaults to a full name (lines 7–14 and 31–36). To display a required phone field, enable `phone_number_collection.enabled` on the Checkout Session and set `fields.phone` to `always`. The default `auto` and `never` both hide it. Omit `validation.phone.required` on creation and update. Only one Address Element can collect a number at a time. When it is mounted and collecting the number, Checkout uses its value automatically, so do not also call `updatePhoneNumber` or supply `phoneNumber` to `confirm` (lines 57–64). Autocomplete defaults to `automatic`. Stripe provides a Google Maps key in certain countries if the Payment Element is mounted in the same Elements group in a single-page application or the Address Element is used in an active Link session. Use `disabled` to opt out. Only `google_maps_api` mode requires your own `apiKey`, used only when Stripe’s key is unavailable. Autocomplete users must comply with the Google Maps Platform Acceptable Use Policy or Stripe may disable autocomplete or take other action (lines 37–56).

PASS · Pass. December 29 lines 7–14 and 31–36 support the Stripe.js factory, optional argument and display defaults. Lines 37–56 support the autocomplete conditions, key fallback and policy warning. Lines 57–64 establish the Session prerequisite, phone visibility, required field, single collector and restrictions on competing phone sources and validation.

**What changed from November 7 to December 29 in “Create a Billing Address Element”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the Stripe.js Billing Address Element reference described `phone` as saved contact data but did not document a phone field control (lines 29–30 and 53–58). On December 29, 2026, it added `fields.phone`. Developers must set it to `always` and enable `phone_number_collection.enabled` on the Checkout Session to display a required phone field. The default `auto` and `never` hide it. Omit `validation.phone.required` when creating or updating the Element. Only one Address Element may collect the number at a time. While it is mounted and collecting the number, Checkout uses that value automatically, so do not also call `updatePhoneNumber` or pass `phoneNumber` to `confirm` (December 29, lines 57–64). Both captures retain the optional factory argument, full-name default and conditional autocomplete support, including the own-key fallback and Google Maps policy obligations (both dates, lines 7–12 and 31–56). The new instructions clarify how to avoid competing phone sources. They do not establish when support became available or identify a minimum SDK version.

PASS · Pass. November 7 lines 29–30 and 53–58 distinguish saved contact data from the phone controls added on December 29 at lines 57–64. Both captures retain the factory signature and display and autocomplete rules at lines 7–12 and 31–56. The answer explains the practical effect without inferring a rollout date or minimum SDK version.

## S3328 · Create an Express Checkout Element

`wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-express-checkout-element.md` → `raw/stripe-js-custom-checkout-create-express-checkout-element-2026-12-29.md`

**For “Create an Express Checkout Element”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference documents `checkout.createExpressCheckoutElement(options?: object)` for developers using the Checkout Elements browser SDK. It creates an Express Checkout Element with optional initialization settings (lines 7–12). The default `maxRows: 0` with `overflow: 'auto'` renders one row and moves remaining buttons into the menu. To display every eligible button without a menu, set `overflow: 'never'` and leave `maxRows` omitted or at `0`. A positive row limit is incompatible with `never` (lines 33–42). Stripe merges `paymentMethods`, including the listed `klarna` option, with Dashboard and Checkout Session availability rules. Apple Pay and Google Pay `always` require a supported platform, and non-Safari desktop Apple Pay requires `always` (lines 49–71). Creating the Element does not confirm a payment.

PASS · Pass. December lines 7–12 establish creation with optional settings. Lines 33–42 support the default single row, overflow behavior and positive row limit restriction. Lines 49–71 support the payment method settings, availability conditions and wallet platform qualifications. Creation does not establish payment completion.

**What changed from November 7 to December 29 in “Create an Express Checkout Element”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the Stripe.js Checkout Elements creation reference described `maxRows: 0` as unlimited. On December 29, 2026, it says that `0` renders one row with the default `overflow: 'auto'`, with remaining buttons in the menu. Developers who want every eligible button visible should set `overflow: 'never'` and omit `maxRows` or keep it at `0`. Both captures prohibit a positive `maxRows` with `never` and describe `maxColumns: 0` as unlimited (both lines 36–42). December also lists `klarna` under `paymentMethods`, where November omitted it. Both retain Dashboard and Checkout Session availability rules (November lines 49–70, December lines 49–71) and already document Klarna styling (both lines 17–32). These documentation changes identify no SDK release, runtime transition date or new account eligibility.

PASS · Pass. Both captures at lines 36–42 distinguish November's unlimited default rows from December's single row with automatic overflow while retaining the column default and incompatible settings. November lines 49–70 and December lines 49–71 establish the added Klarna listing. Both lines 17–32 already document Klarna styling. The comparison correctly avoids inferring a release, runtime transition or new eligibility.

## S3329 · Create an embedded form

`wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-js-custom-checkout-create-form.md` → `raw/stripe-js-custom-checkout-create-form-2026-12-29.md`

**For “Create an embedded form”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference directs browser developers to call `initCheckoutFormSdk` first, then `checkoutFormSdk.createForm()` with optional settings to create an embedded form. `expanded` is single-step, multi-step `compact` requires private preview access, and Stripe chooses the layout when omitted (lines 7–16). Developers can configure Klarna display through `expressCheckout.paymentMethods.klarna` and styling through `expressCheckout.buttonTheme.klarna`. The form merges display preferences with Dashboard and Checkout Session defaults, so listing Klarna does not guarantee it appears (lines 52–65 and 84–86). Apple Pay on non-Safari desktop browsers requires `paymentMethods.applePay` set to `always` within `expressCheckout` (lines 67–76).

PASS · Pass. December 29 lines 7–16 establish initialization, optional creation settings and the compact private preview. Lines 52–65 and 84–86 distinguish Klarna styling from display configuration and preserve Dashboard and Checkout Session conditions. Lines 67–76 support the Apple Pay browser restriction.

**What changed from November 7 to December 29 in “Create an embedded form”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the Stripe.js `createForm()` reference listed `klarna` under `expressCheckout.buttonTheme` but omitted it from `expressCheckout.paymentMethods` (lines 58–65 and 77–86). On December 29, 2026, it retained the styling option and added `klarna` to the payment method list (lines 58–65 and 77–87, especially line 84). Developers using the initialized Checkout Form SDK now have a documented setting for Klarna display separate from button styling. Both dates retain the same initialization prerequisite and merge display preferences with Dashboard and Checkout Session logic (lines 7–9 and 65 in both captures). The edit establishes no SDK version cutoff, change to defaults, merchant eligibility or guaranteed display.

PASS · Pass. November 7 lines 58–65 and 77–86 list Klarna only under buttonTheme. December 29 lines 58–65 and 77–87 retain that entry and add paymentMethods.klarna at line 84. Lines 7–9 and 65 remain unchanged. The answer correctly avoids inferring rollout, eligibility, changed defaults or guaranteed display.

## S3331 · Create a Shipping Address Element

`wiki/stripe-index.md` → `raw/stripe-js-custom-checkout-create-shipping-address-element-2026-12-29.md`

**For “Create a Shipping Address Element”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference documents how a web Checkout Elements integration creates a Shipping Address Element with `checkout.createShippingAddressElement(options?: object)` and configures saved contacts, name display and autocomplete (lines 7–56). To collect the customer’s phone number, enable `phone_number_collection.enabled` on the Checkout Session and set `fields.phone` to `always`. The displayed field is required. The default `auto` and `never` both hide it. Only one Address Element may collect a phone number at a time. While it is mounted and collecting the number, Checkout uses its value automatically. Do not also call `updatePhoneNumber` or pass `phoneNumber` to `confirm`. Omit `validation.phone.required` when creating or updating the Element (lines 57–64).

PASS · Pass. December 29 lines 7–56 support the factory signature and configuration options. Lines 57–64 establish the Session prerequisite, phone display modes, required field, single collector, automatic value use, conflicting phone inputs and validation restriction. All three quotes match lines 9, 60 and 62.

**What changed from November 7 to December 29 in “Create a Shipping Address Element”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the factory documented a saved contact’s `phone` property (lines 29–30) and went directly from autocomplete options to the example (lines 54–62). On December 29, 2026, the contact property remained unchanged (lines 29–30), and lines 57–64 added `fields.phone`. The default `auto` and `never` hide the field. `always` displays a required field and requires `phone_number_collection.enabled` to be true on the Checkout Session. Only one Address Element may collect the number at a time. When that Element is mounted and collecting it, Checkout uses its value automatically. Do not also call `updatePhoneNumber` or pass `phoneNumber` to `confirm`, and omit `validation.phone.required` on creation and update. The edit documents how to avoid competing phone sources. It establishes no runtime rollout date or SDK version boundary.

PASS · Pass. Both captures retain the saved contact’s phone property at lines 29–30. November 7 lines 54–62 proceed from autocomplete to the example. December 29 lines 57–64 add the phone field controls and collection restrictions. The answer correctly limits the change to documented guidance without inferring rollout timing or an SDK version boundary.

## S3335 · Available payment methods change event

`wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-js-custom-checkout-element-events-on-availablepaymentmethodschange.md` → `raw/stripe-js-custom-checkout-element-events-on-availablepaymentmethodschange-2026-12-29.md`

**For “Available payment methods change event”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js Checkout reference documents how developers can register an `availablepaymentmethodschange` handler with `element.on` on `paymentElement` or `expressCheckoutElement`. The event fires on initial render and when the set of available payment methods changes (lines 7–10).

PASS · Pass. Raw lines 7–10 establish handler registration through `element.on`, support for `paymentElement` and `expressCheckoutElement`, and both firing conditions.

**What is a consequential limit or exception in “Available payment methods change event” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 29, 2026 Stripe.js Checkout reference says `availablepaymentmethodschange` also fires on initial render. Developers handling this event on `paymentElement` or `expressCheckoutElement` should account for that initial notification before interpreting it as evidence that availability changed after rendering (lines 7–10).

PASS · Pass. Raw line 9 explicitly includes initial render. The answer correctly advises developers to distinguish that notification from a subsequent availability change and preserves the supported Element scope from line 10.

## S3370 · Update the Customer's phone number

`wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-js-custom-checkout-update-phone-number.md` → `raw/stripe-js-custom-checkout-update-phone-number-2026-12-29.md`

**For “Update the Customer's phone number”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference directs developers collecting a customer’s phone number outside an Address Element to call `actions.updatePhoneNumber(phoneNumber)`. The Checkout Session must have `phone_number_collection.enabled` set to `true` (lines 7–9, 13–16). If the number remains set and a mounted Address Element is also collecting a phone number when the integration calls `confirm`, confirmation fails. Call `actions.updatePhoneNumber(null)` first to use the Address Element’s value (line 13). For Express Checkout Element payments, Checkout takes the number directly from the wallet and ignores the method’s value (line 11).

PASS · Pass. December 29 lines 7–16 support the developer action, Session prerequisite, collection outside an Address Element, confirmation failure when both sources supply a number, clearing with null and the Express Checkout wallet exception. All five quotes match their stated locations.

**What changed from November 7 to December 29 in “Update the Customer's phone number”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe.js documented a nullable phone number argument and said Express Checkout Element payments use the wallet’s number and ignore the value set by `updatePhoneNumber` (lines 7–9). On December 29, 2026, Stripe retained both points and explicitly required `phone_number_collection.enabled` to be `true` on the Checkout Session (lines 7–11). The December reference directs developers to use the method for numbers collected outside an Address Element. If a number remains set and a mounted Address Element is also collecting one at `confirm`, confirmation fails. Developers switching to the Address Element’s value should first call `actions.updatePhoneNumber(null)` (line 13). The captures establish a documentation change without dating a runtime rollout or identifying a specific SDK release.

PASS · Pass. November 7 lines 7–9 and December 29 lines 7–13 establish that the nullable argument and wallet exception remained unchanged. December adds the explicit Session prerequisite, Address Element conflict and clearing instructions. The answer correctly avoids inferring a runtime rollout date or SDK release.

## S3375 · Confirm a Payment Intent

`wiki/stripe-index.md` → `wiki/concepts/stripe-payment-intents.md` → `wiki/sources/source-stripe-js-deprecated-confirm-payment-intent.md` → `raw/stripe-js-deprecated-confirm-payment-intent-2026-12-29.md`

**For “Confirm a Payment Intent”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference says calling `stripe.confirmPaymentIntent` throws starting in Stripe.js `dahlia`. Developers confirming a card payment on the client who want their integration to handle next actions themselves should pass `{handleActions: false}` as the third argument to `stripe.confirmCardPayment` (lines 9–11). The deprecated variant used the PaymentIntent’s client secret without gathering payment information from an Element. It covered an already attached payment method or attachment of an existing card, token or `PaymentMethod` and was intended only for integrations handling next actions themselves (lines 7, 13–16 and 23–24). The legacy reference directs those integrations to supply `return_url`. If the subsequent action is `redirect_to_url`, Stripe uses that URL for the return path (lines 28–30).

PASS · Pass. December 29 lines 7–16 and 23–30 support the client-side confirmation scope, payment method prerequisites, manual next actions, third-argument opt-out and conditional redirect return path. The chapter and answer correctly distinguish the historical method from the Dahlia error. All five quotes match their stated lines.

**What changed from November 7 to December 29 in “Confirm a Payment Intent”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the reference deprecated `confirmPaymentIntent` but said Stripe had no plans to remove support (lines 9–11). On December 29, 2026, it says calls throw starting in Stripe.js `dahlia` (lines 9–11). Developers using the non-Element client flow with an attached payment method or an existing card, token or `PaymentMethod` to attach should migrate to `confirmCardPayment` and pass `{handleActions: false}` as its third argument if they handle next actions themselves. Both dates already gave that opt-out and described the same legacy scope (lines 10 and 13–16). The warning identifies the affected Stripe.js version without dating the rollout to December. The off-session payment link also changes destination, while `on_session` remains for customer-present reuse only and `off_session` covers possible customer absence (both dates, lines 50–56).

PASS · Pass. Both captures at lines 9–16 establish the replacement of the earlier no-removal assurance with the Dahlia error warning while retaining the migration guidance. Lines 45–56 confirm the changed off-session link and unchanged reuse instructions. The comparison correctly avoids inferring a December rollout. The separate legacy API summary at lines 376–389 corroborates the version boundary.

## S3376 · Confirm a Payment Intent with an Element

`wiki/stripe-index.md` → `wiki/concepts/stripe-payment-intents.md` → `wiki/sources/source-stripe-js-deprecated-confirm-payment-intent-element.md` → `raw/stripe-js-deprecated-confirm-payment-intent-element-2026-12-29.md`

**For “Confirm a Payment Intent with an Element”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference says the deprecated `stripe.confirmPaymentIntent(clientSecret, element, data)` throws starting in Stripe.js `dahlia`. Developers whose browser integration confirms a card PaymentIntent and handles next actions itself should pass `{handleActions: false}` as the third argument to `confirmCardPayment` (lines 7–13). Historically, when the customer submitted the form, the integration supplied the PaymentIntent’s client secret, an Element and optional data. The method gathered payment information from the Element for confirmation. For manual next-action handling, the guide directs developers to supply `data.return_url`, used for the return path if the next action is `redirect_to_url` (lines 11–13 and 19–29).

PASS · Pass. December 29 lines 7–13 and 19–29 support the historical Element overload, customer submission trigger, optional data, manual next-action handling and conditional redirect return path. Line 9 establishes the `dahlia` error and the third-argument `{handleActions: false}` migration. All five quotes match their cited lines.

**What changed from November 7 to December 29 in “Confirm a Payment Intent with an Element”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the Element reference marked `confirmPaymentIntent` deprecated but said Stripe had no plans ever to remove support (line 9). On December 29, 2026, it replaced that assurance with a warning that calling the method throws starting in Stripe.js `dahlia` (line 9). Developers targeting `dahlia` cannot rely on the historical positional Element call. Both dates already directed developers who confirm cards on the client and handle next actions themselves to pass `{handleActions: false}` as the third argument to `confirmCardPayment` (lines 7–13). The off-session payments link changed destination while the `on_session` and `off_session` guidance stayed the same (both dates, lines 38–49). The warning identifies the affected SDK version without establishing when the change went live.

PASS · Pass. Line 9 in both captures establishes the replacement of November’s no-removal assurance with December’s `dahlia` error warning. The migration guidance remains unchanged. Lines 38–49 confirm that the off-session link changed while the reuse guidance stayed the same. Neither capture establishes a rollout date.

## S3377 · Confirm a Setup Intent

`wiki/stripe-index.md` → `wiki/concepts/stripe-setup-intents.md` → `wiki/sources/source-stripe-js-deprecated-confirm-setup-intent.md` → `raw/stripe-js-deprecated-confirm-setup-intent-2026-12-29.md`

**For “Confirm a Setup Intent”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference says `stripe.confirmSetupIntent` throws starting in Stripe.js `dahlia`. Developers confirming card setup on the client who want their integration to handle next actions should pass `{handleActions: false}` as the third argument to `confirmCardSetup` (lines 9–11). The deprecated variation used the SetupIntent’s client secret without gathering payment information from an `Element`. It was for integrations handling next actions themselves that already had a payment method attached to the SetupIntent or wanted to attach an existing card, token or `PaymentMethod` (lines 7, 13–16 and 23–24). The legacy instructions call for `return_url` when handling next actions manually, used if the action is `redirect_to_url`, and say only one of `payment_method_data` and `payment_method` is required (lines 26–40).

PASS · Pass. December 29 lines 7–17 and 23–40 support the client-side confirmation scope, payment method prerequisites, manual next actions, redirect instructions, dahlia error and third-argument migration. The concept heading at line 79 matches the rendered placement.

**What changed from November 7 to December 29 in “Confirm a Setup Intent”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe described `confirmSetupIntent` as deprecated and said it had no plans to remove support (lines 9–11). On December 29, 2026, the reference replaced that assurance with a warning that calling it throws starting in Stripe.js `dahlia` (lines 9–11). Both versions describe the same historical client-side variation for integrations collecting no payment information from an `Element`, using an attached payment method or attaching an existing card, token or `PaymentMethod`, and handling next actions themselves. Both direct developers retaining that responsibility to pass `{handleActions: false}` as the third argument to `confirmCardSetup` (both dates, lines 10 and 13–16). The December warning makes clear why those integrations must migrate for `dahlia`. The capture date does not establish when the SDK change rolled out.

PASS · Pass. November 7 and December 29 lines 9–11 establish that the earlier assurance of continued support was replaced by the dahlia error warning. Lines 10 and 13–16 retain the same migration and usage conditions. The answer correctly distinguishes the documentation change from SDK rollout timing.

## S3378 · Confirm a Setup Intent with an Element

`wiki/stripe-index.md` → `wiki/concepts/stripe-setup-intents.md` → `wiki/sources/source-stripe-legacy-apis.md` → `raw/stripe-js-deprecated-confirm-setup-intent-element-2026-12-29.md`

**For “Confirm a Setup Intent with an Element”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference says calling `stripe.confirmSetupIntent` throws starting in Stripe.js `dahlia`. Historically, when a customer submitted a save-payment-method form, a browser integration that handled next actions itself supplied the SetupIntent client secret, an Element and optional payment method data to confirm the SetupIntent. To retain that responsibility, pass `{handleActions: false}` as the third argument to `stripe.confirmCardSetup`. The historical `stripe.handleCardSetup` alternative for integrations that did not handle next actions themselves does not establish Dahlia support (lines 7–13 and 19–30).

PASS · Pass. December 29 lines 7–13 and 19–30 establish the browser integration’s role, save-form trigger, required inputs, optional data, responsibility for next actions, Dahlia error and third-argument migration. Lines 15–17 support the chapter’s form recovery guidance.

**What changed from November 7 to December 29 in “Confirm a Setup Intent with an Element”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, line 9 deprecated `confirmSetupIntent` but said Stripe had no plans to remove support. On December 29, 2026, line 9 explicitly says calling it throws starting in Stripe.js `dahlia`. Both captures direct browser integrations that handle next actions themselves to pass `{handleActions: false}` as the third argument to `confirmCardSetup` when migrating the save-payment-method flow (both dates, lines 7–13). The `stripe.handleCardSetup` link changed from `#stripe_handle_card_payment` to `#stripe_handle_card_setup_element` (both dates, line 13). That link correction establishes no Dahlia compatibility for the historical alternative. The warning identifies the affected Stripe.js version without dating the rollout to December 29.

PASS · Pass. Both captures at lines 9 and 13 confirm that the earlier no-removal assurance became an explicit Dahlia error warning and that the historical alternative’s link changed. The migration advice remained unchanged. Neither edit establishes a December rollout or Dahlia compatibility for handleCardSetup.

## S3379 · Handle card payment

`wiki/stripe-index.md` → `wiki/concepts/stripe-payment-intents.md` → `wiki/sources/source-stripe-js-deprecated-handle-card-payment.md` → `raw/stripe-js-deprecated-handle-card-payment-2026-12-29.md`

**For “Handle card payment”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference warns that calling `stripe.handleCardPayment` throws starting in Stripe.js `dahlia`. Browser developers should migrate to `confirmCardPayment` and adjust the arguments (line 9). The legacy variation used the `PaymentIntent` client secret to advance the payment when the integration collected no payment method information from an Element and had already attached a card to the Intent or wanted to attach an existing card. Only one of `payment_method_data` and `payment_method` is required according to the parameter guidance (lines 7–13 and 23–37). The flow could require a customer 3D Secure challenge, and invoking the method did not establish payment success (lines 11–21). For future reuse, choose `on_session` only if the customer will always be present at checkout and `off_session` if they might be absent (lines 42–52).

PASS · Pass. December 29 lines 7–13 and 23–37 support the browser integration’s client-secret use, existing-card conditions, absence of Element collection, payment inputs and migration to `confirmCardPayment`. Lines 15–21 and 42–52 support the possible authentication challenge and future-use conditions. Calling the method does not establish payment success.

**What changed from November 7 to December 29 in “Handle card payment”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the existing-card Stripe.js reference said Stripe had no plans to remove `handleCardPayment` support (line 9). On December 29, 2026, it replaced that assurance with a warning that calling the method throws starting in Stripe.js `dahlia` (line 9). Browser integrations using an attached or existing card without collecting payment method information from an Element should move to `confirmCardPayment` and adapt the arguments. Both captures say the rename and argument revisions preserve behavior, which does not imply that the old name works on `dahlia` (both dates, lines 7–13). The payment input alternatives and customer-presence rules for future reuse stayed the same. The off-session payments link changed destination (both dates, lines 28–37 and 42–53). The edit establishes the documented SDK version boundary without dating the rollout to December 29.

PASS · Pass. Line 9 on both dates shows the November assurance replaced by the December warning that `handleCardPayment` throws starting in Stripe.js `dahlia`. Both retain the behavior-preserving rename and argument revisions. Lines 28–37 and 42–53 confirm unchanged input and reuse guidance with a different link destination at line 53. The edit establishes no December rollout date.

## S3380 · Handle card payment with an Element

`wiki/stripe-index.md` → `wiki/concepts/stripe-payment-intents.md` → `wiki/sources/source-stripe-js-deprecated-handle-card-payment-element.md` → `raw/stripe-js-deprecated-handle-card-payment-element-2026-12-29.md`

**For “Handle card payment with an Element”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference warns web developers that calling `handleCardPayment` throws starting in Stripe.js `dahlia`. Migrate to `confirmCardPayment` with adjusted arguments (lines 7–12). In the historical flow, the browser called the method when the customer submitted the payment form, passing the `PaymentIntent` client secret, a `card` or `cardNumber` Element and optional data. Stripe.js confirmed the Intent and handled 3DS or other next actions when required. Dynamic 3D Secure triggered Radar rules and could prompt the customer to authenticate (lines 14–18 and 28–37). Stripe advised preventing duplicate submissions while waiting, restoring the form and displaying any error result, and making outcome messages accessible to screen readers (lines 20–26).

PASS · Pass. December 29 lines 7–18 and 28–37 establish the browser call, customer submission, required inputs, conditional authentication and `dahlia` error. Lines 20–26 support the form and accessibility advice. All five quotations match their cited lines.

**What changed from November 7 to December 29 in “Handle card payment with an Element”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe said it had no plans to remove `handleCardPayment` support (lines 9–12). On December 29, 2026, the same Element reference explicitly said calling it throws starting in Stripe.js `dahlia` (lines 9–12). Web developers targeting `dahlia` should replace the positional `handleCardPayment` call with `confirmCardPayment` and adjust the arguments. Both dates describe the rename and argument changes as preserving the underlying confirmation and required authentication flow (lines 7–16). The warning establishes the SDK version boundary without dating the rollout. Updated links for Dynamic 3D Secure and later off-session charges leave the instructions unchanged, including `on_session` for customer-present reuse only and `off_session` for possible customer absence (both dates, lines 18 and 49–55).

PASS · Pass. Both captures at lines 7–16 distinguish November’s assurance from December’s `dahlia` warning while retaining the rename and argument changes. Lines 18 and 49–55 confirm changed link destinations and unchanged guidance. The answer correctly avoids inferring a rollout date.

## S3381 · Handle card setup

`wiki/stripe-index.md` → `wiki/concepts/stripe-setup-intents.md` → `wiki/sources/source-stripe-js-deprecated-handle-card-setup.md` → `raw/stripe-js-deprecated-handle-card-setup-2026-12-29.md`

**For “Handle card setup”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference warns that `stripe.handleCardSetup` throws starting in Stripe.js `dahlia`. Browser integrations should migrate to `stripe.confirmCardSetup` and account for its revised arguments (lines 7–9). The legacy variation used the `SetupIntent` client secret to advance setup without collecting payment method information from an `Element`, either with a card already attached to that Intent or to attach an existing card (lines 11–13 and 23–24). The signature marks `data` optional, and the field descriptions say only one of `payment_method` and `payment_method_data` is required (lines 7 and 26–37). Setup could require a customer’s 3D Secure challenge, so invoking the method alone did not establish completion (lines 11 and 15–21).

PASS · Pass. December 29 lines 7–13 and 23–37 support the browser integration, SetupIntent client secret, existing-card conditions, input alternatives and migration guidance. Lines 15–21 support the possible 3D Secure challenge and form recovery advice. Calling the method alone does not establish completion.

**What changed from November 7 to December 29 in “Handle card setup”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe said it had no plans to remove `handleCardSetup` support (line 9). On December 29, 2026, it replaced that assurance with a warning that calling the method throws starting with Stripe.js `dahlia` (line 9). Browser integrations using the existing-card variation without an `Element` should migrate to `confirmCardSetup` and review its arguments. Both dates say the rename and slight argument changes preserve behavior, and both retain the same attached-card or existing-card conditions and the rule that only one of `payment_method_data` and `payment_method` is required (both dates, lines 7–13 and 26–37). The December edit identifies the affected SDK version without establishing when a particular integration began encountering the error.

PASS · Pass. Line 9 in both captures confirms that December replaced November’s assurance of continued support with the warning that handleCardSetup throws starting in Stripe.js dahlia. Both retain the rename and revised-argument guidance. Lines 11–13 and 26–37 preserve the existing-card conditions and input rules. The edit establishes no rollout date or account-specific outcome.

## S3382 · Handle card setup with an Element

`wiki/stripe-index.md` → `wiki/concepts/stripe-setup-intents.md` → `wiki/sources/source-stripe-js-deprecated-handle-card-setup-element.md` → `raw/stripe-js-deprecated-handle-card-setup-element-2026-12-29.md`

**For “Handle card setup with an Element”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference says calling `stripe.handleCardSetup` throws starting in Stripe.js `dahlia`. Browser integrations should migrate to `stripe.confirmCardSetup` with adjusted arguments (lines 7–9). In the historical Setup Intents flow, the integration called the method when the customer submitted the form, supplying the SetupIntent client secret, a `card` or `cardNumber` Element and optional additional data such as billing details. Stripe.js gathered the card information, confirmed the SetupIntent and handled 3DS or other next actions if required (lines 11–13 and 23–34). Stripe advised preventing duplicate submission while waiting, displaying any error result and restoring the form, and making completion messages accessible after a possible 3DS modal (lines 15–21).

PASS · Pass. December 29 lines 7–13 and 23–34 establish the browser integration, customer submission trigger, required inputs, optional data, SetupIntent confirmation and conditional next actions. Line 9 establishes the Dahlia error and renamed method. Lines 15–21 support the form recovery and accessibility advice.

**What changed from November 7 to December 29 in “Handle card setup with an Element”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

The November 7, 2026 reference said Stripe had no plans to remove support for `handleCardSetup` (line 9). The December 29, 2026 reference replaces that assurance with an explicit warning that calling the legacy Element overload throws starting in Stripe.js `dahlia` (line 9). Browser integrations targeting that version or later should migrate to `confirmCardSetup` and adjust the arguments. Both dates describe the rename and argument changes as preserving the intended behavior, and both retain the historical form submission flow using a SetupIntent client secret and a `card` or `cardNumber` Element, with Stripe.js handling required next actions (both dates, lines 7–13 and 23–27). The edit resolves the support ambiguity without establishing a December rollout date or the SDK version used by any particular integration.

PASS · Pass. Line 9 in both captures verifies the replacement of the November support assurance with the December Dahlia error warning. Both retain the rename, adjusted arguments and historical flow in lines 7–13 and 23–27. The answer correctly avoids inferring a December rollout or an integration’s SDK version.

## S3383 · Handle an FPX payment

`wiki/stripe-index.md` → `wiki/concepts/stripe-payment-intents.md` → `wiki/sources/source-stripe-js-deprecated-handle-fpx-payment.md` → `raw/stripe-js-deprecated-handle-fpx-payment-2026-12-29.md`

**For “Handle an FPX payment”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference warns that browser integrations calling `stripe.handleFpxPayment` starting in Stripe.js `dahlia` get a thrown error. Migrate to `confirmFpxPayment` and review its changed arguments (lines 7–9). In the documented legacy flow, after the customer selects a bank, the integration passes the `PaymentIntent` client secret, an `fpxBank` Element and optional data. Stripe.js collects the bank code, creates an FPX payment method and confirms the `PaymentIntent` (lines 11 and 17–24). Stripe advises preventing resubmission while waiting and displaying any returned error to the customer before restoring the form and hiding the indicator (lines 13–15). The authentication redirect to `data.return_url` does not establish payment success (lines 25–26).

PASS · Pass. December 29 lines 7–11 and 17–26 support the browser integration, customer bank selection, positional Element, optional data, PaymentIntent confirmation and authentication redirect. Lines 9 and 13–15 distinguish the thrown error starting in `dahlia` from a returned error result.

**What changed from November 7 to December 29 in “Handle an FPX payment”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the reference promised support for `handleFpxPayment` throughout the beta (line 9). On December 29, 2026, it replaced that promise with a warning that calling the method throws starting in Stripe.js `dahlia` (line 9). Browser integrations using the positional `fpxBank` Element flow should migrate to `confirmFpxPayment` with its revised arguments. Both versions already described the rename and argument changes as preserving the intended FPX payment method creation and `PaymentIntent` confirmation behavior (both dates, lines 7–11 and 17–24). The December reference also redirects readers to the Elements-specific FPX requirements without changing the stated purpose of `return_url` (both dates, lines 25–26). The edit establishes the documented SDK boundary, without dating the rollout or establishing live availability.

PASS · Pass. November 7 and December 29 line 9 show the beta support assurance replaced by the `dahlia` warning. Both captures retain the rename, revised arguments and legacy flow at lines 7–11 and 17–24. Lines 25–26 show the changed requirements link and unchanged redirect purpose. Neither capture establishes a rollout date or live availability.

## S3388 · The Element

`wiki/stripe-index.md` → `wiki/concepts/stripe-elements.md` → `wiki/sources/source-stripe-js-element.md` → `raw/stripe-js-element-2026-12-29.md`

**For “The Element”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference shows web developers how to create, retrieve, mount and update individual Elements that collect customer checkout information. In Express Checkout, explicitly set `billingAddressRequired` to override the default. It defaults to `false` if creation includes `allowedShippingCountries`, `phoneNumberRequired`, `shippingAddressRequired`, `shippingRates`, `emailRequired`, `applePay`, `lineItems` or `business`, or a later update includes `allowedShippingCountries`, `phoneNumberRequired`, `shippingAddressRequired` or `emailRequired`. Otherwise it defaults to `true`. Stripe recommends collecting the address for verification and fraud prevention. Default `maxRows` of `0` gives one row with automatic overflow. To display all buttons, use `overflow: 'never'` without a positive `maxRows` (lines 759–767, 797–806, 920–940). If shipping is required, supply valid rates at creation, on `click` or on `shippingaddresschange`. Outside Elements with Checkout Sessions, valid shipping address and rate changes can be resolved with an Apple Pay deferred request. If either free cancellation date or time zone is supplied, include both. Checkout Sessions manages changes through the Session (lines 856–863, 1257–1312, 1374–1429). A registered `click` handler must resolve or reject within one second. When the customer finalizes payment in the Express Checkout interface, use the `confirm` event to initiate payment confirmation. Receiving the event alone establishes no successful payment. If a subsequent `cancel` causes the integration to cancel the order, refund any payment just created (lines 964–984, 1101–1115, 1198–1206). For Payment Element creation or updates, `'auto'` lets Stripe choose the layout. Radio, spacing and visible count settings apply only to accordion. Use `elements.fetchUpdates()` for associated Intent changes. Supply disabled billing fields at confirmation unless they are optional address fields omitted by `if_required` (lines 26–50, 109–139, 386–421, 641–647). For a single Address Element, lookup options may be omitted. Any supplied options must include `mode` (lines 1561–1570, 1674–1687). Wait for `ready` before common instance methods. Unmounting permits reuse, while destruction is permanent (lines 1920–1942, 1968–2000, 2023–2027).

PASS · Pass. The December capture supports the developer actions, Express Checkout billing and overflow defaults, shipping requirements, Checkout Sessions exclusion, confirmation and conditional refund, Payment Element configuration, Address lookup and lifecycle boundaries at lines 26–50, 109–139, 386–421, 641–647, 759–767, 797–806, 856–863, 920–940, 964–984, 1101–1115, 1198–1206, 1257–1312, 1374–1429, 1561–1570, 1674–1687, 1920–1942, 1968–2000 and 2023–2027.

**What changed from November 7 to December 29 in “The Element”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Express Checkout `billingAddressRequired` defaulted to `false` in the documented creation cases `allowedShippingCountries`, `phoneNumberRequired`, `shippingAddressRequired`, `emailRequired`, `applePay`, `lineItems` or `business`. On December 29, 2026, the creation and update sections also list `shippingRates` at creation and later updates with `allowedShippingCountries`, `phoneNumberRequired`, `shippingAddressRequired` or `emailRequired`. Otherwise the default remains `true`, and developers can explicitly override it. November called `maxRows` of `0` unlimited. December specifies one row with default automatic overflow. Use `overflow: 'never'` to show every button without a menu and do not combine it with a positive `maxRows`. The unlimited `maxColumns` default remains (November lines 757–765, 795–804, 918–926, 929–938, December lines 759–767, 797–806, 920–928, 931–940). November listed recurring and automatic reload Apple Pay requests in `shippingaddresschange` and `shippingratechange` responses. December adds `applePay.deferredPaymentRequest` to both valid-selection `resolve` payloads. Supply both `freeCancellationDate` and `freeCancellationDateTimeZone` if either is set. Both events still exclude Elements with Checkout Sessions. Deferred requests already appeared at Express Checkout creation and `click`, and Payment Element creation already paired the cancellation fields. December adds time zone examples there (November lines 257–272, 731–747, 1010–1026, 1255–1303, 1356–1404, December lines 257–274, 733–749, 1012–1028, 1257–1321, 1374–1438). November named accordion and tabs for Payment Element creation and updates. December adds `'auto'` for Stripe to choose the layout without establishing a new omitted-layout default. Accordion-only controls remain restricted. November required `mode` for multiple Address Elements. December says developers may omit options for one instance and must supply `mode` whenever passing options (November lines 26–50, 397–419, 1640–1654, December lines 26–50, 399–421, 1674–1687). The LoaderStart heading and card brand choice link changed, while the `loaderstart` listener name and `networkschange` loading states stayed intact (November lines 2111–2117, 2136–2143, December lines 2144–2150, 2169–2176). The captures do not establish a runtime release date or account availability.

PASS · Pass. November lines 757–765, 795–804, 918–926 and 929–938 support the earlier billing and row defaults. December lines 759–767, 797–806, 920–928 and 931–940 support the revised conditions. November lines 1255–1303 and 1356–1404 compared with December lines 1257–1321 and 1374–1438 establish the added deferred Apple Pay shipping responses and unchanged Checkout Sessions exclusion. The layout, cancellation field, Address lookup, heading and link comparisons also match November lines 26–50, 257–272, 397–419, 1640–1654, 2111–2117 and 2136–2143 and December lines 26–50, 257–274, 399–421, 1674–1687, 2144–2150 and 2169–2176. The answer appropriately avoids inferring a rollout date or account availability.

## S3398 · LoaderStart event

`wiki/stripe-index.md` → `raw/stripe-js-element-events-on-loaderstart-2026-12-29.md`

**For “LoaderStart event”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference documents how browser developers register a callback with `element.on('loaderstart', handler)`. Only `payment`, `paymentForm`, `linkAuthentication` and `address` Elements emit this event when the loader UI is mounted to the DOM and ready to be displayed (lines 7–15). The callback receives an event whose `elementType` identifies the emitting Element type (lines 17–22).

PASS · Pass. December 29 lines 7–15 document browser registration with `element.on('loaderstart', handler)`. Only `payment`, `paymentForm`, `linkAuthentication` and `address` emit the event when the loader UI is mounted in the DOM and ready for display. Lines 17–22 identify the callback’s `elementType` field.

**What changed from November 7 to December 29 in “LoaderStart event”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

The November 7, 2026 heading read “LoadStart event” (line 5). The December 29, 2026 heading reads “LoaderStart event” (line 5). Both captures specify `loaderstart` for registration and describe the same loader display trigger, four emitting Element types and `elementType` callback field (November 7, lines 7–22 and December 29, lines 7–22). The corrected heading requires no change to an existing `loaderstart` listener and establishes no SDK behavior change.

PASS · Pass. Line 5 changed from “LoadStart event” on November 7 to “LoaderStart event” on December 29. Lines 7–22 are identical in both captures. Existing `loaderstart` listeners need no change for this edit, which establishes no SDK behavior change.

## S3401 · Update-end event

`wiki/stripe-index.md` → `raw/stripe-js-element-events-on-update-end-2026-12-29.md`

**For “Update-end event”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference documents how browser developers can register `elements.on('update-end', handler)` on an Elements group to receive a callback when `elements.update()` completes (lines 7–9 and 14–19). The event object is empty on success. On failure, inspect `event.error` for Stripe error properties including `type`, `message` and `code` when available. Existing Elements remain mounted, and some options might already have changed (lines 10–12).

PASS · Pass. December lines 7–12 and 14–19 support browser registration on the Elements group, the completion trigger, the empty success payload, conditional error properties, continued mounting and possible partial changes.

**What changed from November 7 to December 29 in “Update-end event”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the reference described completion of `elements.update()` and showed `handler() => void` without documenting a result payload (lines 7–9 and 15–16). On December 29, 2026, the completion trigger stayed the same, while the callback became `handler(event) => void` (lines 7–9 and 18–19). December documents an empty event object on success and `event.error` on failure, with `type`, `message` and `code` when available. Existing Elements remain mounted after failure, and some options may already have changed (lines 10–12). Browser developers can check the event before relying on updated options and should avoid assuming rollback. The edit does not establish when runtime behavior changed or identify a minimum SDK version.

PASS · Pass. November lines 7–9 and 15–16 and December lines 7–12 and 18–19 establish the unchanged trigger and revised callback documentation. The answer correctly explains why callers should check for errors and avoid assuming rollback. The event captures establish neither a runtime change date nor a minimum SDK version.

## S3425 · Create the Express Checkout Element

`wiki/stripe-index.md` → `wiki/concepts/stripe-express-checkout-element.md` → `wiki/sources/source-stripe-js-elements-object-create-express-checkout-element.md` → `raw/stripe-js-elements-object-create-express-checkout-element-2026-12-29.md`

**For “Create the Express Checkout Element”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference documents how a developer with an ordinary Elements instance creates an Express Checkout Element by calling `elements.create('expressCheckout', options)` with optional configuration (lines 7–15). The default `maxRows: 0` with `overflow: 'auto'` renders one row and puts remaining buttons in a menu. To show every eligible button without the menu, use `overflow: 'never'` without a positive `maxRows` (lines 105–114). Dashboard configuration and platform support still govern display. Non-Safari desktop Apple Pay requires `paymentMethods.applePay: 'always'` (lines 122–148). To collect the customer's shipping address, set `shippingAddressRequired` to `true`. You must then supply valid `shippingRates` at creation or through `click` or `shippingaddresschange`. PayPal displays only the first 10 rates. All shipping countries are allowed by default, and `allowedShippingCountries` optionally restricts them using two-letter codes (lines 16–19 and 164–171). Setting `phoneNumberRequired` to `true` requests a phone number. PayPal supplies none and Google Pay makes a best effort without guaranteeing one (lines 158–163). Billing address collection defaults to `false` if creation includes `allowedShippingCountries`, `phoneNumberRequired`, `shippingAddressRequired`, `shippingRates`, `emailRequired`, `applePay`, `lineItems` or `business`, or if a later update includes `allowedShippingCountries`, `phoneNumberRequired`, `shippingAddressRequired` or `emailRequired`. Otherwise it defaults to `true`. Set `billingAddressRequired` explicitly to override it (lines 67–75). Creating the instance establishes no payment outcome.

PASS · Pass. December 29 lines 7–19 establish ordinary Elements creation and optional configuration. Lines 67–75, 105–114, 122–148 and 158–171 support the billing defaults, overflow restrictions, wallet eligibility conditions, phone exceptions and shipping requirements. All five quotes match their stated locations.

**What changed from November 7 to December 29 in “Create the Express Checkout Element”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the ordinary Stripe.js `elements.create('expressCheckout', options)` reference called `maxRows: 0` unlimited. On December 29, 2026, it describes one row with the default `overflow: 'auto'` and puts remaining buttons in the menu. Developers who want all eligible buttons visible without a menu should use `overflow: 'never'` without a positive `maxRows`. Both dates retain that restriction and unlimited columns at `maxColumns: 0` (November 7 and December 29, lines 105–114). November listed `allowedShippingCountries`, `phoneNumberRequired`, `shippingAddressRequired`, `emailRequired`, `applePay`, `lineItems` and `business` at creation as triggers for a `false` billing address default. December adds `shippingRates` at creation and explicitly lists `allowedShippingCountries`, `phoneNumberRequired`, `shippingAddressRequired` and `emailRequired` for later updates. Both retain the otherwise-true default and allow an explicit `billingAddressRequired` override (November 7 and December 29, lines 67–75). December also shortens the recurring, deferred and automatic reload Apple Pay request descriptions while retaining their fields and the requirement to supply the deferred free-cancellation date and time zone together (November 7 and December 29, lines 20–66). The edits identify no runtime rollout or SDK version and do not establish a layout change for the separate Checkout Sessions factory or instance update method.

PASS · Pass. Both captures at lines 20–66, 67–75 and 105–114 support the Apple Pay wording edits, expanded billing default conditions and revised row overflow guidance. The answer preserves unchanged restrictions and correctly avoids inferring an SDK release, runtime rollout or layout change for separate operations.

## S3428 · Create an Elements instance without an intent

`wiki/stripe-index.md` → `wiki/concepts/stripe-elements.md` → `wiki/sources/source-stripe-js-elements-object-create-without-intent.md` → `raw/stripe-js-elements-object-create-without-intent-2026-12-29.md`

**For “Create an Elements instance without an intent”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference documents how browser developers call `stripe.elements(options)` to create a group that manages the deferred Payment Element, Express Checkout Element or Card Elements (lines 5–11). For Payment and Express Checkout, supply `mode` and a supported lowercase three-letter ISO `currency`. Omit `amount` in `setup`. In `payment` and `subscription`, supply the amount due now in the smallest currency unit as an integer of up to eight digits. The minimum is 0.50 USD or equivalent, with zero allowed for subscription coupons or free trials (lines 26–41). Top-level `captureMethod` influences available methods and should match the confirming Intent’s `capture_method`. The PayPal subsection lists only `setup_future_usage` (lines 48–51, 60–63 and 319–327). Creating the group does not establish payment confirmation.

PASS · Pass. December lines 5–11 and 26–41 establish the browser method, applicable Elements, required options, setup exclusion and subscription zero exception. Lines 48–51, 60–63 and 319–327 support the capture guidance. The chapter preserves the restrictions at lines 146–156, 457–466 and 490–507.

**What changed from November 7 to December 29 in “Create an Elements instance without an intent”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

For developers creating a Stripe.js group without an Intent for the Payment or Express Checkout Element, the November 7, 2026 reference required `amount` in `payment` and `subscription` and left `setup` unspecified. December 29, 2026 explicitly says `amount` is unsupported in `setup`, so omit it there. Both require `mode` and a supported lowercase three-letter ISO `currency`. Both retain the eight-digit limit in the smallest currency unit and the 0.50 USD or equivalent minimum, with zero allowed for subscription coupons or free trials (both dates, lines 26–41). November documented `paymentMethodOptions.paypal.capture_method` for capture timing and `setup_future_usage` (lines 319–328). December retains only `setup_future_usage` under PayPal (lines 319–327). Both document top-level `captureMethod` as influencing available payment methods and recommend matching the confirming Intent’s `capture_method` (both dates, lines 48–51). December therefore provides no documented PayPal-specific capture override in this operation. The omission establishes neither runtime removal nor an equivalent replacement, new default or release date.

PASS · Pass. Both captures at lines 26–41 show unchanged payment and subscription requirements. December line 35 adds the explicit setup exclusion. November lines 319–328 list PayPal capture timing and future use, while December lines 319–327 retain only future use. Both retain top-level capture guidance at lines 48–51. The answer correctly avoids inferring runtime removal, a replacement, a new default or a release date.

## S3431 · Click event

`wiki/stripe-index.md` → `raw/stripe-js-elements-object-express-checkout-element-click-event-2026-12-29.md`

**For “Click event”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference documents how a developer using the ordinary Express Checkout Element can register a `click` handler to configure the payment interface when a customer clicks a payment button. The event identifies the Element and payment method. If the integration handles the event, it must call `resolve(payload)` to show the interface or `reject()` to cancel it within one second. Neither action establishes payment completion (lines 7–25 and 142–143). The payload supports Apple Pay requests, line items where supported and shipping rates. The reference directs developers to `create` for the deprecated shipping-country, billing-address, business, email, phone and shipping-address options. Klarna always uses the Stripe account business name, and PayPal supplies no phone number. Requiring a shipping address also requires valid `shippingRates` through `create`, `click` or `shippingaddresschange`. The first rate is the default and PayPal displays only the first 10 (lines 26–120).

PASS · Pass. December 29 lines 7–25 and 142–143 establish the customer trigger, developer callback, event information and conditional one-second deadline. Lines 26–120 support the payload options, deprecations, shipping requirements and wallet exceptions. The callbacks control the interface without establishing payment completion.

**What changed from November 7 to December 29 in “Click event”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, lines 35, 54 and 71 described Apple Pay options as requests “to set up” a recurring, deferred or automatic reload payment. On December 29, 2026, lines 35, 54 and 71 instead say “Specify a recurring payment request.”, “Specify a deferred payment request.” and “Specify an automatic reload payment request.” The same three options and fields appear in both captures, including the requirement to supply `freeCancellationDate` and `freeCancellationDateTimeZone` together if either is set (November 7, lines 32–78, and December 29, lines 32–78). Both captures retain the one-second resolve-or-reject deadline for integrations handling the ordinary Express Checkout Element click event (November 7, lines 25 and 143, and December 29, lines 25 and 143). The wording edit establishes no change in setup behavior, eligibility or integration requirements.

PASS · Pass. Both captures at lines 35, 54 and 71 confirm the three Apple Pay wording changes. Lines 32–78 preserve the same options, fields and paired cancellation requirements. Lines 25 and 143 preserve the handler deadline. The edits establish no change in behavior, eligibility or integration requirements.

## S3433 · Shippingaddresschange event

`wiki/stripe-index.md` → `wiki/concepts/stripe-express-checkout-element.md` → `wiki/sources/source-stripe-express-checkout-element-accept-payment.md` → `raw/stripe-js-elements-object-express-checkout-element-shippingaddresschange-event-2026-12-29.md`

**For “Shippingaddresschange event”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference lets developers using ordinary Express Checkout Elements register `expressCheckoutElement.on('shippingaddresschange', handler)` when a customer selects a new address in the payment interface. Call `resolve(payload)` for a valid recipient address or `reject()` for an invalid one. Elements with Checkout Sessions cannot use this callback. Manage changes through the Session, which you can update server-side after the customer completes payment (lines 7–24, 100–101). The resolve payload can include Apple Pay requests, supported line items and shipping rates. For `applePay.deferredPaymentRequest`, setting `deferredBilling.amountType` to `final` displays the configured amount. If you supply either `freeCancellationDate` or `freeCancellationDateTimeZone`, supply both (lines 25–70). The first shipping rate is the default and PayPal displays only the first 10 (lines 75–78). Browsers may redact the address. The full address appears on `confirm` after purchase confirmation in the browser’s payment interface (lines 104–114).

PASS · Pass. December 29 lines 7–24 and 100–101 establish the customer trigger, developer callback, address validation and Checkout Sessions exclusion. Lines 25–78 and 104–114 support the payload options, paired cancellation fields, shipping rate limits and address privacy qualifications.

**What changed from November 7 to December 29 in “Shippingaddresschange event”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the Stripe.js `shippingaddresschange` reference described requests to set up recurring and automatic reload payments in the Express Checkout Element’s `resolve` payload (lines 23–52). On December 29, 2026, it shortens those descriptions and adds `applePay.deferredPaymentRequest` (lines 23–68). Developers resolving a valid address can now find how to describe deferred billing, show the configured Apple Pay sheet amount with `deferredBilling.amountType` set to `final`, and supply `freeCancellationDate` and `freeCancellationDateTimeZone` together if either is set (December 29 lines 45–60). Both captures retain the customer’s address selection as the trigger, `resolve(payload)` for valid addresses, `reject()` for invalid addresses and the exclusion of Elements with Checkout Sessions (November 7 lines 9–24, 84–85 and December 29 lines 9–24, 100–101). The edit establishes documentation coverage, without dating a service rollout or making deferred billing mandatory.

PASS · Pass. November 7 lines 23–52 and December 29 lines 23–68 confirm the shortened recurring and automatic reload descriptions and added deferred Apple Pay request. December 29 lines 45–60 establish the amount display and cancellation conditions. Both captures retain the trigger, integration exclusion and validation callbacks at lines 9–24 and respective lines 84–85 and 100–101. The answer correctly limits the change to documented coverage without inferring rollout or mandatory use.

## S3434 · Shippingratechange event

`wiki/stripe-index.md` → `wiki/concepts/stripe-express-checkout-element.md` → `wiki/sources/source-stripe-express-checkout-element-accept-payment.md` → `raw/stripe-js-elements-object-express-checkout-element-shippingratechange-event-2026-12-29.md`

**For “Shippingratechange event”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference tells developers using ordinary Elements to register `expressCheckoutElement.on('shippingratechange', handler)` for a customer’s new shipping rate selection. Read `event.shippingRate`, call `resolve(payload)` for a valid rate or `reject()` for an invalid one. Elements with Checkout Sessions cannot use the event. Manage rate changes through the Session, which you can update server-side after the customer completes payment (lines 7–24, 100–111). In the resolve payload, the first supplied shipping rate is the default and PayPal displays only the first 10 (lines 75–78). For `applePay.deferredPaymentRequest`, setting `deferredBilling.amountType` to `final` shows the configured amount on the Apple Pay sheet. If you supply either `freeCancellationDate` or `freeCancellationDateTimeZone`, supply both and use a tz database time zone (lines 45–60).

PASS · Pass. December 29 lines 7–24 and 100–111 establish the customer selection, ordinary Elements handler, validation callbacks and Checkout Sessions exclusion. Lines 45–60 and 75–78 support the deferred Apple Pay conditions, first-rate default and PayPal display limit.

**What changed from November 7 to December 29 in “Shippingratechange event”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026 the Stripe.js `shippingratechange` resolve payload listed Apple Pay recurring and automatic reload requests (lines 23–52). On December 29, 2026 the reference shortens those descriptions and adds `applePay.deferredPaymentRequest` (lines 23–68). Developers can now find how to specify deferred billing, show the configured amount on the Apple Pay sheet with `deferredBilling.amountType` set to `final`, and pair `freeCancellationDate` with `freeCancellationDateTimeZone` whenever either is supplied (December 29 lines 45–60). Both captures tell ordinary Elements developers to resolve a valid customer-selected rate or reject an invalid one. Elements with Checkout Sessions still manage changes through the Session instead. The first supplied rate remains the default and PayPal still displays only the first 10 (November 7 lines 9–24, 59–62, 84–87 and December 29 lines 9–24, 75–78, 100–103). The edit does not establish when deferred requests became available or make them the default.

PASS · Pass. November 7 lines 23–52 and December 29 lines 23–68 establish the shortened descriptions and added deferred payment request. November 7 lines 9–24, 59–62 and 84–87 and December 29 lines 9–24, 75–78 and 100–103 confirm the unchanged integration scope, validation and display rules. The answer correctly avoids inferring a rollout date or new default.

## S3436 · Get an Address Element

`wiki/stripe-index.md` → `wiki/concepts/stripe-address-element.md` → `wiki/sources/source-stripe-js-elements-object-get-address-element.md` → `raw/stripe-js-elements-object-get-address-element-2026-12-29.md`

**For “Get an Address Element”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference documents how developers use `elements.getElement('address')` to retrieve a previously created Address Element (lines 7–12). They can omit `options` for a single Element. If they supply `options`, they must include `mode` to identify the desired Element, even when there is only one (lines 14–18).

PASS · Pass. December 29 lines 7–18 support retrieval of a previously created Address Element by Stripe.js developers, omission of options for a single Element and mandatory mode whenever options are supplied.

**What changed from November 7 to December 29 in “Get an Address Element”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the Stripe.js reference said `mode` was required when using multiple Address Elements (lines 14–19). On December 29, 2026, it explicitly says callers retrieving a single Element can omit `options`, but must specify `mode` whenever they pass `options` (lines 14–18). Developers selecting among multiple Elements still use `mode`. For a single Element, omit the object or include `mode` instead of passing an empty object. Both captures describe the same method signature and retrieval of a previously created Element (lines 7–9 in each). The edit does not establish a change in runtime enforcement.

PASS · Pass. November 7 lines 14–19 and December 29 lines 14–18 establish the wording change and its practical implications. Lines 7–9 in both captures confirm the unchanged signature and purpose. Neither capture establishes a change in runtime enforcement.

## S3445 · Update Elements Options

`wiki/stripe-index.md` → `wiki/concepts/stripe-elements.md` → `wiki/sources/source-stripe-js.md` → `raw/stripe-js-elements-object-update-2026-12-29.md`

**For “Update Elements Options”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js guide lets browser integrations call `elements.update(options)` to change supported options on an existing Elements group. From `dahlia` onward, inspect the resolved result for `error` on handled API and session-validation failures. Success resolves to `{}`. Alternatively, inspect `event.error` through `update-end`, including on earlier versions where the method returns `undefined`. Invalid options can throw synchronously and unexpected asynchronous failures can reject the Promise. A failed update leaves Elements mounted and may have applied some changes. Verify the displayed amount before proceeding because rollback is not guaranteed (lines 7–14 and December 16, 2026 Elements update error-handling changelog, lines 9–17).

For Payment and Express Checkout Elements, use a supported lowercase three-letter currency code. The update guide describes `amount` as a positive integer in the smallest currency unit, up to eight digits, with a minimum of USD 0.50 or equivalent. `captureMethod` should match the confirming PaymentIntent. Match `onBehalfOf` to the confirming Intent’s business-of-record account. It cannot be updated with the Card Element (lines 31–55).

For groups initialized without an Intent, enabling card installments without both payment mode and explicit `allowedPaymentMethodTypes` returns an error. Manual PaymentMethod creation is incompatible. Outside Dashboard payment-method management, the selector depends on issuer and country support (lines 60–63, 151–156). Updating `customerSessionClientSecret` clears the previous session’s saved methods from the Payment Element display and rerenders it with any saved methods for the new secret (lines 384–387).

PASS · Pass. December lines 7–14, 31–55, 60–63, 151–156 and 384–387 support the browser group update, option conditions and possible partial changes. Companion changelog lines 9, 11, 13 and 17 establish the Promise and event version distinctions, handled errors, exceptions and rollback warning.

**What changed from November 7 to December 29 in “Update Elements Options”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe described `elements.update(options)` on an existing Elements group as returning a Promise from Stripe.js `dahlia` onward that resolved once all rendered Elements applied the update. On December 29, 2026, the guide says the Promise resolves with a result object on completion. Both dates retain `update-end` as an alternative (November lines 7–12, December lines 7–14).

The December 16, 2026 Elements update error-handling changelog explains that handled API and session-validation failures previously appeared only in the console. Browser integrations can now inspect `result.error` from `dahlia` onward or `event.error` through `update-end` even on earlier versions where the method returns `undefined`. Successful Promise results are `{}`. Invalid options can throw synchronously and unexpected asynchronous failures can reject the Promise. Failed updates leave Elements mounted and may apply some options, so verify the displayed amount before proceeding (changelog lines 9–17 and December update guide lines 11–14).

For Payment and Express Checkout Elements, December says `captureMethod` should match the confirming PaymentIntent where November named PaymentIntent or SetupIntent. Both retain the Card Element restriction on updating `onBehalfOf` (November lines 46–53, December lines 48–55). The CustomerSession passage now names the group method `elements.update()` in place of `element.update()`. Both describe clearing the previous session’s saved methods from the display and rerendering the Payment Element with those for the updated secret (November lines 402–405, December lines 384–387).

For groups initialized without an Intent, December omits November’s `alma`, `billie`, `netbanking` and `paypal.capture_method` entries from `paymentMethodOptions` while retaining PayPal’s `setup_future_usage` (November lines 58–61, 92–98, 134–140, 251–257, 275–284, December lines 60–63, 86–95, 122–131, 235–242, 259–266). The edits establish documentation changes without establishing runtime removal or a rollout date.

PASS · Pass. November lines 7–12, 46–53 and 402–405 compared with December lines 7–14, 48–55 and 384–387 establish the revised completion wording, narrower capture guidance and corrected CustomerSession receiver. November lines 92–98, 134–140, 251–257 and 275–284 compared with December lines 86–95, 122–131, 235–242 and 259–266 confirm the listed omissions without proving runtime removal. Companion changelog lines 9–17 support the practical error-handling distinctions.

## S3447 · Update an Express Checkout Element

`wiki/stripe-index.md` → `wiki/concepts/stripe-express-checkout-element.md` → `wiki/sources/source-stripe-express-checkout-element.md` → `raw/stripe-js-elements-object-update-express-checkout-element-2026-12-29.md`

**For “Update an Express Checkout Element”, which action or information is documented, who can use it and under what conditions?**

On December 29, 2026, Stripe.js documents `element.update(options)` for developers to merge supported options into an existing ordinary Express Checkout Element (lines 7–13). `billingAddressRequired` defaults to `false` when creation includes `allowedShippingCountries`, `phoneNumberRequired`, `shippingAddressRequired`, `shippingRates`, `emailRequired`, `applePay`, `lineItems` or `business`, or when a later update includes `allowedShippingCountries`, `phoneNumberRequired`, `shippingAddressRequired` or `emailRequired`. Otherwise it defaults to `true`. Developers can override it explicitly (lines 18–26). Default `maxRows: 0` with `overflow: 'auto'` renders one row and puts remaining buttons in the menu. To show every button without a menu, use `overflow: 'never'` with no positive `maxRows` in the resulting configuration. Because updates merge, explicitly reset an existing positive `maxRows` to `0` when switching to `never`. `maxColumns: 0` remains unlimited (lines 9–10 and 29–38). Shipping allows all countries unless restricted by two-letter codes. Requiring a shipping address also requires valid `shippingRates` at creation or through `click` or `shippingaddresschange` (lines 14–17 and 51–54). Elements with Checkout Sessions cannot use `shippingaddresschange` because the Session manages address changes (December 29 Shippingaddresschange event, lines 9–11). Developers can request email and phone and prioritize displayable methods. PayPal supplies no phone number and Google Pay makes only a best effort (lines 27–28 and 39–50).

PASS · Pass. Question one correctly identifies the developer, existing Element and merge behavior at December lines 7–13. Lines 14–54 support the billing defaults, layout constraints, ordering, contact limitations and shipping prerequisites. Shippingaddresschange event lines 9–11 confirm the Checkout Sessions exclusion. Shippingratechange event lines 9–11 independently establish the separate rate event scope.

**What changed from November 7 to December 29 in “Update an Express Checkout Element”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the ordinary Stripe.js Express Checkout Element update reference said `billingAddressRequired` defaulted to `false` if developers supplied `allowedShippingCountries`, `phoneNumberRequired`, `shippingAddressRequired`, `emailRequired`, `applePay`, `lineItems` or `business` at creation. On December 29, 2026, it adds `shippingRates` at creation and explicitly includes later updates with `allowedShippingCountries`, `phoneNumberRequired`, `shippingAddressRequired` or `emailRequired`. Both retain the `true` fallback and allow an explicit override, so developers who need billing collection can set it to `true` (November lines 18–26, December lines 18–26). November called `maxRows: 0` unlimited. December says it renders one row with the default `overflow: 'auto'` and moves remaining buttons into the menu. To show every button without a menu, set `overflow: 'never'`. Both captures prohibit a positive `maxRows` with `never`, keep `maxColumns: 0` unlimited and describe updates as merging into the existing configuration. When switching from a positive row limit, explicitly set `maxRows: 0` so the resulting configuration is compatible with `never`. Do not assume omission clears the existing limit (November lines 9–10 and 29–38, December lines 9–10 and 29–38). Both require valid `shippingRates` at creation or through `click` or `shippingaddresschange` when a shipping address is required (both captures, lines 51–54). The `shippingaddresschange` route is unavailable for Elements with Checkout Sessions, where the Session manages address changes (December 29 Shippingaddresschange event, lines 9–11). The wording changes establish neither a runtime change date nor an affected Stripe.js package version.

PASS · Pass. Question two accurately compares both captures at lines 18–26 and 29–38. December adds shippingRates at creation and four later-update exceptions, and describes one row with automatic overflow instead of unlimited rows. Both captures retain the override, merge behavior, overflow restriction and shipping prerequisite at lines 9–10, 24, 38 and 51–54. Resetting a positive row limit is supported practical guidance. Neither capture establishes a runtime rollout date or package version.

## S3448 · Update a Payment Element

`wiki/stripe-index.md` → `wiki/concepts/stripe-elements.md` → `wiki/sources/source-stripe-js-elements-object-update-payment-element.md` → `raw/stripe-js-elements-object-update-payment-element-2026-12-29.md`

**For “Update a Payment Element”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js browser reference lets developers call `element.update({layout: 'auto'})` on an initialized Payment Element to let Stripe select the layout, or specify `'accordion'` or `'tabs'`. The method shallow-merges options. Use `elements.fetchUpdates()` for PaymentIntent or SetupIntent changes (lines 7–19). A layout type alone uses its associated defaults. Radios, spacing and visible item count apply only to accordion. Five methods appear before “More” by default and `0` shows all available methods (lines 19–40). If the integration disables billing collection with `never`, it must supply that data to `stripe.confirmPayment` or Stripe will reject the payment. Optional address fields omitted by `if_required` need no resubmission (lines 95–108 and 119–125).

PASS · Pass. December 29 lines 7–19 establish the browser instance update, shallow merge and separate Intent refresh. Lines 19–40 support the layout choices and accordion limits. Lines 95–108 and 119–125 establish the confirmation requirement and optional address exception. All five quotes match their cited lines.

**What changed from November 7 to December 29 in “Update a Payment Element”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the Stripe.js Payment Element instance update reference listed `'accordion'` and `'tabs'`. On December 29, 2026, it also explicitly documented `'auto'`, letting browser developers ask Stripe to choose the layout on an existing Payment Element. Passing a type alone still uses that layout’s associated defaults (both captures, lines 7–19). The separate accordion `radios` setting already defaulted to `'auto'` in November (both captures, lines 24–32). The edit establishes neither a new default layout nor when runtime support began. December also shortened the Apple Pay recurring, deferred and automatic reload request descriptions. Both captures list the same request fields and require the deferred cancellation date and its time zone together if either is set (both captures, lines 206–252, especially 209, 228, 238–245).

PASS · Pass. Line 19 in both captures distinguishes November’s two named layouts from December’s explicit Stripe-selected option while preserving type-only defaults. Lines 24–32 distinguish the unchanged accordion radio default. Lines 206–252 confirm the Apple Pay wording edits and unchanged cancellation pairing. Neither capture establishes a new layout default or rollout date.

## S3449 · Checkout

`wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-js-embedded-checkout.md` → `raw/stripe-js-embedded-checkout-2026-12-29.md`

**For “Checkout”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference directs browser developers to create an embedded Checkout page with `stripe.createEmbeddedCheckoutPage(options)`. Supply exactly one Checkout Session secret option. Stripe favors `fetchClientSecret() => Promise<string>` for faster loading and still documents the deprecated direct `clientSecret` alternative (lines 11–28). The optional `onComplete() => void` runs on Session completion when `redirect_on_completion` is `if_required` or `never` (lines 29–30). The callback description does not establish successful payment. Create a DOM container and mount Checkout using its CSS selector or DOM element. An unmounted instance can be mounted again, but a destroyed instance cannot. Use `stripe.createEmbeddedCheckoutPage` for a replacement (lines 38–48, 56–60 and 68–76).

PASS · Pass. December lines 11–30 establish the browser creation method, mutually exclusive Session secret options, deprecation and optional completion callback for if_required or never. Lines 38–48, 56–60 and 68–76 support the container requirement, remounting after unmounting and irreversible destruction. Session completion alone establishes no payment outcome.

**What changed from November 7 to December 29 in “Checkout”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the Stripe.js embedded Checkout page reference listed `fetchClientSecret` and the deprecated `clientSecret` without explicitly requiring developers to choose exactly one. It documented the optional `onComplete` callback for Sessions with `redirect_on_completion` set to `if_required` (lines 19–26). On December 29, 2026, it explicitly requires `fetchClientSecret` unless developers supply `clientSecret`, prohibits passing both and documents the callback on Session completion for `if_required` or `never` (lines 19–30). November used `stripe.createEmbeddedCheckoutPage` in the creation signature but `checkout.createEmbeddedCheckoutPage` in the replacement instructions (lines 13 and 68–72). December consistently directs developers to `stripe.createEmbeddedCheckoutPage` (lines 13 and 72–76). Both captures allow remounting after unmounting and prohibit it after destruction (November lines 52–56 and 64–69, December lines 56–60 and 68–73). The edits resolve the receiver ambiguity and clarify configuration without establishing a new SDK release, rollout date or payment outcome.

PASS · Pass. November lines 19–26 and December lines 19–30 support the newly explicit secret selection rule and expanded callback wording. November lines 13 and 68–72 compared with December lines 13 and 72–76 confirm the corrected replacement method receiver. November lines 52–56 and 64–69 and December lines 56–60 and 68–73 preserve the same lifecycle rules. The comparison correctly avoids inferring a runtime release or rollout.

## S3450 · Create an embedded Checkout instance

`wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-js-embedded-checkout-create.md` → `raw/stripe-js-embedded-checkout-create-2026-12-29.md`

**For “Create an embedded Checkout instance”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference directs browser developers to call `stripe.createEmbeddedCheckoutPage(options)` to create an embedded Checkout instance (lines 7–9). Supply `fetchClientSecret() => Promise<string>` to resolve the Checkout Session’s client secret unless you pass the deprecated direct `clientSecret` option. Supply exactly one. Stripe favors the callback for faster loading (lines 13–22). If you provide `onComplete() => void`, Stripe.js calls it on Session completion when `redirect_on_completion` is `if_required` or `never` (lines 23–24). The callback alone does not establish payment success.

PASS · Pass. December 29 lines 7–9 identify the Stripe.js creation method. Lines 13–22 require exactly one client secret option and preserve the direct option’s deprecation. Lines 23–24 establish the optional completion callback for `if_required` or `never` without establishing payment success.

**What changed from November 7 to December 29 in “Create an embedded Checkout instance”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

The December 29, 2026 Stripe.js reference explicitly tells developers creating an embedded Checkout instance to supply exactly one of `fetchClientSecret` or `clientSecret` and includes `never` alongside `if_required` for the optional `onComplete` callback on Checkout Session completion (lines 7–9 and 13–24). November 7, 2026 showed the same creation method and both secret options without stating the exclusivity requirement. Its callback description mentioned only `if_required` (lines 7–9 and 13–20). Both captures favor `fetchClientSecret` for faster loading and mark direct `clientSecret` as deprecated. Developers can now see how to choose between the options and when to use the callback with `never`. The wording does not date a runtime rollout or specify an error for passing both options.

PASS · Pass. November 7 lines 7–9 and 13–20 and December 29 lines 7–9 and 13–24 support the comparison. December explicitly requires mutually exclusive secret options and adds `never` to the callback description. Both captures retain the same method and deprecation. Neither establishes a runtime rollout date or a specific error for supplying both options.

## S3451 · Destroy embedded Checkout

`wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-js-embedded-checkout-destroy.md` → `raw/stripe-js-embedded-checkout-destroy-2026-12-29.md`

**For “Destroy embedded Checkout”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference directs developers with an embedded Checkout instance to call `checkout.destroy()` to remove it from the DOM and destroy it. The destroyed instance cannot be reattached (lines 7–10). To create a new instance after unmounting the previous one, call `stripe.createEmbeddedCheckoutPage` on the `stripe` object (lines 12–13).

PASS · Pass. December 29 lines 7–10 establish that developers call `checkout.destroy()` on an embedded Checkout instance and cannot reattach it afterward. Lines 12–13 specify `stripe.createEmbeddedCheckoutPage` for creating a replacement after unmounting the previous instance. All five quotes match their locations.

**What changed from November 7 to December 29 in “Destroy embedded Checkout”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

The November 7, 2026 Stripe.js Destroy instructions told developers to call `checkout.createEmbeddedCheckoutPage` after unmounting the previous embedded Checkout instance (lines 12–13). The December 29, 2026 instructions specify `stripe.createEmbeddedCheckoutPage` for that step (lines 12–13). This clarifies that developers create the replacement on `stripe`. Both references still call `checkout.destroy()` on the existing instance, which removes it from the DOM and prevents reattachment (November 7 and December 29, lines 7–10). The edit does not establish a change in SDK runtime behavior or a release date.

PASS · Pass. November 7 and December 29 lines 12–13 change the creation method receiver from `checkout` to `stripe`. Lines 7–10 retain the same destruction and reattachment rules. The answer correctly distinguishes the wording correction from an SDK runtime change or release date. The historical discrepancy is preserved in source-stripe-js.md line 377.

## S3461 · Retrieve an Issuing card

`wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-js-issuing-retrieve-issuing-card.md` → `raw/stripe-js-issuing-retrieve-issuing-card-2026-12-29.md`

**For “Retrieve an Issuing card”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference lets developers using Stripe.js in the Issuing Elements flow retrieve an existing Issuing card with `stripe.retrieveIssuingCard`. No beta flag is needed unless they initialize Stripe.js with any `betas`, in which case they must include `issuing_elements_2`. Connect is one example (lines 7–15). The API ephemeral key secret and the nonce from `stripe.createEphemeralKeyNonce` must both correspond to the card ID passed to the method (lines 17–25). Developers can expand `number`, `cvc` or `pin.number` as needed and must still display the details in Elements after retrieval (lines 9–10 and 26–27).

PASS · Pass. December 29 lines 7–15 and 17–27 support Stripe.js retrieval in the Issuing Elements flow, conditional beta initialization, matching card IDs for the ephemeral key and nonce, expansion choices and separate display in Elements.

**What changed from November 7 to December 29 in “Retrieve an Issuing card”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe’s reference required developers to pass `issuing_elements_2` to the Stripe instance to access `stripe.retrieveIssuingCard` (line 11). On December 29, 2026, the reference says developers initializing Stripe.js without betas need no flag for this method. Developers specifying any `betas` must still include `issuing_elements_2`, with Connect given as an example (line 11). Both dates retain the same card ID matching rules for the ephemeral key and nonce, the same expansion choices and the separate Elements display step (both captures, lines 9–10 and 19–27). The edit documents a change in initialization guidance without establishing a rollout date or broader eligibility to display card details.

PASS · Pass. Line 11 in each capture establishes the change from a required beta flag to a flag required only when initializing with any betas. Connect is an example. Lines 9–10 and 19–27 in both captures confirm the unchanged display and card access instructions. The edit establishes neither a rollout date nor broader display eligibility.

## S3463 · Payment Intents

`wiki/stripe-index.md` → `wiki/concepts/stripe-payment-intents.md` → `wiki/sources/source-stripe-js-payment-intents.md` → `raw/stripe-js-payment-intents-2026-12-29.md`

**For “Payment Intents”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference lets a web integration confirm a PaymentIntent with Payment Element data or manual `confirmParams`. Deferred collection requires both `elements` and the Intent's `clientSecret`. Otherwise provide the secret unless Elements contains it, and provide Elements if omitting the secret. Generic `confirmParams` excludes `setup_future_usage`, and a previously collected token or payment method ID cannot be combined with `elements`. Stripe.js attempts required authentication and redirects after successful confirmation by default. With `redirect: 'if_required'`, successful non-redirect methods resolve with `{paymentIntent}` and the integration must separately handle redirect methods (lines 12–75). Method-specific conditions matter. Affected Affirm accounts must supply `shipping` or receive `missing_required_parameter`. BLIK takes the customer's six-digit code under `payment_method_options.blik.code`. Boleto displays the voucher by default unless the integration sets `handleActions: false` for manual handling. WeChat Pay specifies client `web` and requires the attached method's ID alongside that setting (lines 419–496, 880–911, 919–952, 3088–3122). For Customer Balance always send `handleActions: false`. Sufficient funds yield `succeeded`. Insufficient funds without `funding_type` produce `payment_intent_customer_balance_insufficient_funds` with `error.payment_intent.status` of `requires_payment_method`. With funding configured under `payment_method_options.customer_balance`, insufficient funds yield `requires_action` and bank transfer instructions. EU transfers require EU details. Indonesian details remain despite omission from the listed types (lines 1026–1087). Retrieve an Intent with its client secret. For ACH or Canadian debit, verify microdeposits only in `requires_action` with `verify_with_microdeposits`. Failure can arrive directly or through `payment_intent.payment_failed`. Server-first `handleNextAction` and manual card `handleCardAction` throw outside `requires_action` (lines 3256–3297, 3336–3388). For browser fraud signals use Stripe.js if already loaded or Radar.js otherwise, load only one per page and continue without a session ID on error (lines 3299–3328). The capture establishes no live account eligibility or payment outcome.

PASS · Pass. The first answer correctly identifies the browser integration, confirmation prerequisites, redirect behavior, method-specific requirements, Customer Balance error handling, verification conditions and Radar fallback. December lines 12–75, 419–496, 880–952, 1018–1087, 3088–3122 and 3256–3388 support these claims. Indonesian transfer support remains unresolved, and the answer makes no live eligibility claim.

**What changed from November 7 to December 29 in “Payment Intents”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026 the Stripe.js Boleto private-beta instructions told integrations to set `handleActions: false` and manage voucher display. On December 29, 2026 `true` is the documented default and displays the voucher, with `false` for manual handling (November 945–949, December 947–952). December adds an Affirm warning that some accounts fail confirmation with `missing_required_parameter` if `shipping` is omitted (both dates 445, 470, 491). For an attached WeChat Pay method, November allowed no additional data. December directs the integration to pass its ID as `payment_method` and set `payment_method_options.wechat_pay.client` to `web` (November 3119–3142, December 3093–3122). For insufficient Customer Balance without `funding_type`, November described a `requires_payment_method` response. December documents a failed confirmation with `decline_code` `payment_intent_customer_balance_insufficient_funds` and the same status inside `error.payment_intent`. Sufficient funds still yield `succeeded` regardless of funding type, insufficient funds with funding yield `requires_action` and transfer instructions, and `handleActions: false` remains mandatory (November 1026–1052, December 1029–1055). December nests funding under `payment_method_options.customer_balance` and replaces the listed US, EU, GB, JP and MX `_bank_account` types with `_bank_transfer` values. EU details remain required under the renamed EU type. The retained `id_bank_account` details conflict with its omission from the type list, leaving support uncertain (November 1063–1082, December 1066–1087). BLIK's six-digit `code` moves under `payment_method_options.blik` (November 897–900, December 897–902). ACH corrects `checkings` to `checking` without changing the default (both 276–277). FPX clarifies self-collected bank codes and Sofort clarifies bank country (November 1330–1335, 2837–2849, December 1335–1340, 2811–2823). December omits the separate iDEAL Element example and clarifies collection without an Element. Derived SEPA still needs a Customer and `off_session`, with billing details for self-collected iDEAL data (November 1555–1645, December 1560–1619). Direct SEPA drops the explicit exclusivity claim but retains `off_session` for reuse without the customer present and Customer attachment at `processing` (November 2689–2697, December 2663–2671). Neither omission proves a runtime support change. December adds Radar.js for pages without Stripe.js, says to load only one library and preserves the non-blocking error fallback (November 3319–3328, December 3299–3328). Generic confirmation and successful redirect defaults remain unchanged (both 12–75). The captures identify no specific SDK release, rollout or change in account eligibility.

PASS · Pass. The second answer accurately distinguishes the Boleto default, Affirm warning, BLIK nesting, Customer Balance error and funding fields, WeChat Pay inputs, collection clarifications, SEPA wording and Radar.js guidance. Decisive November and December comparisons include 945–949 versus 947–952, 1026–1082 versus 1029–1087, 1555–1645 versus 1560–1619, 2689–2697 versus 2663–2671, 3119–3142 versus 3093–3122 and 3319–3328 versus 3299–3328. It preserves unchanged conditions and avoids inferring runtime changes or a release date.

## S3466 · Confirm an Affirm payment

`wiki/stripe-index.md` → `wiki/concepts/stripe-payment-intents.md` → `wiki/sources/source-stripe-js-payment-intents-confirm-affirm-payment.md` → `raw/stripe-js-payment-intents-confirm-affirm-payment-2026-12-29.md`

**For “Confirm an Affirm payment”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference says that integrations using `stripe.confirmAffirmPayment` for accounts requiring shipping details must supply `data.shipping` or confirmation fails with `missing_required_parameter`. It does not identify those accounts (lines 24–33, 55–58 and 76–79). When the customer submits the Affirm form, the integration calls the method with the PaymentIntent’s client secret. Confirmation requires an attached PaymentMethod. The integration can supply an existing ID or billing details for Stripe.js to create and attach one. An already attached method generally needs no additional data, subject to the shipping requirement (lines 7–14, 21–29, 47–53 and 73–74). Stripe.js redirects the customer for authorization by default. Set `options.handleActions` to `false` to manage the redirect manually. The customer returns to `return_url` after authorization (lines 10–11 and 34–41). While waiting, disable resubmission and show an indicator. On error, display the error, re-enable the form and hide the indicator (lines 17–19).

PASS · Pass. December 29 lines 7–19, 21–41, 43–61 and 69–82 support the integration’s action, customer authorization, PaymentMethod alternatives, shipping exception, redirect default and error handling. The answer correctly leaves affected accounts unidentified.

**What changed from November 7 to December 29 in “Confirm an Affirm payment”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the Stripe.js `stripe.confirmAffirmPayment` reference described `shipping` without saying which accounts needed it or what omission would cause (lines 30–33, 55–58 and 76–79). On December 29, 2026, the general argument description and both the new and existing PaymentMethod branches explicitly say some accounts must provide `shipping`. For those accounts, omission causes confirmation to fail with `missing_required_parameter` (lines 30–33, 55–58 and 76–79). Both captures say an already attached PaymentMethod generally allows confirmation without additional data (lines 12–14). Integrators should still supply shipping details when their account requires them. The edit establishes neither a universal requirement nor an enforcement start date, and it does not identify affected accounts.

PASS · Pass. November 7 and December 29 lines 30–33, 55–58 and 76–79 confirm that all three shipping descriptions gained the account-specific requirement and `missing_required_parameter` error. Lines 12–14 retain the attached PaymentMethod guidance. The answer correctly avoids inferring universal applicability or an enforcement start date.

## S3471 · Confirm a BLIK payment

`wiki/stripe-index.md` → `wiki/concepts/stripe-blik.md` → `wiki/sources/source-stripe-js-payment-intents-confirm-blik-payment.md` → `raw/stripe-js-payment-intents-confirm-blik-payment-2026-12-29.md`

**For “Confirm a BLIK payment”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference tells developers using the BLIK Payments with Payment Methods flow to call `stripe.confirmBlikPayment` when the customer submits the payment form. Supply the `PaymentIntent` client secret and request data, including the customer’s six-digit code at `data.payment_method_options.blik.code` (lines 7–10 and 16–27). Stripe.js confirms the `PaymentIntent` and automatically prompts the customer to authorize the transaction. The prompt alone does not prove payment success. Set `options.handleActions` to `false` to determine confirmation success or failure manually (lines 9–10 and 33–36). The call may take several seconds. Prevent resubmission and show a waiting indicator during the call. On an error result, display the error to the customer, re-enable the form and hide the indicator (lines 12–14).

PASS · Pass. December 29 lines 7–17, 19–27 and 33–36 support the developer’s call on customer form submission, the client secret and six-digit code, the authorization prompt, form recovery and optional manual confirmation checks. The answer does not equate the prompt with payment success.

**What changed from November 7 to December 29 in “Confirm a BLIK payment”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

The November 7, 2026 Stripe.js reference listed the customer’s six-digit code at `data.payment_method_options.code` (lines 19–25). The December 29, 2026 reference adds a BLIK-specific object, so developers following it should pass the code at `data.payment_method_options.blik.code` when calling `stripe.confirmBlikPayment` (lines 19–27). Both captures retain the same form-submission trigger, automatic customer authorization prompt, waiting and error recovery guidance, and `handleActions` option for manual confirmation checks (November lines 7–17 and 31–34, December lines 7–17 and 33–36). The documentation corrects the nesting without identifying an SDK version change or establishing that Stripe began rejecting the earlier path.

PASS · Pass. November 7 lines 19–25 place code directly under payment_method_options. December 29 lines 19–27 insert blik before code. Lines 7–17 in both captures and November lines 31–34 versus December lines 33–36 confirm unchanged invocation, form handling and manual checks. The edit establishes no SDK release or runtime rejection of the earlier path.

## S3472 · Confirm a Boleto payment

`wiki/stripe-index.md` → `wiki/concepts/stripe-payment-intents.md` → `wiki/sources/source-stripe-boleto-accept-payment.md` → `raw/stripe-js-payment-intents-confirm-boleto-payment-2026-12-29.md`

**For “Confirm a Boleto payment”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference says the browser integration displays the Boleto voucher automatically by default. Set `options.handleActions` to `false` if the integration will handle next actions itself. In the Boleto Payment Methods flow, call `stripe.confirmBoletoPayment` with the PaymentIntent's client secret when the customer submits the form. Confirmation needs an attached PaymentMethod. The integration can supply collected data to create and attach one, pass an existing ID or omit additional data if a method is already attached (lines 7–16 and 23–38). For collected data, supply a Brazilian CPF/CNPJ, billing name, email and address. First and last names must each contain at least two characters, the CEP must be eight digits and the country must be `BR` (lines 40–69). Stripe advises blocking resubmission and showing a waiting indicator during the call, then displaying any returned error, re-enabling the form and hiding the indicator on error (lines 19–21). The reference leaves additional requirements to the integration guide and does not establish account eligibility or successful payment from voucher display (lines 11–12 and 33–38).

PASS · Pass. December 29 lines 7–21, 23–38, 40–69 and 77–96 support the browser integration's confirmation timing, PaymentMethod choices, collected-data constraints, error handling and voucher display default. The answer appropriately limits claims about eligibility and payment completion.

**What changed from November 7 to December 29 in “Confirm a Boleto payment”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe.js instructed the browser integration to set `handleActions` to `false` because the described Boleto private beta left next actions such as voucher display to the integration (lines 33–37). On December 29, 2026, the reference says `handleActions` defaults to `true` and Stripe.js displays the voucher. Set `false` if the integration will handle next actions itself (lines 33–38). Both captures still instruct the integration to call `stripe.confirmBoletoPayment` with the PaymentIntent's client secret on customer form submission and allow collected data, an existing PaymentMethod ID or an already attached method without additional data (both dates, lines 7–16 and 23–31). The collected-data limits remain at least two characters each for first and last names, an eight-digit CEP and country `BR` (November 7, lines 52–68, December 29, lines 53–69). The edit changes the documented default guidance for voucher display. It does not identify the previous runtime default, a release version, a rollout date or universal availability beyond private beta.

PASS · Pass. November 7 lines 33–37 and December 29 lines 33–38 establish the change from private-beta instructions to set `handleActions` to `false` to documented automatic voucher display by default with optional manual handling. Both captures at lines 7–16 and 23–31, plus November lines 52–68 and December lines 53–69, support the unchanged conditions. The answer correctly avoids inferring a previous runtime default, release boundary, rollout date or universal availability.

## S3475 · Confirm a Customer Balance payment

`wiki/stripe-index.md` → `wiki/concepts/stripe-customer-balance.md` → `wiki/sources/source-stripe-js.md` → `raw/stripe-js-payment-intents-confirm-customer-balance-payment-2026-12-29.md`

**For “Confirm a Customer Balance payment”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference directs the browser integration to call `stripe.confirmCustomerBalancePayment` when the customer submits the payment form. Use the PaymentIntent’s client secret, set `data.payment_method.customer_balance` to `{}` when supplying collected payment method data and always send `options.handleActions` set to `false`. The integration handles the next actions itself (lines 7–14, 25–42, 48–51). A cash balance at least equal to the amount yields `succeeded` regardless of funding settings. If the balance falls short without `funding_type`, confirmation fails with `decline_code` equal to `payment_intent_customer_balance_insufficient_funds` and `error.payment_intent.status` equal to `requires_payment_method`. With `funding_type` set to `bank_transfer` under `data.payment_method_options.customer_balance`, a shortfall yields `requires_action`. Display `paymentIntent.next_action.display_bank_transfer_instructions` so the customer can fund the balance. This state does not establish payment success (lines 16–19, 53–62). For `eu_bank_transfer`, supply `bank_transfer.eu_bank_transfer.country` using `DE`, `ES`, `FR`, `IE` or `NL`. The reference still requires bank `bca` or `bni` for `id_bank_account` despite omitting that type from its list, leaving Indonesian support unresolved (lines 61–72).

PASS · Pass. December lines 7–23, 25–42 and 48–74 support the browser integration’s role, submission trigger, client secret, manual next actions, three balance outcomes, decline handling and funding configuration. The answer preserves the unresolved Indonesian type discrepancy and distinguishes funding instructions from payment success.

**What changed from November 7 to December 29 in “Confirm a Customer Balance payment”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the Stripe.js browser reference described insufficient customer cash without `funding_type` as a PaymentIntent response with `requires_payment_method`. On December 29, 2026, it explicitly locates that status in `error.payment_intent` and identifies `payment_intent_customer_balance_insufficient_funds` as the error’s `decline_code`. Browser integrations calling `stripe.confirmCustomerBalancePayment` with the PaymentIntent’s client secret on form submission should check the error result for this shortfall. Both captures describe `succeeded` when the balance covers the payment regardless of funding type, and `requires_action` with bank instructions when the balance falls short and funding is specified. Both require `options.handleActions` set to `false`, leaving the integration responsible for displaying the instructions (both captures, lines 7–19, 25–26, 38–42). November placed `funding_type` and `bank_transfer` directly under `data.payment_method_options` and listed six `_bank_account` types. December nests both fields under `data.payment_method_options.customer_balance`, lists five `_bank_transfer` types and changes the required EU details from `eu_bank_account.country` to `eu_bank_transfer.country` with unchanged country choices. December retains the conditional requirement for bank `bca` or `bni` while omitting `id_bank_account` from the type list. Use the December field paths for the documented request. The edits do not establish Indonesian support, runtime removal of earlier values or a rollout date (November lines 53–72, December lines 53–74).

PASS · Pass. Both captures at lines 16–19 and 38–42 establish the revised error wording and unchanged confirmation outcomes and handleActions requirement. November lines 53–72 and December lines 53–74 establish the changed nesting, transfer types and EU field path, alongside the retained Indonesian subsection. The answer correctly avoids inferring runtime removal, availability or rollout timing.

## S3477 · Confirm an FPX payment

`wiki/stripe-index.md` → `wiki/concepts/stripe-fpx.md` → `wiki/sources/source-stripe-js-payment-intents-confirm-fpx-payment.md` → `raw/stripe-js-payment-intents-confirm-fpx-payment-2026-12-29.md`

**For “Confirm an FPX payment”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference directs browser integrations to call `stripe.confirmFpxPayment` with the PaymentIntent's client secret when the customer submits the FPX form. For self-collected data, supply the customer's bank code in `data.payment_method.fpx.bank`. The separate Element path uses an `fpxBank` Element in `data.payment_method.fpx` (lines 7–11, 22–29, 40–50 and 74–86). Confirmation requires an attached PaymentMethod. The method can create and attach one from supplied data, accept an existing ID or proceed without additional data if one is already attached (lines 13–15 and 58–66). `options.handleActions` defaults to `true` for automatic authorization redirects. Set it to `false` to handle the redirect manually. The customer returns to `return_url` after authorization, which alone does not prove payment success (lines 9–11 and 31–38). Stripe recommends blocking resubmission and showing a waiting indicator while confirmation runs. On error, display the error, re-enable the form and hide the indicator (lines 18–20).

PASS · Pass. December 29 lines 7–38, 40–50, 58–66 and 74–86 support the browser integration, submission trigger, client secret, PaymentMethod inputs, redirect default and manual override, and error handling. The answer correctly avoids treating the customer's return as proof of payment.

**What changed from November 7 to December 29 in “Confirm an FPX payment”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the Stripe.js `stripe.confirmFpxPayment` section for self-collected data told developers to use data collected by an `fpxBank` Element while already listing `payment_method.fpx.bank` (lines 74–83). On December 29, 2026, it explicitly tells developers collecting the data themselves to pass the customer's bank code in that field (lines 74–83). This resolves which input to supply. Both dates retain the separate `fpxBank` Element path (lines 40–50), the requirement for an attached PaymentMethod that the method can create and attach during confirmation (lines 13–15), and `handleActions` defaulting to `true` with `false` for manual authorization redirects (lines 34–38). The wording change establishes neither a new bank-code field nor a change in SDK availability or runtime behavior.

PASS · Pass. November 7 and December 29 lines 74–83 show that line 79 changed from Element-based wording to the customer's bank code while the nested bank field remained. Lines 13–15, 34–38 and 40–50 preserve the attachment requirement, redirect settings and separate Element path. The edit establishes no change in runtime behavior or availability.

## S3480 · Confirm an iDEAL payment

`wiki/stripe-index.md` → `wiki/concepts/stripe-ideal.md` → `wiki/sources/source-stripe-js-payment-intents-confirm-ideal-payment.md` → `raw/stripe-js-payment-intents-confirm-ideal-payment-2026-12-29.md`

**For “Confirm an iDEAL payment”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference tells developers to call `stripe.confirmIdealPayment` with the `PaymentIntent` client secret when the customer submits the iDEAL payment form. Confirmation requires an attached `PaymentMethod`. Developers can pass an existing ID or data to create and attach a method, or omit additional data if a method is already attached (lines 7–15, 22–30). For self-collected data, collect the bank without an `Element` and pass `payment_method.ideal.bank`. To create a SEPA Direct Debit method from those bank details, set `setup_future_usage` to `off_session`, set `customer` on the `PaymentIntent` and include `payment_method.billing_details` in the self-collected object. The new SEPA method attaches to that customer (lines 67–92). Stripe.js redirects the customer for authorization by default. Set `options.handleActions` to `false` to handle that redirect manually. The customer returns to `return_url` after authorization, which alone does not establish payment success (lines 9–11, 31–32, 39–43). While waiting, Stripe recommends blocking resubmission and showing an indicator. On error, show the customer the error, restore the form and hide the indicator (lines 18–20).

PASS · Pass. December 29 lines 7–43 and 67–92 support the developer action, customer submission trigger, PaymentMethod prerequisites, redirect default and manual override, error handling and conditional SEPA setup. The answer correctly avoids treating the return redirect as proof of payment success.

**What changed from November 7 to December 29 in “Confirm an iDEAL payment”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the Stripe.js `stripe.confirmIdealPayment` reference described a dedicated `idealBank` Element path and repeated the Element instruction under self-collected data, where it also described a bank object (lines 45–74, 98–114). On December 29, 2026, the separate Element section is absent and the self-collected path explicitly directs developers to collect data without an `Element` and supply the bank through `payment_method.ideal.bank` (lines 39–50, 67–83). This resolves which input to use for self-collected confirmation. Both dates retain the existing-ID and already-attached `PaymentMethod` options and automatic authorization redirect unless developers set `handleActions` to `false` (both captures, lines 9–15, 28–43). For SEPA Direct Debit setup with `setup_future_usage` set to `off_session`, both still require a `customer` on the `PaymentIntent` and `billing_details` for the self-collected object. The new SEPA method attaches to that customer (November lines 108–123, December lines 77–92). The documentation change establishes no SDK version cutoff, deprecation or runtime removal of `idealBank`.

PASS · Pass. November 7 lines 45–74 and 98–123 establish the separate idealBank Element path and conflicting self-collected instruction. December 29 lines 39–50 and 67–92 show the omitted section and explicit collection without an Element. Both captures retain the bank field, conditional billing details, Customer requirement and redirect options. The edit establishes no runtime removal, deprecation or SDK cutoff.

## S3495 · Confirm a SEPA Debit payment

`wiki/stripe-index.md` → `wiki/concepts/stripe-sepa-debit.md` → `wiki/sources/source-stripe-js-payment-intents-confirm-sepa-debit-payment.md` → `raw/stripe-js-payment-intents-confirm-sepa-debit-payment-2026-12-29.md`

**For “Confirm a SEPA Debit payment”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference directs browser integrations using the SEPA Direct Debit Payment Methods flow to call `stripe.confirmSepaDebitPayment` with the PaymentIntent’s client secret when the customer submits the form. The integration guide covers additional requirements (lines 7–12 and 23–24). Confirmation requires an attached PaymentMethod. Stripe.js can create and attach one from an `iban` Element or a self-collected IBAN, both requiring billing `name` and `email`. The integration can instead pass an existing PaymentMethod ID or omit `data` if the method is already attached (lines 14–17, 29–31, 42–56, 64–79 and 87–106). For future payments without the customer present, set `data.setup_future_usage` to `off_session`. If the Intent specifies a `customer`, Stripe attaches the PaymentMethod to that Customer when the Intent enters `processing`, which does not establish payment success (lines 32–40). Stripe recommends blocking resubmission and showing a waiting indicator during the potentially several-second call. On error, show the customer the error, re-enable the form and hide the indicator (lines 19–21).

PASS · Pass. December 29 lines 7–24 establish the browser confirmation trigger, client secret, PaymentMethod prerequisite and error handling. Lines 26–40, 42–56, 64–79 and 87–106 support the input alternatives, billing requirements and conditional Customer attachment at processing. The answer correctly avoids equating processing with payment success.

**What changed from November 7 to December 29 in “Confirm a SEPA Debit payment”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

For Stripe.js `stripe.confirmSepaDebitPayment`, the November 7, 2026 reference explicitly said SEPA Direct Debit accepted only `off_session` for `data.setup_future_usage` (lines 32–35). The December 29, 2026 reference still directs developers to set `off_session` for reuse and explains that future payments can occur without the customer present. It drops the explicit exclusivity statement (lines 32–35). Both versions say that if the PaymentIntent specifies a `customer`, Stripe attaches the PaymentMethod to that Customer when the Intent enters `processing` (lines 35–40 in both captures). The documented setting for this use case remains unchanged. The edit does not establish that `on_session` became valid or that Stripe changed runtime enforcement.

PASS · Pass. November 7 lines 32–35 explicitly restrict reuse to `off_session`. December 29 lines 32–35 retain that setting and explain future payments without the customer present while dropping the exclusivity statement. Both captures preserve conditional Customer attachment at processing in lines 35–40. The edit establishes neither `on_session` support nor changed runtime enforcement.

## S3496 · Confirm a Sofort payment

`wiki/stripe-index.md` → `raw/stripe-js-payment-intents-confirm-sofort-payment-2026-12-29.md`

**For “Confirm a Sofort payment”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference directs a browser integration to call `stripe.confirmSofortPayment` with the PaymentIntent’s client secret when the customer submits the Sofort payment form. Confirmation needs an attached PaymentMethod. The integration can supply an existing ID or data to create and attach a method, or omit additional data if one is already attached (lines 7–15 and 22–30). Stripe.js redirects the customer for authorization by default, with a return to `return_url` after authorization. Set `options.handleActions` to `false` to manage the redirect manually (lines 9–11 and 39–43). Stripe recommends preventing resubmission and showing a waiting indicator during the call. On error, display the error, re-enable the form and hide the indicator (lines 18–20). For collected data, `payment_method.sofort.country` identifies the customer’s bank country. To derive a SEPA Direct Debit PaymentMethod from the Sofort bank details, set `setup_future_usage` to `off_session` and set a Customer on the PaymentIntent. The new method attaches to that Customer. The collected-data variant requires `billing_details` under that setting and lists name and email (lines 33–37 and 67–92). The capture establishes neither live eligibility nor payment success.

PASS · Pass. December lines 7–15, 18–37, 39–43 and 67–92 support the browser integration’s role, confirmation inputs, redirect default and override, error guidance and conditional SEPA setup. All three quotes match lines 10, 42 and 72.

**What changed from November 7 to December 29 in “Confirm a Sofort payment”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, line 72 described the collected `payment_method` object in terms of the customer’s name. On December 29, 2026, line 72 instead identifies the country of the customer’s bank. Both captures already defined `payment_method.sofort.country` as the bank country code and listed name and email under `billing_details`, which the collected-data variant requires for `setup_future_usage` set to `off_session` (November lines 73–83 and December lines 73–83). The revised introduction clarifies which field identifies the bank country without establishing a new validation rule or removing the billing condition. November line 42 linked to manual redirect instructions, while December line 42 retains the instruction as plain text. Both versions tell the integration to set `options.handleActions` to `false` for manual authorization redirects and give `true` as the default (November lines 39–43 and December lines 39–43). The edits establish no change in SDK behavior or live availability.

PASS · Pass. Both captures at lines 39–43 and 67–83 confirm the change from customer name to bank country and the removal of the manual redirect hyperlink. The country field, conditional billing requirement and redirect default remain unchanged. The edits establish no new validation rule, SDK behavior or live availability.

## S3500 · Confirm an ACH Direct Debit payment

`wiki/stripe-index.md` → `wiki/concepts/stripe-ach-direct-debit.md` → `wiki/sources/source-stripe-js-payment-intents-confirm-us-bank-account-payment.md` → `raw/stripe-js-payment-intents-confirm-us-bank-account-payment-2026-12-29.md`

**For “Confirm an ACH Direct Debit payment”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference documents how a browser integration calls `stripe.confirmUsBankAccountPayment` with the PaymentIntent’s client secret to record the customer’s authorization for an ACH Direct Debit payment. The PaymentIntent needs an attached PaymentMethod. Stripe recommends `stripe.collectBankAccountForPayment` to collect and attach it automatically. The integration can also supply an existing PaymentMethod ID or manually collected details through `data.payment_method` (lines 7–22 and 24–43). For manual collection, the customer’s billing name is required, with at least two characters each for the first and last names. Providing an email enables mandate and microdeposit emails. The bank account type can be `checking` or `savings` and defaults to `checking` if omitted (lines 45–67). Recording authorization does not establish that the payment succeeded.

PASS · Pass. December 29 lines 7–22 and 24–43 support the integration’s authorization action, client secret, attached PaymentMethod requirement and collection alternatives. Lines 45–67 support the manual billing requirements, email purpose, account types and default. The answer correctly avoids inferring payment success or account eligibility.

**What changed from November 7 to December 29 in “Confirm an ACH Direct Debit payment”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

For integrations manually supplying bank details to Stripe.js `stripe.confirmUsBankAccountPayment`, the December 29, 2026 reference clarifies the spelling of `data.payment_method.us_bank_account.account_type`. November 7, 2026 listed “checkings or savings” while already giving “checking” as the default (lines 45–50 and 58–67). December 29 explicitly lists `checking` and `savings` and retains `checking` when omitted (lines 45–50 and 58–67). Use `checking` when explicitly specifying a checking account. Both captures still require a billing name with at least two characters each for the first and last names, and providing an email enables mandate and microdeposit emails (November 7 and December 29, lines 51–57). The wording correction establishes no change to runtime validation or the default.

PASS · Pass. Both captures at lines 45–67 establish the self-collected payment scope. November 7 line 67 says “checkings or savings” and December 29 line 67 specifies `checking` or `savings`. Both retain `checking` as the default. The answer accurately explains the spelling correction without inferring changed runtime validation. Lines 51–57 confirm the unchanged billing conditions.

## S3501 · Confirm a WeChat Pay payment

`wiki/stripe-index.md` → `wiki/concepts/stripe-payment-intents.md` → `wiki/sources/source-stripe-js-payment-intents-confirm-wechat-pay-payment.md` → `raw/stripe-js-payment-intents-confirm-wechat-pay-payment-2026-12-29.md`

**For “Confirm a WeChat Pay payment”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference directs a web integration to call `stripe.confirmWechatPayPayment` with the `PaymentIntent` client secret when the customer submits the WeChat Pay form. Confirmation needs an attached `PaymentMethod`. Stripe.js can create and attach one from billing details or use an existing ID. If already attached, pass its ID as `data.payment_method` and set `data.payment_method_options.wechat_pay.client` to `web` (lines 7–13, 20–34 and 41–61). Stripe.js handles the next action for customer authorization unless the integration takes over QR display by setting `options.handleActions` to `false`. QR display can take several seconds. Stripe recommends blocking resubmission and showing a waiting indicator, then displaying any error, re-enabling the form and hiding the indicator on error (lines 10, 16–18 and 36–39). Displaying the QR code does not establish payment success.

PASS · Pass. December 29 lines 7–13, 20–34 and 41–61 support the caller, submission trigger, client secret, attachment conditions and web client setting. Lines 10, 16–18 and 36–39 support customer authorization, manual QR display and waiting and error guidance. QR display alone does not establish payment success.

**What changed from November 7 to December 29 in “Confirm a WeChat Pay payment”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe.js callers could omit additional data when the `PaymentMethod` was already attached to the `PaymentIntent` (lines 7–13). On December 29, 2026, the web reference directs callers in that case to pass the method ID as `data.payment_method` and set `data.payment_method_options.wechat_pay.client` to `web` when calling `stripe.confirmWechatPayPayment` (lines 7–13 and 23–34). Update calls that previously supplied only the client secret for an attached method. Both captures retain the optional `data` and `options` signature, automatic method creation and attachment, and `handleActions` set to `false` for manual QR display (November lines 7–12 and 30–33, December lines 7–12 and 36–39). The revised instructions establish no specific SDK release, runtime rollout date or failure behavior for omitted fields.

PASS · Pass. November 7 line 13 permits omission of additional data for an attached PaymentMethod. December 29 lines 13 and 23–34 direct callers to supply its ID and the web client setting. Both captures retain the optional signature and automatic attachment at lines 7–12, with manual QR display at November lines 30–33 and December lines 36–39. The comparison correctly avoids inferring a runtime rollout, SDK release or omission error.

## S3503 · Create a Radar session

`wiki/stripe-index.md` → `raw/stripe-js-payment-intents-create-radar-session-2026-12-29.md`

**For “Create a Radar session”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference tells web developers how to associate client browser information with a Radar Session ID that they can pass to Stripe when creating charges and payment methods to help detect fraud. On pages already loading Stripe.js, use `stripe.createRadarSession()`. To collect browser fraud signals without Stripe.js, initialize Radar.js with your publishable key. Load only one library per page (lines 7–13 and 29). The Radar.js example calls `radar.createRadarSession()`, sends `result.radarSession.id` to the server on success and continues without an ID on error (lines 16–25). Stripe explicitly advises keeping the Stripe.js call non-blocking and continuing charges without the ID if it fails (line 34). Do not send personally identifiable information with the sample test key. Replace it with your own key or sign in to create an object for your account (lines 31–32).

PASS · Pass. December lines 7–13 and 29 establish the browser method, purpose, library choice and publishable-key condition. Lines 16–25 illustrate the Radar.js success and error paths. Lines 31–34 preserve the sample-key warning and non-blocking Stripe.js fallback. All three quotes match their stated lines.

**What changed from November 7 to December 29 in “Create a Radar session”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the reference described `stripe.createRadarSession()` for associating browser information with a session ID and advised continuing charges without the ID on error (lines 7–9 and 14). December 29, 2026 retains that purpose and fallback (lines 7–11 and 34) and adds a library choice. Reuse Stripe.js if the page already loads it. Otherwise, to collect signals without Stripe.js, initialize Radar.js with a publishable key. Load only one library per page (lines 9, 13 and 29). The added example uses the Endive Radar.js script, calls `radar.createRadarSession()`, continues without an ID on error and passes `result.radarSession.id` to the server on success (lines 16–25). Both captures prohibit sending personally identifiable information with the sample test key (November lines 11–12 and December lines 31–32). The edit explains how to avoid loading both libraries. It establishes neither an Endive minimum version nor a launch date or change in live availability.

PASS · Pass. November lines 7–14 and December lines 7–11 and 31–34 establish the unchanged purpose, sample-key warning and error guidance. December lines 9 and 13–29 add standalone Radar.js initialization, the example and the one-library rule. The answer correctly distinguishes the Endive example from a minimum version requirement and avoids inferring a launch date or live availability.

## S3509 · Payment Methods

`wiki/stripe-index.md` → `wiki/concepts/stripe-payment-methods.md` → `wiki/sources/source-stripe-js-payment-methods.md` → `raw/stripe-js-payment-methods-2026-12-29.md`

**For “Payment Methods”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference describes how developers can call `stripe.createPaymentMethod` in the browser to convert payment information collected by Elements into a PaymentMethod for a server API call. A PaymentMethod represents the customer's instrument and can be used with a PaymentIntent to collect payment or saved on a Customer for future payments (lines 5–17). Developers can supply type-specific `paymentMethodData` or pass the `elements` instance used to create the Payment Element with API parameters under `params`. Particular payment methods may require billing details (lines 19–41 and 49–63). Most integrations can skip explicit creation because methods such as `stripe.confirmCardPayment` and `stripe.confirmPayment` automatically create a PaymentMethod when confirming a PaymentIntent (lines 17 and 55). Creation alone does not establish payment success.

PASS · Pass. December 29 lines 7–17, 19–41 and 49–63 support the developer’s use of both creation forms, the server handoff, conditional billing details and automatic creation during PaymentIntent confirmation. Creation alone establishes no payment outcome.

**What changed from November 7 to December 29 in “Payment Methods”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the Stripe.js `stripe.createPaymentMethod(paymentMethodData)` list included `fpx` for an `fpx` Element and `ideal` for an `idealBank` Element alongside the customer's `fpx[bank]` and `ideal[bank]` fields (lines 28–37). On December 29, 2026, developers still find both bank fields, but the two separate Element entries are absent (lines 26–35). The Payment Element form still uses the Elements instance that created it, and both forms retain the advice that most integrations can rely on automatic creation during PaymentIntent confirmation (November 7, lines 17 and 53–67 and December 29, lines 17 and 49–63). The documentation edit identifies no SDK release, runtime removal or mandatory migration to bank fields.

PASS · Pass. November 7 lines 28–37 and December 29 lines 26–35 show that the `fpx` and `ideal` Element entries disappeared while both bank fields remained. November lines 17 and 53–67 and December lines 17 and 49–63 confirm unchanged confirmation guidance and Payment Element inputs. The edit establishes no SDK release, runtime removal or required migration.

## S3510 · Create a PaymentMethod

`wiki/stripe-index.md` → `raw/stripe-js-payment-methods-create-payment-method-2026-12-29.md`

**For “Create a PaymentMethod”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference describes how browser developers can call `stripe.createPaymentMethod(paymentMethodData)` to convert payment information collected by Elements into a PaymentMethod they can safely pass to their server for an API call. Most integrations can skip this separate step because methods such as `stripe.confirmCardPayment` automatically create a PaymentMethod when confirming a PaymentIntent (lines 7–11). Inputs depend on the payment method type, and particular types may require billing details (lines 13–35).

PASS · Pass. December lines 7–11 support browser-side creation from Elements data, server use and automatic creation during PaymentIntent confirmation for most integrations. Lines 13–35 support type-specific inputs and conditional billing details.

**What changed from November 7 to December 29 in “Create a PaymentMethod”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the Stripe.js `paymentMethodData` list described `fpx` as an `fpx` Element and `ideal` as an `idealBank` Element, alongside `fpx[bank]` and `ideal[bank]` (lines 22–25 and 28–31). On December 29, 2026, the list omits those two Element entries but still describes both bank fields as the customer's bank (lines 20–29). Developers can still find the bank fields here, but the revised list no longer documents those Element inputs. The edit establishes no runtime cutoff, mandatory replacement or change in payment method availability. Both captures retain the same explicit creation method and advice that most integrations can rely on automatic creation during confirmation (lines 7–11 in each).

PASS · Pass. November lines 22–25 and 28–31 list the `fpx` and `idealBank` Elements alongside their bank fields. December lines 20–29 omit both Element entries and retain both bank fields. Lines 7–11 remain unchanged. The comparison correctly avoids inferring a runtime cutoff, mandatory replacement or availability change.

## S3523 · Update a PaymentRequest object

`wiki/stripe-index.md` → `raw/stripe-js-payment-request-update-2026-12-29.md`

**For “Update a PaymentRequest object”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe.js reference documents how a browser integration can update an existing PaymentRequest with paymentRequest.update(options) only while the browser payment interface is hidden. For an update immediately before opening the interface, call update in the click handler before paymentRequest.show (lines 7–13). The integration can change currency, total, display items, shipping options and Apple Pay settings. Display items need not sum to the total, and the first shipping option is the default (lines 15–30). Apple Pay supports recurring, deferred and automatic reload request options. For deferred requests, supplying either freeCancellationDate or freeCancellationDateTimeZone requires the other. Apple Pay allows both credit and debit cards by default, with supportsDebit or supportsCredit available to restrict funding to one type (lines 31–79).

PASS · Pass. December 29 lines 7–13 identify the browser integration’s update method, hidden-interface restriction and click-handler sequence. Lines 15–30 support the display and shipping rules. Lines 31–79 support the Apple Pay options, paired cancellation fields and funding defaults.

**What changed from November 7 to December 29 in “Update a PaymentRequest object”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, lines 32, 51 and 68 described requests “to set up” a recurring, deferred or automatic reload payment. On December 29, 2026, lines 32, 51 and 68 instead say “Specify a recurring payment request.”, “Specify a deferred payment request.” and “Specify an automatic reload payment request.” The same Apple Pay fields and conditions remain in both captures at lines 29–79. Both also restrict Stripe.js paymentRequest.update to a hidden browser payment interface and direct integrations updating immediately before opening it to call update in the click handler before show (November 7 lines 7–13 and December 29 lines 7–13). The wording edit establishes no new capability, setup requirement or runtime behavior.

PASS · Pass. November 7 and December 29 lines 32, 51 and 68 show the three shortened Apple Pay descriptions. Both captures retain the same timing instructions at lines 7–13 and option fields and conditions at lines 15–79. The edits establish no new capability, setup requirement or runtime behavior.

## S3524 · React Stripe.js reference

`wiki/stripe-index.md` → `wiki/concepts/stripe-elements.md` → `wiki/sources/source-stripe-js-react-stripe-js.md` → `raw/stripe-js-react-stripe-js-2026-12-29.md`

**For “React Stripe.js reference”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 React Stripe.js browser reference explains how React developers collect customer details and confirm Checkout Sessions or build direct PaymentIntent and SetupIntent integrations. For Checkout, initialize Stripe.js with a publishable key and provide the Session client secret or its promise. Pair `CheckoutElementsProvider` with `useCheckoutElements()` for individual components or `CheckoutFormProvider` with `useCheckoutForm()` for the combined form. Use the successful hook result for Session data and provider-specific actions. `useCheckout` is deprecated and compact Form layout remains in private preview (23–38, 75–85, 659–669, 2274–2289, 2312–2322, 3497–3500).

For composed Checkout integrations collecting phone, set `phone_number_collection.enabled` to `true` before using `updatePhoneNumber`, passing `phoneNumber` to `confirm` or displaying a required phone field in one Billing or Shipping Address Element. Set `fields.phone` to `always` to display it. Both the default `auto` and `never` hide it. Omit `validation.phone.required` when creating or updating the Element. When that Element collects phone, Checkout uses it automatically. Omit the confirmation phone option and clear any earlier update with `updatePhoneNumber(null)` before switching to prevent confirmation failure. Without a mounted Address Element collecting phone, the confirmation option overrides the update. Express Checkout uses the wallet's phone independently of the update (1347–1355, 1479–1484, 1999–2006, 2099–2106).

Check `canConfirm` for missing or invalid required data and, on Stripe.js `endive` or later, pending asynchronous updates or confirmation in progress. Read and display `total.total.amount` or all three of `total.total.minorUnitsAmount`, `currency` and `minorUnitsAmountDivisor` before confirming or an error is thrown. Session completion can precede payment completion. Inspect `status.paymentStatus` when complete (114–115, 537–548, 1453–1459, 1536–1544).

Root `Elements` renders children immediately, so wait for non-null `useStripe()` and `useElements()` results. Intent-backed Payment and Contact Details Elements require the Intent client secret. Deferred Payment and Express Checkout Elements require mode and currency, with amount required for payment or subscription and unsupported for setup. Positive amounts are limited to eight digits in minor units with a USD 0.50 or equivalent minimum. Subscription mode permits zero for coupons or free trials (3608–3639, 3718–3719, 3755–3770, 4238–4276).

PASS · Pass. December lines 23–38, 75–85, 659–669, 2274–2289, 2312–2322 and 3497–3500 support provider selection, successful hook access, deprecation and compact-layout preview status. Lines 1347–1355, 1479–1484, 1999–2006 and 2099–2106 establish phone collection prerequisites, exclusive collection, clearing, confirmation failure and the wallet exception. Lines 114–115, 537–548, 1453–1459, 1536–1544, 3608–3639, 3718–3719, 3755–3770 and 4238–4276 support readiness, confirmation, payment status and deferred configuration.

**What changed from November 7 to December 29 in “React Stripe.js reference”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

November 7, 2026 described `confirm`'s phone option as overriding `updatePhoneNumber` and mentioned the Express Checkout wallet exception. December 29, 2026 requires `phone_number_collection.enabled` to be `true` for either phone input and limits the override to cases without a mounted Address Element collecting phone. With that Session setting enabled, React developers can display a required phone field on one Checkout Billing or Shipping Address Element with `fields.phone` set to `always`. Default `auto` and `never` hide it. Omit `validation.phone.required` when creating or updating the Element. Checkout automatically uses its collected value, so omit the confirmation phone option and clear any previous update with `updatePhoneNumber(null)` before switching. Leaving the updated number in place while the Element collects phone causes confirmation failure. Express Checkout still uses the wallet independently of the update (November 1229–1236, 1357–1360, 1871–1875, 1963–1967, December 1347–1355, 1479–1484, 1999–2006, 2099–2106).

November said ordinary `Elements` waited to render children despite already documenting nullable hooks. December says both Intent-backed and deferred children render immediately, so guard `useStripe()` and `useElements()` until ready. December explicitly permits nullable `stripe` inputs for both Checkout providers and Intent-backed `Elements`, while the deferred prop text still lists an object or promise resolving to one (November 33, 2143, 3360, 3459, 3479, 3981, 4000, 4018, December 33, 2284, 3620, 3719, 3739, 4239, 4258, 4276). November described `onReady` as receiving a payload and `onLoaderStart` an instance. December gives `onReady` the Element instance except for Express Checkout, which receives the ready payload, and gives `onLoaderStart` an event containing `elementType` where documented (November 1630–1645, 1745–1747, 4320–4335, 4560–4562, December 1754–1769, 1870–1872, 4580–4595, 4820–4822).

December adds automatic Payment Element layout selection, fixes Checkout method ordering to use the Session and explains that Express Checkout's default zero `maxRows` with automatic overflow means one row, previously described as unlimited. To show all buttons use `overflow` set to `never` without a positive row limit (November 1541, 1574–1575, 1696–1702, 4062, 4455–4461, December 1665, 1698–1699, 1820–1826, 4320, 4715–4721). For root Express Checkout, November listed seven creation options that individually defaulted `billingAddressRequired` to false. December adds `shippingRates` as an independent trigger. Passing any one of `allowedShippingCountries`, `phoneNumberRequired`, `shippingAddressRequired`, `shippingRates`, `emailRequired`, `applePay`, `lineItems` or `business` at creation defaults it to false. A later update supplying any one of `allowedShippingCountries`, `phoneNumberRequired`, `shippingAddressRequired` or `emailRequired` also defaults it to false. Otherwise it defaults to true. An explicit true or false overrides the default (November 4414–4422, December 4674–4682). Checkout Express and embedded Form now list Klarna under `paymentMethods`, subject to Dashboard and Checkout Session configuration (November 1709–1730, 3289–3310, December 1833–1855, 3548–3570).

December explicitly excludes deferred setup-mode `amount`, retaining payment and subscription requirements including the subscription zero exception for coupons and free trials. The deferred PayPal-specific capture entry disappears while top-level `captureMethod` remains (November 3503–3508, 3517–3520, 3788–3797, December 3763–3768, 3777–3780, 4048–4055). Session readback now separates configured fixed discounts from actual savings, omits non-repeating duration instead of returning null, distinguishes price IDs from line-item IDs, identifies removable items and null quantity controls, and describes matching bank details and optional card art (November 136–168, 222–244, 268–274, 350–390, December 136–172, 226–251, 276–281, 357–448). The CVC description now identifies the security code and IBAN placeholder country can follow locale with German fallback (November 5038–5039, 5300–5305, December 5298–5299, 5560–5565). The captures establish revised documentation, without establishing a runtime removal, package release date, account eligibility or live availability.

PASS · Pass. November lines 1229–1236 and 1357–1360 compared with December 1347–1355, 1479–1484, 1999–2006 and 2099–2106 establish the revised phone rules. November 3459, 3981, 4000 and 4018 compared with December 3719, 4239, 4258 and 4276 establish immediate rendering with nullable hooks. Callback exceptions and Express Checkout defaults match November 1630–1645, 1696–1702, 1745–1747, 4320–4335, 4414–4422, 4455–4461 and 4560–4562 against December 1754–1769, 1820–1826, 1870–1872, 4580–4595, 4674–4682, 4715–4721 and 4820–4822. The remaining cited comparisons support the provider inputs, layout, ordering, Klarna configuration, deferred options, Session fields, CVC correction and IBAN fallback. The answer appropriately limits conclusions to documented changes.

## S3527 · BillingAddressElement

`wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-js-react-stripe-js-checkout-billing-address-element.md` → `raw/stripe-js-react-stripe-js-checkout-billing-address-element-2026-12-29.md`

**For “BillingAddressElement”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference directs React developers to render `BillingAddressElement` from `@stripe/react-stripe-js/checkout` inside `CheckoutElementsProvider` to display and update the current Checkout Session’s billing address (lines 7–10). To collect the customer’s phone number, enable `phone_number_collection.enabled` on the Session and set `options.fields.phone` to `always`. The default `auto` and explicit `never` hide it. The displayed field is required, so omit `validation.phone.required` when creating or updating the Element. Only one Address Element may collect a number at a time. While it is mounted and collecting, Checkout uses its value automatically. Do not also call `updatePhoneNumber` or pass `phoneNumber` to `confirm` (lines 67–74). After rendering, `onReady` receives the Element instance alone, with the ready event payload reserved for `ExpressCheckoutElement`. Before the skeleton loader appears, `onLoaderStart` receives an event containing `elementType` (lines 79–81, 92–94).

PASS · Pass. December 29 lines 7–10 establish the component, provider and current Checkout Session. Lines 67–74 support the phone prerequisite, defaults, required field, single collector and conflicting inputs. Lines 79–81 and 92–94 establish callback arguments and the ExpressCheckoutElement exception. The chapter also preserves the autocomplete conditions and policy warning from lines 47–66.

**What changed from November 7 to December 29 in “BillingAddressElement”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the React Checkout `BillingAddressElement` reference included a saved contact’s `phone` but gave no `fields.phone` setting. It described `onReady` as receiving the ready event payload and `onLoaderStart` as receiving the Element instance alone (lines 23–40, 63–73, 84–86). On December 29, 2026, React developers still had to render the component inside `CheckoutElementsProvider` to update the current Checkout Session’s billing address (both dates, lines 7–10). The added `options.fields.phone` guidance says `always` requires `phone_number_collection.enabled` to be `true` on the Session. The default `auto` and explicit `never` hide the field. When displayed it is required, so omit `validation.phone.required` on creation and update. Only one Address Element may collect a phone number at a time. While mounted and collecting, it supplies the value automatically, so omit `updatePhoneNumber` and confirm-time `phoneNumber` (December 29, lines 67–74). Check callback handlers against the revised descriptions. `onReady` receives the Element instance alone except for `ExpressCheckoutElement`, which receives the ready event payload. `onLoaderStart` receives an event containing `elementType` (December 29, lines 79–81, 92–94). The captures establish revised documentation without identifying a package version or runtime rollout date.

PASS · Pass. November 7 lines 23–40, 63–73 and 84–86 distinguish saved contact data from the newly documented phone controls and establish the earlier callback descriptions. December 29 lines 67–74, 79–81 and 92–94 support the revised guidance. Both captures retain the provider requirement at lines 7–10. The comparison correctly avoids inferring a package release or runtime rollout.

## S3528 · CheckoutElementsProvider

`wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-js-react-stripe-js-checkout-checkout-provider.md` → `raw/stripe-js-react-stripe-js-checkout-checkout-provider-2026-12-29.md`

**For “CheckoutElementsProvider”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 React Stripe.js reference directs developers to wrap the part of the React tree that renders individual Elements in `CheckoutElementsProvider` so nested components can access Checkout Session data. Call `loadStripe` with your publishable key and pass its promise as `stripe`. Supply the Session client secret or a promise resolving to it in `options.clientSecret`. The `stripe` prop accepts a Stripe object, `null` or a promise resolving to either and cannot be changed once set (lines 7–20). Under `options.elementsOptions.savedPaymentMethod`, `enableRedisplay` controls display of the Customer’s saved payment methods and `enableSave` controls whether the Payment Element collects consent to save them. Both default to `'auto'` and defaulted to `'never'` before Clover (lines 31–36). `options.adaptivePricing.allowed` defaults to `false`, and using Adaptive Pricing with Checkout Elements requires additional setup (lines 45–49).

PASS · Pass. December 29 lines 7–20 establish the React developer’s use of context, initialization, nullable stripe inputs, prop immutability and Session client secret. Lines 31–36 distinguish redisplay from consent collection and preserve the Clover defaults. Lines 45–49 establish the Adaptive Pricing default and additional setup requirement.

**What changed from November 7 to December 29 in “CheckoutElementsProvider”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the React `CheckoutElementsProvider` reference listed a Stripe object or a promise resolving to one for `stripe` (line 15). On December 29, 2026, it explicitly allowed developers to pass `null` directly or through a promise (line 15). Both references say the prop cannot be changed once set and describe supplying the Checkout Session client secret directly or through a promise (both dates, lines 14–20). The edit clarifies documented inputs without establishing when an SDK first accepted them. The appearance link changed from the general Elements Appearance API to Checkout customization with `ui=elements`. Both versions retain the same layout and styling guidance (both dates, lines 23–25). Saved payment method redisplay and consent collection still separately default to `'auto'`, with `'never'` before Clover (both dates, lines 31–36). Adaptive Pricing still defaults to `false` under `options.adaptivePricing.allowed` and requires additional setup for Checkout Elements (both dates, lines 45–49).

PASS · Pass. Both captures at lines 14–20 support the expanded nullable input wording and unchanged immutability and client secret guidance. Lines 23–25 establish the appearance link change with unchanged styling guidance. Lines 31–36 and 45–49 confirm unchanged defaults and prerequisites. The answer correctly avoids inferring an SDK rollout.

## S3529 · Confirm the Checkout Session

`wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-js-react-stripe-js-checkout-confirm.md` → `raw/stripe-js-react-stripe-js-checkout-confirm-2026-12-29.md`

**For “Confirm the Checkout Session”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 React Stripe.js reference documents how a React web integration calls `confirm(options?: object)` to confirm a Checkout Session. The integration must read and display `total.total.amount` or all three of `total.total.minorUnitsAmount`, `currency` and `minorUnitsAmountDivisor` from the checkout object or an error is thrown (lines 7–11). Pass the customer’s `phoneNumber` only with `phone_number_collection.enabled` set to `true` on the Session and no mounted Address Element collecting a phone number. In that case it overrides `updatePhoneNumber`. If a mounted Address Element collects the number, omit the option because Checkout uses that value automatically (lines 31–36). Supply `returnUrl` if Session creation omitted `return_url`. Successful confirmation redirects by default, while `redirect: "if_required"` limits redirects to redirect-based payment methods (lines 15–16 and 25–26).

PASS · Question one passes. December 29 lines 7–11 establish confirmation and mandatory amount display, lines 15–26 establish return URL and redirect conditions, and lines 31–36 establish the phone collection prerequisite, override and Address Element exception.

**What changed from November 7 to December 29 in “Confirm the Checkout Session”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the React Stripe.js confirmation reference said a supplied `phoneNumber` overrides earlier `updatePhoneNumber` values without stating a Session setting or Address Element exception (lines 31–34). On December 29, 2026, it explicitly requires `phone_number_collection.enabled` to be `true` on the Checkout Session for this option. The React integration can override the earlier value only when no mounted Address Element collects a phone number. If one does, omit `phoneNumber` because Checkout uses the Element’s number automatically (lines 31–36). Both dates require reading and displaying `total.total.amount` or `total.total.minorUnitsAmount` together with `currency` and `minorUnitsAmountDivisor` to avoid an error. Both require `returnUrl` if Session creation omitted `return_url` and retain the default redirect after successful confirmation, with `redirect: "if_required"` limiting redirects to redirect-based methods (both captures, lines 11, 15–16 and 25–26). The documentation change establishes neither a specific SDK release nor a runtime rollout date.

PASS · Question two passes. November 7 lines 31–34 describe the earlier phone override. December 29 lines 31–36 add the explicit Session prerequisite and Address Element exception. Both captures retain the requirements at lines 11, 15–16 and 25–26. Neither establishes an SDK release or runtime rollout date.

## S3532 · ExpressCheckoutElement

`wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-js-react-stripe-js-checkout-express-checkout-element.md` → `raw/stripe-js-react-stripe-js-checkout-express-checkout-element-2026-12-29.md`

**For “ExpressCheckoutElement”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference directs React developers to render `ExpressCheckoutElement` from `@stripe/react-stripe-js/checkout` inside `CheckoutElementsProvider` for one-click payments (lines 5–9). Default `maxRows` of `0` with `overflow` set to `auto` displays one row and moves remaining buttons into a menu. To show all eligible buttons without a menu, use `overflow: 'never'` without a positive `maxRows` (lines 42–51). Dashboard and Checkout Session settings influence availability. Apple Pay and Google Pay require a supported platform even with `always`, which is required for non-Safari desktop Apple Pay (lines 58–80). `onReady` receives the ready event payload. Handle confirmation through `onConfirm`. Some browsers allow dismissal after authorization, so `onCancel` can follow `onConfirm`. If you cancel the customer's order on that event, also refund the payment just created (lines 82–97).

PASS · Pass. December lines 5–9 establish the React import, provider requirement and one-click payment purpose. Lines 42–51 and 58–80 support the layout and availability conditions. Lines 82–97 support the ready payload, confirmation handling, possible cancellation after authorization and conditional refund instruction.

**What changed from November 7 to December 29 in “ExpressCheckoutElement”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

For React developers rendering `ExpressCheckoutElement` inside `CheckoutElementsProvider` (both captures, lines 7–9), November 7, 2026 described `maxRows` of `0` as unlimited. December 29, 2026 says the same default displays one row with automatic overflow and puts remaining buttons in the menu. Use `overflow: 'never'` to show all eligible buttons without a menu. Both dates prohibit combining it with positive `maxRows` and retain unlimited columns at `maxColumns` of `0` (both lines 42–51). December adds `klarna` to `paymentMethods`, where November omitted it, although both already listed Klarna button styling. Dashboard and Checkout Session availability rules still apply (November lines 26–41 and 58–79, December lines 26–41 and 58–80). November specified the ready event payload for `onReady`. December makes explicit that this component receives that payload instead of the usual Element instance (November lines 94–96, December lines 95–97). The edits do not establish a runtime change date, a package version or Klarna eligibility for any account.

PASS · Pass. Both captures at lines 42–51 establish the revised zero-row-limit wording and unchanged overflow restriction. November lines 26–41 and 58–79 and December lines 26–41 and 58–80 distinguish existing Klarna styling from its newly listed paymentMethods option. November lines 94–96 and December lines 95–97 confirm that the ready payload remained unchanged. The answer correctly avoids inferring a runtime change date, package version or account eligibility.

## S3536 · ShippingAddressElement

`wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-js-react-stripe-js-checkout-shipping-address-element.md` → `raw/stripe-js-react-stripe-js-checkout-shipping-address-element-2026-12-29.md`

**For “ShippingAddressElement”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 React Stripe.js reference directs developers to render `ShippingAddressElement` from `@stripe/react-stripe-js/checkout` inside `CheckoutElementsProvider` to display and update the current Checkout Session’s shipping address (lines 7–10). To collect a phone number, set `phone_number_collection.enabled` to `true` on the Session and `options.fields.phone` to `always`. The default `auto` and explicit `never` hide the field. A displayed phone field is required, so omit `validation.phone.required` when creating or updating the Element. Only one Address Element can collect a phone number at a time. While it is mounted and collecting, Checkout automatically uses its value. Do not also call `updatePhoneNumber` or pass `phoneNumber` to `confirm` (lines 67–74). For this shipping component, `onReady` receives the Element instance as its only argument once fully rendered. The ready payload exception applies to `ExpressCheckoutElement`. `onLoaderStart` receives an event containing `elementType` just before the skeleton loader appears (lines 79–81 and 92–94).

PASS · Pass. December 29 lines 7–10 establish the component, provider and current Session scope. Lines 67–74 support all phone settings, prerequisites and restrictions. Lines 79–81 and 92–94 confirm the callback arguments and ExpressCheckoutElement exception. Chapter autocomplete guidance matches lines 47–66.

**What changed from November 7 to December 29 in “ShippingAddressElement”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the React Checkout `ShippingAddressElement` reference ended its options with `autocomplete.apiKey` and described `onReady` as receiving the ready event payload and `onLoaderStart` as receiving the Element instance (lines 63–73 and 84–86). On December 29, 2026, developers are directed to use the shipping Element instance as the sole `onReady` argument and read `elementType` from the `onLoaderStart` event. The December 29 reference explicitly states that `ExpressCheckoutElement` receives the ready event payload instead (lines 79–81 and 92–94). December also documents `options.fields.phone`. To show the required field, set it to `always` with `phone_number_collection.enabled` set to `true` on the Session. Both the default `auto` and `never` hide it. Omit `validation.phone.required` on creation and update. Only one Address Element can collect a phone number at a time. When it is mounted and collecting, Checkout uses its value automatically, so do not also call `updatePhoneNumber` or pass `phoneNumber` to `confirm` (December 29, lines 67–74). Both captures require `CheckoutElementsProvider` for rendering and updating the current Session’s shipping address (lines 7–10). These documentation changes identify no SDK release or live rollout date.

PASS · Pass. November 7 lines 63–73 and 84–86 establish the earlier options and callback wording. December 29 lines 67–74, 79–81 and 92–94 establish the added phone guidance and revised callback arguments. Both captures retain the purpose and provider requirement at lines 7–10. Neither establishes an SDK release or live rollout date.

## S3543 · Update the Customer's phone number

`wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-js-react-stripe-js-checkout-update-phone-number.md` → `raw/stripe-js-react-stripe-js-checkout-update-phone-number-2026-12-29.md`

**For “Update the Customer's phone number”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 React Stripe.js Checkout reference directs integrations collecting the customer's phone number outside an Address Element to call `updatePhoneNumber` with a nullable string. The Checkout Session must have `phone_number_collection.enabled` set to `true` (lines 7–9, 13–16). If the method's number remains set while a mounted Address Element collects a phone number at `confirm`, confirmation fails. Call `updatePhoneNumber(null)` before using the Element's value (line 13). Express Checkout Element payments use the wallet's number and ignore the method's value (line 11).

PASS · Pass. December 29 lines 7–16 establish the nullable argument, Session prerequisite, collection outside an Address Element, confirmation failure when both sources supply a number, clearing with `null` and the Express Checkout wallet exception. All five quotes match their cited lines.

**What changed from November 7 to December 29 in “Update the Customer's phone number”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

The December 29, 2026 React Stripe.js Checkout reference explicitly requires `phone_number_collection.enabled` to be `true` on the Session and directs integrations to use `updatePhoneNumber` for collection outside an Address Element. If a previously set number and a mounted Address Element collecting a number both supply a value at `confirm`, confirmation fails. Clear the previous value with `updatePhoneNumber(null)` before using the Element's number (lines 9–13). The November 7, 2026 reference described the update without those conditions or clearing instructions (lines 7–12). Both captures accept a nullable string and say Express Checkout Element payments use the wallet's number instead of the method's value (November 7, lines 7–9 and December 29, lines 7–11). The documentation change does not establish a runtime rollout date.

PASS · Pass. November 7 lines 7–12 and December 29 lines 7–16 support the distinction between unchanged signature and wallet behavior and newly documented prerequisites, source conflict and clearing instructions. The comparison correctly avoids inferring a runtime rollout date.

## S3547 · useCheckout

`wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-js-react-stripe-js-checkout-use-checkout.md` → `raw/stripe-js-react-stripe-js-checkout-use-checkout-2026-12-29.md`

**For “useCheckout”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 React Stripe.js reference tells developers using the deprecated `useCheckout()` hook to branch on `type`. Wait during `loading`, read `error.message` on `error` and access the Session and its update actions through `checkout` only on `success`. For compile-time checks of available actions, use `useCheckoutElements()` inside `CheckoutElementsProvider` or `useCheckoutForm()` inside `CheckoutFormProvider` (lines 7–15). To indicate whether the customer can proceed, check `canConfirm`. Missing or invalid required data from Checkout or mounted Elements makes it false. Stripe.js `endive` and later also make it false during confirmation or a pending asynchronous update (lines 44–45). Hook success indicates loading succeeded. Payment processing can continue after Session completion, and `status.paymentStatus` appears only when `status.type` is `complete` (lines 467–478).

PASS · Pass. December lines 7–15 establish deprecation, provider-specific replacements, return states and successful access to Session update actions. Lines 44–45 preserve the Stripe.js endive qualification. Lines 467–478 distinguish Session completion from payment success.

**What changed from November 7 to December 29 in “useCheckout”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

React developers reading the successful `useCheckout()` result should handle an omitted `recurring.durationInMonths` at both Session and line-item discount levels. November 7, 2026 referred to `duration` and said the field was null outside repeating discounts. December 29, 2026 uses `type` and omits the field unless `type` is `repeating`. December also distinguishes configured `amountOff` in minor units, omitted when no configured fixed amount is available for the active currency, from the applied `amount` and `minorUnitsAmount`, which can be zero during a free trial (November lines 66–85 and 154–173, December lines 66–87 and 160–181). December adds the backing Price or Plan ID in `lineItems[].priceId`, distinguishes customer removal through `isRemovable` from quantity adjustment and specifies `adjustableQuantity` is null when adjustment is unavailable (November lines 95–100, 152–155 and 198–204, December lines 97–103, 156–161 and 206–211). November documented saved card details. December also documents US and New Zealand bank accounts, SEPA, Bacs and Australian BECS debit details only for their matching payment method types, and `cardArt` only for cards with available artwork (November lines 280–319, December lines 287–378). Both dates already deprecated `useCheckout()`, recommended `useCheckoutElements()` inside `CheckoutElementsProvider` or `useCheckoutForm()` inside `CheckoutFormProvider` and exposed Session update actions only on success. The Stripe.js `endive` and later readiness restrictions during confirmation or pending asynchronous updates also remain unchanged (both dates, lines 7–15 and 44–45). The edits do not establish hook removal or when the documented fields became available at runtime.

PASS · Pass. November lines 66–85 and 154–173 compared with December lines 66–87 and 160–181 support the discount changes. November lines 95–100, 152–155, 198–204 and 280–319 compared with December lines 97–103, 156–161, 206–211 and 287–378 support the line-item and conditional saved-payment-method additions. Both captures retain the same guidance at lines 7–15 and 44–45. The answer correctly avoids inferring hook removal or runtime rollout.

## S3548 · useCheckoutElements

`wiki/stripe-index.md` → `raw/stripe-js-react-stripe-js-checkout-use-checkout-elements-2026-12-29.md`

**For “useCheckoutElements”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 React Stripe.js reference directs developers to call `useCheckoutElements` inside `CheckoutElementsProvider`. Integrations using `CheckoutFormProvider` use `useCheckoutForm` instead. The hook returns `loading`, `error` with an `error.message` string, or `success` with a `checkout` object containing Session information and update actions (lines 7–15). Use `canConfirm` to indicate whether the customer can proceed. It is false when data required by Checkout or mounted Elements is missing or invalid. In Stripe.js `endive` and later it is also false during confirmation or a pending asynchronous update (lines 44–45). Hook success does not establish payment success. A Session can be `complete` while payment processing continues. Only complete Sessions expose `status.paymentStatus`, where `paid` means funds are available, `unpaid` means they are not yet available and `no_payment_required` covers deferred payment or setup without payment currently due (lines 467–478).

PASS · Pass. December lines 7–15 establish the provider choice, three hook states and success-only Session access and update actions. Lines 44–45 preserve the Stripe.js endive qualification. Lines 467–478 distinguish hook success, Session completion and payment status.

**What changed from November 7 to December 29 in “useCheckoutElements”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

November 7 and December 29, 2026 both document the same React provider choice, hook states and success-only access to `checkout` (lines 7–15 on each date), with the same Stripe.js `endive` readiness qualification (lines 44–45 on each date). At both Session and line-item discount levels, November described `recurring.durationInMonths` using `duration=repeating` and said it was null otherwise. December uses `type=repeating` and says the field is omitted otherwise. December also adds `amountOff` for the configured fixed discount in minor units in the active currency when a corresponding amount is available. It is omitted when no configured fixed amount is available. Read `amount` or `minorUnitsAmount` for the discount actually applied, which can be zero during a free trial even when `amountOff` remains present (November lines 66–85 and 154–173, December lines 66–87 and 160–181). December adds `lineItems[].priceId` for the backing Price or Plan and `isRemovable` for whether the customer can remove the item. November described quantity adjustment without specifying the disabled case. December explicitly makes `adjustableQuantity` null when the customer cannot adjust quantity and shortens the minimum and maximum descriptions (November lines 95–100, 152–154 and 198–204, December lines 97–104, 156–160 and 206–211). November listed saved card details. December additionally documents `usBankAccount`, `sepaDebit`, `bacsDebit`, `auBecsDebit` and `nzBankAccount` only for their corresponding payment method types, omitting each otherwise. `cardArt` is omitted unless the method is a card and artwork is available (November lines 280–319, December lines 287–378). The inclusive and exclusive tax links changed destinations without changing their descriptions (November lines 181, 356, 458, 486 and 492, December lines 189, 415, 517, 545 and 551). These edits clarify how React components should read returned fields. They do not establish a runtime release date, new payment method eligibility or live availability.

PASS · Pass. Both captures agree at lines 7–15 and 44–45. November lines 66–85, 154–173, 95–100, 152–154, 198–204 and 280–319 compared with December lines 66–87, 160–181, 97–104, 156–160, 206–211 and 287–378 support the discount, line-item, quantity and saved-method changes. The five tax link changes match the cited lines. The answer correctly limits its conclusions to documented changes.

## S3552 · CheckoutFormProvider

`wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-js-react-stripe-js-checkout-form-checkout-form-provider.md` → `raw/stripe-js-react-stripe-js-checkout-form-checkout-form-provider-2026-12-29.md`

**For “CheckoutFormProvider”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference documents how React developers wrap their component tree in `CheckoutFormProvider` so nested components can render the embedded `CheckoutForm` and access Session data. Call `loadStripe` from `@stripe/stripe-js` with your publishable key and pass the returned promise as `stripe`. Supply the Checkout Session client secret or a promise resolving to it as `options.clientSecret` (lines 7–10 and 17–20). The `stripe` prop accepts a Stripe object, `null`, or a promise resolving to either. Once set, it cannot be changed (lines 14–15). The embedded form supports visual customization but excludes appearance `rules` (lines 21–24).

PASS · Pass. December 29 lines 7–10 establish the React embedded form setup, publishable key and nested component access. Lines 14–20 support the accepted stripe values, the restriction on changing the prop and the Checkout Session client secret. Lines 21–24 confirm the appearance rules exclusion.

**What changed from November 7 to December 29 in “CheckoutFormProvider”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the React embedded form reference listed only a Stripe object or a promise resolving to one for `CheckoutFormProvider`’s `stripe` prop (line 15). On December 29, 2026, it explicitly allowed `null` both directly and as a promise result (line 15). Developers can now verify both nullable inputs in this reference. Both dates retain the restriction on changing `stripe` once set and describe `options.clientSecret` as the Checkout Session client secret or a promise resolving to it (lines 14–20 in both captures). The edit identifies no SDK release or rollout date. The appearance link changed from the Elements Appearance API to the Checkout Form customization guide with `ui=checkout-form`, while the embedded form still excludes `rules` (November 7 and December 29, lines 21–24).

PASS · Pass. Line 15 in both captures confirms that December explicitly added direct null and promises resolving to null while retaining the restriction on changing stripe. Lines 17–24 confirm the unchanged client secret options and styling limits, along with the revised appearance link. The answer correctly leaves the SDK rollout date open.

## S3554 · useCheckoutForm

`wiki/stripe-index.md` → `raw/stripe-js-react-stripe-js-checkout-form-use-checkout-form-2026-12-29.md`

**For “useCheckoutForm”, which action or information is documented, who can use it and under what conditions?**

React developers use `useCheckoutForm` inside `CheckoutFormProvider`. Integrations using `CheckoutElementsProvider` use `useCheckoutElements` instead. The Form hook returns `loading`, `error` with `error.message`, or `success` with a `checkout` object containing the Session and update actions (December 29, 2026, lines 7–15). Use `canConfirm` to indicate whether the customer can proceed. Missing or invalid required data makes it false. Stripe.js Endive and later also make it false during confirmation or a pending asynchronous update (lines 44–45). Hook success does not establish payment success. A complete Session can still have payment processing underway, and `status.paymentStatus` appears only when `status.type` is `complete` (lines 467–478).

PASS · Pass. December lines 7–15 establish the provider distinction, return states and update actions. Lines 44–45 preserve the Endive readiness conditions. Lines 467–478 distinguish Session completion from payment success.

**What changed from November 7 to December 29 in “useCheckoutForm”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

November 7 and December 29, 2026 retain the same React Form provider, loading, error and success branches, Session update actions and Endive readiness conditions (both captures, lines 7–15 and 44–45). At Session and line-item level, November described `recurring.durationInMonths` using `duration=repeating` and `null` otherwise. December uses `type=repeating` and omits the field otherwise. December also documents `amountOff` as the configured fixed discount in minor units for the active currency when available, omitted otherwise. Use `amount` or `minorUnitsAmount` for the applied discount, which can be zero during a trial (November lines 66–85 and 154–173, December lines 66–87 and 160–181). December adds `lineItems[].priceId` for the backing Price or Plan and `isRemovable` for customer removal. November described quantity adjustment and its bounds without specifying the unavailable case. December specifies `adjustableQuantity` is `null` when the customer cannot adjust quantity (November lines 95–99, 152–154 and 198–204, December lines 97–103, 156–160 and 206–211). November's saved method details ended with card fields. December adds `usBankAccount`, `sepaDebit`, `bacsDebit`, `auBecsDebit` and `nzBankAccount` only for matching method types, plus `cardArt` only for cards with available artwork. Otherwise those fields are omitted (November lines 280–319, December lines 287–378). Tax links moved from the FAQ to the tax behavior guide without changing the field descriptions (November lines 181, 356, 458, 486 and 492, December lines 189, 415, 517, 545 and 551). These edits document how to read the returned data. They establish no React package release, live rollout or payment method eligibility.

PASS · Pass. Both captures retain the hook contract and readiness rules at lines 7–15 and 44–45. November lines 66–85, 95–99, 152–173, 198–204 and 280–319 compared with December lines 66–87, 97–103, 156–181, 206–211 and 287–378 support the discount, line-item and saved-method changes. The five cited tax links changed destinations only. The answer correctly limits the implications to documented data handling.

## S3559 · Elements

`wiki/stripe-index.md` → `wiki/concepts/stripe-elements.md` → `wiki/sources/source-stripe-js-react-stripe-js-elements-elements-provider.md` → `raw/stripe-js-react-stripe-js-elements-elements-provider-2026-12-29.md`

**For “Elements”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference tells React developers using `@stripe/react-stripe-js` to wrap the subtree rendering individual Element components in `Elements`. Children render immediately, so check that `useStripe()` and `useElements()` have returned usable instances before calling their methods. Both return `null` until the Stripe object and Elements instance are ready (lines 7–9, 115–116). The `stripe` prop accepts a Stripe object, `null`, or a promise resolving to either. Stripe recommends `loadStripe` (lines 16–18). For this Intent-based path, supply a PaymentIntent or SetupIntent client secret in `options.clientSecret` for the Payment Element or Contact Details Element. A Payment Element created without an Intent has a separate reference (lines 11–12, 33–36).

PASS · Pass. December 29 lines 7–12, 16–18, 33–36 and 115–116 support the React developer scope, nullable stripe inputs, immediate rendering, hook readiness, Intent client secret requirements and separate without-Intent reference. Lines 66–113 support the chapter’s additional warnings and limitations. All four quotes match their stated locations.

**What changed from November 7 to December 29 in “Elements”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the standard `@stripe/react-stripe-js` `Elements` reference listed a Stripe object or a promise resolving to one and said children rendered once the Stripe object and Elements instance were ready (lines 7–9, 16–18, 115–116). On December 29, 2026, it explicitly accepts direct `null` and promises resolving to `null` as well. It says children render immediately and `useStripe()` and `useElements()` return `null` until both instances are ready (lines 7–9, 16–18, 115–116). React developers should therefore check both hook results before using the instances. Both dates recommend `loadStripe` and retain the PaymentIntent or SetupIntent client secret requirement for the Payment Element and Contact Details Element on this path, with separate guidance for creating a Payment Element without an Intent (both captures, lines 11–12, 18, 33–36). The edit identifies no SDK release or runtime rollout date.

PASS · Pass. Both captures at lines 16–18 and 115–116 establish the expanded documented inputs and revised child-rendering guidance. Lines 7–12 and 33–36 confirm the unchanged provider scope and Intent qualifications. Checking both hook results follows from the December wording. Neither capture establishes an SDK release or runtime rollout date.

## S3560 · Elements without an intent

`wiki/stripe-index.md` → `wiki/concepts/stripe-elements.md` → `wiki/sources/source-stripe-js-react-stripe-js-elements-elements-provider-without-intent.md` → `raw/stripe-js-react-stripe-js-elements-elements-provider-without-intent-2026-12-29.md`

**For “Elements without an intent”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference tells React developers to wrap the subtree rendering a Payment Element before Intent creation or Card Elements in `Elements` from `@stripe/react-stripe-js`. Supply a Stripe object or a promise resolving to one through `stripe`. Stripe recommends `loadStripe` (lines 7–21). Children render immediately, so check `useStripe()` and `useElements()` for `null` before using their results while the Stripe object and Elements instance initialize (lines 516–517). For Payment and Express Checkout Elements without an Intent, supply `mode` and a supported lowercase three-letter ISO `currency`. Include `amount` for `payment` or `subscription` and omit it for `setup`. Enter the amount due now as an integer of up to eight digits in the smallest currency unit. The minimum is 0.50 USD or equivalent, except that subscriptions allow zero for coupons or free trials (lines 33–48).

PASS · Pass. December lines 7–21, 33–48 and 516–517 establish the React developer audience, provider scope, initialization, immediate rendering, nullable hooks and mode-specific amount requirements, including the subscription exception.

**What changed from November 7 to December 29 in “Elements without an intent”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the `@stripe/react-stripe-js` `Elements` reference for the Payment Element without an Intent and Card Elements said children rendered once Stripe and Elements were ready (lines 7–12, 518–519). On December 29, 2026, it says children render immediately and `useStripe()` and `useElements()` return `null` until both objects are ready. React developers should check both values before using them (lines 7–12, 516–517). For Payment and Express Checkout Elements, both captures require `mode`, a supported lowercase three-letter ISO `currency` and, in `payment` or `subscription` mode, `amount`. November left setup-mode amounts unspecified. December explicitly says to omit `amount` in `setup` mode. The eight-digit limit in the smallest currency unit and minimum of 0.50 USD or equivalent remain, with zero permitted for subscription coupons or free trials (both lines 33–48). November documented `paymentMethodOptions.paypal.capture_method` for capture timing (lines 326–335). December omits that field while retaining PayPal `setup_future_usage` (lines 326–333). Both still document top-level `captureMethod`, which influences available methods and should match the confirming Intent's `capture_method` (both lines 55–58). These wording changes do not establish when any SDK behavior changed or whether the nested PayPal option stopped working.

PASS · Pass. November lines 518–519 and December lines 516–517 establish the changed rendering guidance. Both captures at lines 33–48 and 55–58, together with November lines 326–335 and December lines 326–333, support the setup-mode clarification and nested PayPal capture omission while preserving top-level capture guidance. The answer correctly avoids inferring a release boundary or runtime removal.

## S3561 · ExpressCheckoutElement

`wiki/stripe-index.md` → `wiki/concepts/stripe-express-checkout-element.md` → `wiki/sources/source-stripe-js-react-stripe-js-elements-express-checkout-element.md` → `raw/stripe-js-react-stripe-js-elements-express-checkout-element-2026-12-29.md`

**For “ExpressCheckoutElement”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference tells React developers to render `ExpressCheckoutElement` from `@stripe/react-stripe-js` inside an `Elements` provider for one-click payment buttons (lines 5–9). With `layout.maxRows: 0` and `overflow: 'auto'`, the defaults, customers see one row and remaining buttons go into the menu. To show every eligible button without a menu, set `overflow: 'never'` without a positive `maxRows`. Layout does not establish wallet eligibility (lines 111–120, 128–163). Once rendered, this component passes the ready event payload to `onReady` instead of the Element instance (lines 219–221). In some browsers, `cancel` can follow `confirm` after authorization. If you use `cancel` to cancel the order, also refund the payment you just created (lines 200–211).

PASS · Pass. December lines 5–9 establish the React package, provider requirement and one-click payment purpose. Lines 111–120 and 128–163 support the layout rules and eligibility qualification. Lines 200–211 preserve the cancellation and refund warning. Lines 219–221 confirm the component-specific ready payload.

**What changed from November 7 to December 29 in “ExpressCheckoutElement”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

For developers rendering `ExpressCheckoutElement` from `@stripe/react-stripe-js` inside `Elements`, November 7, 2026 described `maxRows: 0` as unlimited. December 29, 2026 specifies one row with the default `overflow: 'auto'` and sends remaining buttons to the menu. To show every eligible button without a menu, use `overflow: 'never'`. Both dates prohibit a positive `maxRows` with that setting (both captures, lines 5–9, 111–120). November listed `allowedShippingCountries`, `phoneNumberRequired`, `shippingAddressRequired`, `emailRequired`, `applePay`, `lineItems` and `business` as creation options that default `billingAddressRequired` to `false`. December adds `shippingRates` at creation and specifies that later updates with any of the first four options also default it to `false`. Otherwise the default remains `true`, and an explicit boolean still overrides it (both captures, lines 73–81). December clarifies that this component’s `onReady` receives the ready event payload instead of the Element instance, preserving November’s payload instruction (both captures, lines 219–221). Apple Pay request descriptions were shortened without changing the listed fields (both captures, lines 26–72). The edits establish documentation changes, with no identified SDK version or rollout date.

PASS · Pass. Both captures at lines 111–120 establish the revised row-limit wording and unchanged overflow restriction. Lines 73–81 support the added creation option, four update conditions and unchanged explicit override. Lines 219–221 preserve the ready payload, and lines 26–72 show shortened Apple Pay descriptions with unchanged fields. The answer correctly avoids inferring an SDK release or runtime rollout.

## S3568 · IbanElement

`wiki/stripe-index.md` → `wiki/concepts/stripe-elements.md` → `wiki/sources/source-stripe-js-react-stripe-js-elements-other-iban-element.md` → `raw/stripe-js-react-stripe-js-elements-other-iban-element-2026-12-29.md`

**For “IbanElement”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference documents how React developers use `IbanElement` from `@stripe/react-stripe-js` to collect IBANs for SEPA Direct Debit and similar payment methods. `options.supportedCountries` must be `['SEPA']` (lines 7–8 and 43–45). Developers can set `placeholderCountry` to control the placeholder format. If omitted, some Elements locales select the country, such as `FR` for `fr`, and all others use `DE` (lines 46–48). Once fully rendered, `IbanElement` calls `onReady` with the Element instance as its only argument. `ExpressCheckoutElement` receives the ready event payload instead (lines 62–64). Readiness indicates rendering completion, not payment success.

PASS · Pass. December 29 lines 7–8, 43–48 and 62–64 support the React package, IBAN collection purpose, SEPA restriction, locale-dependent placeholder fallback, rendering trigger, sole Element instance argument and ExpressCheckoutElement exception.

**What changed from November 7 to December 29 in “IbanElement”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the React `IbanElement` reference listed `DE` as the `placeholderCountry` default and described `onReady` as receiving the ready event payload (lines 46–48 and 62–64). On December 29, 2026, it says an omitted `placeholderCountry` follows the Elements `locale` for some locales, such as `FR` for `fr`, and falls back to `DE` for all others. It says `onReady` receives only the Element instance after rendering, with the ready event payload reserved for `ExpressCheckoutElement` (lines 46–48 and 62–64). React developers who need a fixed placeholder country can set it explicitly and should handle the `IbanElement` instance in `onReady`. Both dates retain the `['SEPA']` restriction on `supportedCountries` (lines 43–45). The captures do not establish when runtime behavior changed or which SDK release introduced it.

PASS · Pass. Both captures at lines 46–48 and 62–64 establish the revised placeholder default and onReady argument descriptions. Lines 43–45 retain the SEPA restriction. The answer correctly distinguishes documentation changes from unverified runtime changes or SDK release timing.

## S3570 · PaymentRequestButtonElement

`wiki/stripe-index.md` → `wiki/concepts/stripe-payment-request.md` → `wiki/sources/source-stripe-js-react-stripe-js-elements-other-payment-request-button-element.md` → `raw/stripe-js-react-stripe-js-elements-other-payment-request-button-element-2026-12-29.md`

**For “PaymentRequestButtonElement”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference says React developers can use the deprecated `PaymentRequestButtonElement` with Stripe.js `dahlia` or earlier and `@stripe/react-stripe-js` 6.x. Stripe.js `endive` or later or `@stripe/react-stripe-js` 7.0.0 or later leaves the component unsupported. Stripe directs developers to migrate to the Express Checkout Element (line 7). Developers configure `options.paymentRequest` with a `PaymentRequest` object to display Apple Pay, Google Pay, Link (Onelink in the UK) or browser-based payment request buttons (lines 9–10, 21–22 and 63–64). A customer click supplies the click event payload to `onClick`. After full rendering, `onReady` receives only the Element instance. The ready event payload is the `ExpressCheckoutElement` exception (lines 66–72). Rendering does not establish payment success.

PASS · Pass. December 29 lines 7–10, 21–22 and 63–64 establish the React component’s purpose, configuration, deprecation, migration guidance and both SDK version boundaries. Lines 66–72 support the customer click trigger, callback arguments and ExpressCheckoutElement exception. The answer makes no claim about live availability or payment success.

**What changed from November 7 to December 29 in “PaymentRequestButtonElement”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the React `PaymentRequestButtonElement` reference already deprecated the component and advised migration to Express Checkout. December 29, 2026 added explicit compatibility limits. The component continues to work with Stripe.js `dahlia` or earlier and `@stripe/react-stripe-js` 6.x. Either Stripe.js `endive` or later or `@stripe/react-stripe-js` 7.0.0 or later is unsupported (both dates, line 7). For customer clicks, December points developers to the `paymentRequestButton` payload reference instead of `expressCheckoutElement`, retaining the same `onClick` trigger and payload description (both dates, lines 66–68). November said `onReady` received a ready event payload after full rendering. December tells developers to expect only the Element instance for this button and identifies `ExpressCheckoutElement` as the exception that receives the ready event payload (both dates, lines 70–72). The edits clarify which versions and callback arguments to use. They do not establish a runtime rollout date or a change to the click payload itself.

PASS · Pass. Both captures at line 7 and lines 66–72 confirm the retained deprecation and migration advice, newly explicit compatibility limits, corrected onClick destination and revised onReady argument description. The answer distinguishes documentation changes from runtime changes and preserves the unchanged click trigger and payload wording.

## S3571 · PaymentElement

`wiki/stripe-index.md` → `wiki/concepts/stripe-elements.md` → `wiki/sources/source-stripe-js-react-stripe-js-elements-payment-element.md` → `raw/stripe-js-react-stripe-js-elements-payment-element-2026-12-29.md`

**For “PaymentElement”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 reference directs React developers to render `PaymentElement` from `@stripe/react-stripe-js` inside an `Elements` provider to collect customer payment details across more than 40 payment methods (lines 7–10). Once rendered, `onReady` receives the Element instance as its only argument. `ExpressCheckoutElement` receives the ready event payload instead. Immediately before Stripe displays the skeleton loader, `onLoaderStart` receives an event containing `elementType` (lines 284–286, 297–299). Neither callback establishes payment success. Developers can select `'auto'`, `'accordion'` or `'tabs'` for `options.layout`. Only accordion supports `radios` (lines 21–39). Supply billing data disabled with `never` to `stripe.confirmPayment` or Stripe will reject the payment. Optional address fields omitted by `if_required` need no resubmission (lines 99–136). For Apple Pay deferred requests, setting either free-cancellation date or time zone requires the other, with a tz database name for the zone (lines 254–270).

PASS · Pass. December lines 7–10 establish the React component, provider requirement and collection purpose. Lines 284–286 and 297–299 establish callback timing, arguments and the ExpressCheckoutElement exception. Lines 21–39, 99–136 and 254–270 support the layout, billing confirmation and deferred cancellation qualifications.

**What changed from November 7 to December 29 in “PaymentElement”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

For `PaymentElement` from `@stripe/react-stripe-js` inside an `Elements` provider (both captures, lines 7–10), November 7, 2026 described `onReady` as receiving a ready event payload and `onLoaderStart` as receiving the Element instance (lines 282–284, 295–297). December 29, 2026 tells developers to take the instance as the sole `onReady` argument after rendering and read `elementType` from the `onLoaderStart` event immediately before the skeleton loader appears. `ExpressCheckoutElement` receives the ready payload instead (lines 284–286, 297–299). The timing stayed the same. November listed `'accordion'` and `'tabs'`, while December explicitly adds `'auto'` for Stripe-selected layout. Passing a type alone still uses its associated defaults, and `radios` remains accordion-only (both captures, lines 24–39). Both require `freeCancellationDate` and `freeCancellationDateTimeZone` together if either is set for an Apple Pay deferred request. December clarifies that the zone is a tz database name, with examples such as `Europe/Dublin` (November lines 254–268 and December lines 254–270). The edits do not establish a new default layout, a particular SDK version or a runtime rollout.

PASS · Pass. November lines 282–284 and 295–297 compared with December lines 284–286 and 297–299 establish revised callback arguments with unchanged timing. Both captures at lines 24–39 support the layout comparison. November lines 254–268 and December lines 254–270 confirm the unchanged cancellation pairing and added time zone guidance. The answer correctly limits the findings to documentation changes.

## S4023 · Add external payment methods (deprecated)

`wiki/stripe-index.md` → `wiki/concepts/stripe-custom-payment-methods.md` → `wiki/sources/source-stripe-payments-mobile-external-payment-methods.md` → `raw/stripe-payments-mobile-external-payment-methods-2026-12-29.md`

**For “Add external payment methods (deprecated)”, which action or information is documented, who can use it and under what conditions?**

Developers looking to add external payment methods to the Mobile Payment Element are directed to [Add custom payment methods](https://docs.stripe.com/payments/mobile/custom-payment-methods.md). Stripe marks the previous page content as deprecated (December 29, 2026 L5–11). The index still links iOS, Android and React Native guides (L13–19). All three were uncollected. The selector gives no SDK prerequisites, account eligibility rules or assurance of feature availability.

PASS · Pass. December 29 L5–11 establishes the Mobile Payment Element scope, deprecation and replacement. L13–19 confirms all three platform destinations. The supplied inventory confirms their uncollected status and the unchanged replacement capture. The answer correctly avoids inferring SDK requirements, eligibility or availability.

**What changed from November 7 to December 29 in “Add external payment methods (deprecated)”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, “Add external payment methods” described the Mobile Payment Element scope and listed iOS, Android and React Native guides without a deprecation notice (L5–15). On December 29, 2026, Stripe added “[Deprecated]” to the title and explicitly directed developers to [Add custom payment methods](https://docs.stripe.com/payments/mobile/custom-payment-methods.md) as the replacement (L5–11). The same three platform links remained (November 7 L13–15, December 29 L17–19). Developers now have a replacement documentation route. The edit establishes neither a mandatory SDK migration deadline nor removal of existing payment functionality.

PASS · Pass. November 7 L5–15 and December 29 L5–19 confirm the added deprecation notice and replacement link. November L13–15 and December L17–19 contain identical platform links. The answer correctly distinguishes the documentation change from any migration deadline or removal of functionality.
