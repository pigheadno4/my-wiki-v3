---
title: "Stripe — Customer Portal Configuration object"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/customer_portal/configurations/object"
raw_files:
  - "stripe-customer-management-cancellation-page-2026-12-29.md"
  - "stripe-customer-management-cancellation-page-2026-11-07.md"
  - "stripe-changelog-endive-2026-09-30-feedback-options-api-2026-11-07.md"
  - "stripe-changelog-clover-2025-11-17-portal-payment-method-configuration-2026-11-07.md"
  - "stripe-changelog-acacia-2024-12-18-portal-config-schedule-at-period-end-required-2026-11-07.md"
  - "stripe-api-customer-portal-configurations-object-2026-11-07.md"
tags: [stripe, billing, customer-portal, subscriptions, configuration, api]
---

## December 29, 2026 · Add a cancellation page to the customer portal

Customers can cancel subscriptions in the Stripe customer portal by default and can skip cancellation feedback. Businesses can configure a survey, customize the benefits customers see before canceling and offer alternatives through retention rules.

- In the Dashboard, select the portal configuration customers use, enable cancellation and turn on the survey. Select at least two reasons. Each custom reason must be unique and at most 100 characters. Select up to 25 custom reasons per configuration in addition to standard reasons. Save both the survey and the configuration. Review responses in subscription details, Stripe Sigma or `customer.subscription.updated` events (lines 19–47).
- In the product’s account and environment, add a lost-benefit variation of up to 80 characters per marketing feature and update the product. Variations apply to all its prices. Stripe doesn’t translate them automatically. Sandbox edits leave live products unchanged. Live edits can affect eligible flows immediately (lines 51–75).
- Missing or cleared variations fall back to marketing feature names. The portal omits the list if no product has features or variations. Retrieval failure doesn’t block cancellation. Among qualifying items, Stripe uses the product with the highest annualized charge for the item quantity before discounts. Metered items count as zero and the earlier item wins ties. Messages exclude pricing plan subscriptions and subscriptions with an attached billing cadence for invoice consolidation. Flexible billing mode alone doesn’t exclude them (lines 71–81).
- Use retention rules to offer alternatives. Existing retention coupon users can select an existing coupon under **Cancellations** in portal settings. Coupons and rules can’t be used together (lines 83–95).

On November 7, 2026, the guide described collecting a reason after cancellation, listed built-in choices and optional free text for **Other reason**, and named `subscription.updated` (lines 15–36). On December 29, 2026, it explicitly allows customers to skip feedback, documents survey setup and custom reason limits, and directs integrations to `customer.subscription.updated` (lines 19–47). It adds lost-benefit messaging and eligibility rules (December lines 49–81). November explained selecting or building a retention coupon inline (lines 38–48). December directs businesses to retention rules and limits its coupon instructions to existing users selecting an existing coupon, with no concurrent use of rules (lines 83–95). Both captures retain default portal cancellation and the option for businesses to create a customized deep-link workflow (November line 9, December lines 9–15). December omits November’s billing-mode comparison for period-end cancellation (November line 11). The omissions don’t establish removal of inline coupon creation, free text or billing-mode differences.

Evidence — [[raw/stripe-customer-management-cancellation-page-2026-12-29|Add a cancellation page to the customer portal, December 29]] · Lines 9–15, Collect a cancellation reason (17–47), Show lost benefits before cancellation (49–81), Deflect cancellation with alternatives (83–95).

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The 2026-11-07 [[stripe|Stripe]] REST reference describes `billing_portal.configuration`, including business information, feature settings, and the hosted login page. The nullable, expandable `application` identifies the Connect Application that created the configuration (raw lines 68–92, 100–110).

- [[source-stripe-api-customer-portal-configurations-create#October 2024 Acacia scheduled Portal downgrades]] — 2024-10-28.acacia reference. Portal Configuration downgrade scheduling at period end.

- [[source-stripe-api-customer-portal-configurations-create#July 2025 Basil Portal quantity adjustment]] — 2025-07-30.basil reference. Dated customer portal quantity adjustment limits and exact API coverage.

- [[raw/stripe-changelog-basil-2025-08-27-customer-portal-config-name-2026-11-07]] — 2025-08-27.basil reference. Dated internal-only Customer Portal configuration name.

- [[source-stripe-api-customer-portal-configurations-create#September 2025 Clover Portal trial update behavior]] — 2025-09-30.clover reference. Dated trial behavior for Portal subscription updates.

- [[source-stripe-api-customer-portal-configurations-create#December 2025 Clover Portal billing-cycle anchor]] — 2025-12-15.clover reference. Dated Customer Portal subscription update billing-cycle anchor field.

### November 2025 Clover Portal payment method configuration

The November 17, 2025 Clover changelog documents controlling which payment methods customers can use in the Portal. Select an existing Payment Method Configuration or create one with the allowed methods, then set its ID at `features.payment_method_update.payment_method_configuration` on the Customer Portal Configuration. Stripe says the Portal previously allowed customers to add any payment method enabled for the account. The release gives no fallback on omission, invalid-ID error, eligibility rules, effect on existing sessions, or observed selection behavior. (November changelog lines 9–17.)

The REST table adds `payment_method_configuration` on the Portal Configuration object’s `features.payment_method_update`. The seven SDK tables list the corresponding object-side binding. The direct REST upgrade uses `Stripe-Version: 2025-11-17.clover`. See the separately dated [[source-stripe-api-customer-portal-configurations-create#October 2025 Clover Portal payment method configuration|October Configuration Create and Update route]] and [[source-stripe-api-customer-portal-sessions-create#Overview|Portal Session Create]] for their own inputs. The November row lists no Session Create field. See [[stripe-payment-method-configurations#Use Cases|Payment Method Configuration use cases]] and [[source-stripe-api-changelog#Named release families and preview companions|Clover release navigation]]. (Lines 21–78.)

### September 2026 Endive portal cancellation feedback options

The September 30, 2026 Endive release adds `Billing.FeedbackOption` for custom subscription cancellation reasons. The API lists Create, Retrieve, Update, List and Deactivate. Configure feedback options on a Customer Portal configuration to let subscribers select a structured reason while canceling through the portal. The release gives no exact configuration field, resource input schema, option order or defaults, or effect of deactivation on already configured options (changelog raw lines 9–27).

The REST table separately lists `invalid_canceled_subscription_fields` on `Invoice.last_finalization_error`, `PaymentIntent.last_payment_error`, `SetupAttempt.setup_error`, `SetupIntent.last_setup_error`, `StripeError` and `Terminal.Reader.action.api_error`. The row identifies error schemas. It gives no trigger, affected mutation or HTTP status (raw lines 29–31). The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.endive` (raw lines 121–128).

See [[source-stripe-billing-retention-performance#Voluntary churn and cancellation feedback|cancellation feedback in retention reporting]] and [[stripe-subscriptions#PHP 21.3.0 Cancellation Feedback|the separate PHP SDK route]].

### November 2026 Customer Portal cancellation and retention settings

The November 7 [[stripe-subscriptions#Customer Portal|Customer Portal]] cancellation guide says subscription cancellation is enabled by default. Configure cancellation, optional reason collection and deflection in Dashboard Customer Portal settings. The guide links to a separate cancellation deep link and a billing-mode comparison for period-end behavior. [Cancellation and configuration](../../raw/stripe-customer-management-cancellation-page-2026-11-07.md#L5-L11)

The Dashboard lets the business select which built-in reasons to offer. The list includes price, missing features, an alternative, lack of need, and unmet expectations for service, ease of use or quality. **Other reason** allows optional free text. See the separate September Endive section above for the custom FeedbackOption API release. Find customer reasons in the subscription detail page, Stripe Sigma, or the webhook the guide calls `subscription.updated`. That is the guide's literal label for the webhook route. [Reasons and retrieval](../../raw/stripe-customer-management-cancellation-page-2026-11-07.md#L13-L36)

For the legacy coupon path, open **Cancellations** in Customer Portal settings and select a **Retention Coupon** or build one inline. The separate November Retention Rules guide says enabling rules automatically disables this setting and previously configured coupons stop applying to cancellation flows. It directs users to disable the rules before reverting to coupons. See [[stripe-billing-retention#Retention rules]] and [[source-stripe-billing-retention-rules#Overview]]. [Coupon setup](../../raw/stripe-customer-management-cancellation-page-2026-11-07.md#L38-L48) · [Rules transition](../../raw/stripe-billing-retention-rules-2026-11-07.md#L11-L17)

## Session selection and return behavior

- `active` indicates whether the configuration can be used to create portal sessions. `is_default` identifies the configuration that can be managed in the Dashboard and that sessions use unless a different configuration is specified at session creation (raw lines 76–77, 94–95).
- `default_return_url` is where the portal's return link redirects the customer. The Session Create operation can override that URL independently of configuration selection (raw lines 88–89).
- The fixture shows an active, non-default test-mode configuration with customer email and tax-ID updates and invoice history enabled. It also shows a disabled hosted login page. The example illustrates one feature set and does not establish product defaults (raw lines 9–66).

### December 2024 Acacia Portal schedule response requiredness

The `2024-12-18.acacia` changelog makes `features.subscription_update.schedule_at_period_end` required in Billing Portal Configuration responses and says consumers no longer need to handle null for it in that version. The headline calls it a period-end date. The table identifies the named response property without documenting a date or timestamp representation (changelog raw lines 5–17, 53–60).

The prose links to the [[source-stripe-api-customer-portal-configurations-update|Update]] request field. The December REST row changes the Configuration response. See the [[source-stripe-api-customer-portal-configurations-create#October 2024 Acacia scheduled Portal downgrades|October scheduled downgrade release]] for the earlier request and resource addition (changelog raw lines 9–17).

## Related

- [[stripe-subscriptions#Customer Portal]] — subscription portal context
- [[source-stripe-api-customer-portal-configurations-create]] and [[source-stripe-api-customer-portal-configurations-update]] — separate write contracts
- [[source-stripe-api-customer-portal-sessions-create]] — session-specific configuration and return settings
- [[source-stripe-inapp-digital-goods-customer-portal]] — iOS app integration with its dated mode and Connect scopes

## Raw Sources

- [[raw/stripe-customer-management-cancellation-page-2026-12-29|December 29, 2026 · Add a cancellation page to the customer portal]]

- [[raw/stripe-changelog-endive-2026-09-30-feedback-options-api-2026-11-07|September 2026 Endive portal cancellation feedback options]]
- [[raw/stripe-changelog-clover-2025-11-17-portal-payment-method-configuration-2026-11-07|November 17, 2025 Clover Portal payment method configuration changelog]]
- [[raw/stripe-changelog-acacia-2024-12-18-portal-config-schedule-at-period-end-required-2026-11-07|Portal Configuration schedule response, 2024-12-18.acacia]]
- [[raw/stripe-api-customer-portal-configurations-object-2026-11-07|2026-11-07 Customer Portal Configuration object API reference]]
- [[raw/stripe-customer-management-cancellation-page-2026-11-07|November 2026 Customer Portal cancellation-page settings]]
