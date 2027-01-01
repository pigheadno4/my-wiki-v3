---
title: "Stripe Docs — Payment method configurations"
type: source
date_ingested: 2026-05-08
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/payment-method-configurations"
raw_files:
  - "stripe-api-payment-method-configurations-update-2026-12-29.md"
  - "stripe-api-payment-method-configurations-create-2026-12-29.md"
  - "stripe-payments-payment-method-configurations-2026-12-29.md"
  - "stripe-connect-manage-payment-methods-2026-11-07.md"
  - "stripe-connect-multiple-payment-method-configurations-2026-11-07.md"
  - "stripe-api-payment-method-configurations-2026-11-07.md"
  - "stripe-api-payment-method-configurations-create-2026-11-07.md"
  - "stripe-api-payment-method-configurations-update-2026-11-07.md"
  - "stripe-payments-payment-method-configurations-2026-11-07.md"
  - "stripe-payment-method-configurations-2025.md"
tags: [stripe, payment-method-configurations, dynamic-payment-methods, payment-element, checkout, connect, pmc]
---

## December 29, 2026 · Update payment method configuration

Stripe’s `POST /v1/payment_method_configurations/{id}` reference now lists `vipps` as an optional request object for updating an existing account payment method configuration. The operation returns the updated configuration.

Supply the configuration’s required `id`. The optional `active` flag controls whether the configuration can be used for new payments. The optional `name` has a 100-character limit. Stripe describes Vipps as a single-use card wallet used in Norway, where customers authenticate and approve payments in the Vipps app.

> [!warning] Contradiction
> The example requests `acss_debit[display_preference][preference]=on`, but the non-live response shows `acss_debit.available` as `false` and both `display_preference.preference` and `display_preference.value` as `off`. Stripe does not explain the discrepancy. The example cannot establish successful enablement.

On November 7, 2026, the update parameter list went directly from `us_bank_account` to `wechat_pay` (lines 373–377). On December 29, 2026, Stripe inserted the optional `vipps` request object between them (lines 373–380). The cURL example added a trailing colon to the secret-key argument and changed `Stripe-Version` from `2026-10-28.endive` to `2026-12-16.endive` (both captures, lines 12–15). These edits establish neither a minimum API version for Vipps nor a rollout date. The required ID, activation scope and name limit stayed the same (both captures, lines 185–192 and 299–302), as did the documented return object (November lines 385–387, December lines 388–390).

Evidence — [[raw/stripe-api-payment-method-configurations-update-2026-12-29|Update payment method configuration, December 29]] · December 29, 2026 · Request and Response, lines 11–31 and 138–139. Parameters, lines 183–386, especially 185–192, 299–302 and 373–380. Returns, lines 388–390.

## December 29, 2026 · Create a payment method configuration

Stripe’s `POST /v1/payment_method_configurations` reference now lists `vipps` as an optional request object for creating a payment method configuration. The operation returns the payment method configuration object.

Supply `name` unless you provide `parent`, and supply `parent` unless you provide `name`. Each string has a 100-character maximum. Specify `parent` to create a child configuration. The reference leaves acceptance of both fields together unspecified.

Stripe describes Vipps as a single-use card wallet used in Norway. Customers authenticate and approve payments in the Vipps app. Listing the request field establishes neither account eligibility nor automatic enablement.

The request example names the configuration `Buy Now Pay Laters`, while the non-live response shows `Default` with `active` and `is_default` both true. The examples do not establish naming behavior, activation or default status for newly created configurations.

On November 7, 2026, the parameter list went directly from `us_bank_account` to `wechat_pay` (lines 372–376). On December 29, 2026, Stripe inserted the optional `vipps` object between them (lines 372–379). The cURL example also added a trailing colon to the secret-key argument and changed `Stripe-Version` from `2026-10-28.endive` to `2026-12-16.endive` (both captures, lines 12–15). These edits establish neither a minimum API version for Vipps nor a rollout date. The input conditions and limits remained unchanged (both captures, lines 293–296 and 310–313), as did the documented return object (November lines 384–386, December lines 387–389).

Evidence — [[raw/stripe-api-payment-method-configurations-create-2026-12-29|Create a payment method configuration, December 29]] · Request and Response, lines 11–181. Parameters, lines 183–385, especially 293–296, 310–313 and 375–376. Returns, lines 387–389.

## December 29, 2026 · Payment method configurations

Merchants and Connect platforms using dynamic payment methods with Payment Element or Checkout can select different payment method configurations for different checkout scenarios. Stripe filters enabled methods for compatibility and restrictions, then ranks eligible methods to optimize conversion.

- Accounts start with **Default Config**. Create additional configurations in the Dashboard or API. A new Dashboard configuration starts with all methods disabled. Set its status to **Active**, save changes and turn on the desired methods. Checkout’s general default of cards and other common methods does not describe a new Dashboard configuration.
- Use configurations for broad categories such as one-time purchases versus subscriptions. Combine them with `excluded_payment_method_types` for individual transactions. To control Apple Pay, Google Pay or Link per transaction, use the integration-specific `wallets` parameters instead.

On November 7, 2026, the deferred iOS and Android PaymentSheet examples omitted the capture method and Android passed `paymentMethodConfigurationId` as a constructor argument (lines 89–111). On December 29, 2026, both examples explicitly select asynchronous automatic capture and Android chains `.paymentMethodConfigurationId("pmc_234")` (lines 89–110). These are example edits, with no new capture requirement stated. December also corrects November’s `excluded_payment_methods_types` spelling in the combined-use sentence to `excluded_payment_method_types`, consistent with the existing exclusion guidance and wallet exception (November lines 151–164, December lines 150–163).

Evidence — [[raw/stripe-payments-payment-method-configurations-2026-12-29|Payment method configurations, December 29]] · December 29, 2026, lines 17–24, 28–68, 74–112, 127–146 and 150–163.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The May 8 and November 7, 2026 guides cover named payment method configurations for different checkout scenarios. Both require dynamic payment methods with Payment Element or Checkout. A merchant or platform can use different enabled sets by product, by one-time versus subscription checkout, or to offer connected accounts extra methods for a different subscription fee. The merchant or platform selects a configuration and Stripe filters its enabled methods by payment location, currency and applicable restrictions, then ranks eligible methods to optimize conversion.

## Create and enable a configuration

- The account starts with **Default Config**. Create additional named configurations in Dashboard Payment methods settings or with the Payment Method Configurations API.
- A newly created Dashboard configuration starts with all methods disabled. Set the configuration status to **Active**, save it, and turn on the desired methods. Configuration status and method enablement are separate settings. The November guide links to the Dashboard **Payment methods review** page, where merchants can review a transaction ID or enter amount and currency.
- API creation accepts a Dashboard-readable `name` and optional named method fields. Both captures use `affirm` and `klarna` with `display_preference.preference` set to `on`. May uses Node's `stripe.paymentMethodConfigurations.create()`. November shows cURL against `/v1/payment_method_configurations`.

- [[raw/stripe-api-payment-method-configurations-list-2026-11-07]] — List Payment Method Configurations with active and Connect application filters. Dashboard parent configuration has a separate route.

- [[raw/stripe-changelog-basil-2025-04-30-add-pix-to-payment-method-configuration-2026-11-07]] — April Basil Pix configuration addition for dynamic payment methods.

- [[raw/stripe-changelog-clover-2025-10-29-mb-way-payment-method-configuration-2026-11-07]] — 2025-10-29.clover reference. Dated MB WAY support in Payment Method Configuration.

- [[raw/stripe-changelog-clover-2025-10-29-stablecoin-payments-pmc-2026-11-07]] — 2025-10-29.clover reference. Dated crypto payment support in Payment Method Configuration.

- [[raw/stripe-changelog-dahlia-2026-05-27-payment-method-configurations-active-status-filtering-2026-11-07]] — 2026-05-27.dahlia reference. Dated Payment Method Configurations active-status list filter.

### Create a Payment Method Configuration API

The November 7, 2026 [Create API reference](https://docs.stripe.com/api/payment_method_configurations/create) documents `POST /v1/payment_method_configurations` and returns the configuration object. `name` is required unless `parent` is supplied, and `parent` is required unless `name` is supplied. Pass the parent configuration ID to create a child configuration. Each string has a 100-character maximum. The reference leaves whether both may be supplied and their validation errors unspecified (raw lines 5–16, 293–296, 310–313 and 384–386).

The parameter table lists optional method-specific objects, with linked query pages for their schemas. The `2026-10-28.endive` request passes the name “Buy Now Pay Laters”. The non-live response is named “Default” and marked active and default. Those fixtures do not establish what this API returns for a supplied name or the activation, defaults, or method availability of a newly created configuration. The Dashboard activation path remains separately documented above (raw lines 11–16, 20–181 and 183–382).

### Update a Payment Method Configuration API

The November 7, 2026 [Update API reference](https://docs.stripe.com/api/payment_method_configurations/update) documents `POST /v1/payment_method_configurations/{id}`. The ID is required, and the response is the updated account configuration. The optional `active` flag controls whether the configuration can be used for new payments. The optional `name` is limited to 100 characters. See the method-specific query links for the detailed input shapes (raw lines 11–16, 183–192, 299–302 and 385–387).

The `2026-10-28.endive` request fixture sets `acss_debit[display_preference][preference]=on`, while the non-live response shows ACSS Debit unavailable and its `display_preference.preference` and `display_preference.value` set to `off`. The capture does not explain the discrepancy, define the effect on existing payments, or establish merchant eligibility (raw lines 11–30 and 138–139).

## Apply a configuration

Copy the configuration's `pmc_...` ID from the Dashboard. The examples use dynamic selection without an explicit `payment_method_types` list. The separate November Payment Method Configurations API overview states that boundary explicitly. ([[raw/stripe-api-payment-method-configurations-2026-11-07|November API overview, line 25]])

- **Deferred Web Payment Element** uses `paymentMethodConfiguration` in its client options.
- **Deferred iOS and Android PaymentSheet** use `paymentMethodConfigurationId` in the intent configuration.
- **Server creation** uses `payment_method_configuration` on a PaymentIntent or on a Checkout Session without a Payment Element. The PaymentIntent examples explicitly enable `automatic_payment_methods`. Both captures state that the latest API version described there enables it by default. The May server examples use Node and the November examples use cURL for these same fields.

For Connect account selection, the separate November API overview describes direct configurations for payments created on the merchant or platform’s own Stripe account and child configurations for payments on connected accounts using direct charges or `on_behalf_of`. Dashboard-managed parent configurations set defaults and control connected-account overrides. See that overview for charge-type scope. ([[raw/stripe-api-payment-method-configurations-2026-11-07|November API overview, lines 27–33]])

- [[raw/stripe-api-payment-method-configurations-retrieve-2026-11-07]] — Retrieve a payment method configuration by ID. See the separate family overview for parent configuration scope.

### Select a Connect configuration by charge type

The November 7, 2026 [Payment Method Configurations API overview](https://docs.stripe.com/api/payment_method_configurations) gives the charge-type scope. Direct configurations apply to payments created on your own account, including Connect destination charges, separate charges and transfers, and payments outside Connect. It describes child configurations for payments created on connected accounts using direct charges and charges with `on_behalf_of` (raw lines 25–31).

The parent supplies defaults and controls which child settings a connected account can override. Supply a parent ID at payment time and Stripe automatically resolves the connected account's associated child configuration. Manage the parent in Dashboard. Parents are unavailable in this API, whose endpoint map links create, update, retrieve and list (raw lines 7–23 and 33).

- [[source-stripe-api-payment-method-configurations-object]] — Payment Method Configuration object and Connect parent/child meanings.

- [[source-stripe-payment-method-configurations#November 2026 Connect payment method management]] — Dated managing payment methods for connected accounts.

- [[source-stripe-payment-method-configurations#November 2026 Connect multiple payment method configurations]] — Dated Connect account preferences and Checkout payment method configuration.

#### November 2026 Connect multiple payment method configurations

With dynamic payment methods, a platform can choose different active Dashboard parent configurations for connected-account checkout scenarios. Each parent has an associated child on each connected account. The guide uses `is_default` to identify the fallback when no configuration ID is supplied.

**Parent defaults.** On and Off defaults allow a connected account with the appropriate access to change its preference. Blocked turns the method off for connected accounts and prevents connected owners from enabling it. The platform can override a block for an individual connected account. Full Dashboard users can edit permitted preferences in their child configuration. The platform can also build an API-backed interface for account owners.

**Child readback and write.** Read using the child ID and connected-account context. In this guide, `available` combines an active capability with an effective on preference. The `display_preference.preference` field is writable. `overridable` and effective `value` are read-only. A preference of `none` means the owner has not changed the default, while `on` or `off` records an owner choice. The response and configurability are limited to methods relevant to the connected account’s country.

The example read uses an ID-addressed path and includes `Stripe-Account`, while its sample response is list-shaped. The update example writes Affirm’s preference and omits the account header shown in the read. These fixtures do not establish a working request or its response shape for the shown context. See [child read and update examples, lines 44–154](../../raw/stripe-connect-multiple-payment-method-configurations-2026-11-07.md#L44-L154).

**Checkout selection.** Pass the parent ID and Stripe resolves the corresponding child. The examples show Checkout Session and PaymentIntent fields on the server, with `Stripe-Account` in the PaymentIntent fixture, and a separate deferred Payment Element example. The deferred JavaScript snippet literally prints `payment_method_configuration`. The general guidance in [[#Apply a configuration|Apply a configuration]] separately uses `paymentMethodConfiguration` for the deferred Web Payment Element, so keep the spellings scoped to their examples. The guide says Apple Pay, Google Pay and Link depend on card enablement in this flow. It supplies no wallet defaults or observed rendering. See [checkout and card-dependent methods, lines 158–200](../../raw/stripe-connect-multiple-payment-method-configurations-2026-11-07.md#L158-L200).

See [[source-stripe-api-payment-method-configurations-object#Child links and payment methods|Payment Method Configuration object]] and [[stripe-payment-method-configurations#Use a Configuration at Checkout|configuration use at checkout]].

### November 2026 Connect payment method management

The November Connect guide assigns payment method settings to the connected account for direct charges and indirect charges with `on_behalf_of`. Platform settings apply to other indirect charges and the platform's own payments. In each group the default configuration applies if the payment specifies no other configuration.

**Defaults and overrides.** Use the Dashboard to create and manage platform defaults for connected accounts and review changes in the confirmation dialog. The API can override supported settings for individual accounts. **On by default** and **Off by default** change accounts that inherit the setting and preserve explicit choices. **Blocked** prevents a connected account from turning the method on. Certain methods require per-account activation. Where country defaults are supported, changing the main default also sets all country defaults.

Self-management is enabled per configuration for connected accounts with the full Dashboard or the embedded Payment method settings component. For accounts without self-management, the platform can clear **Inherit from platform settings** on the account. If a method requires the connected account to activate it, the platform cannot select **Enabled** there. A method with a corresponding capability that is not enabled by default also requires a capability request.

**Eligibility and capability state.** The Dashboard distinguishes missing information, ineligible, eligible and enabled. Factors include capability requirements, account role, country, MCC and fraud restrictions. Account-list exports exclude accounts with no payment activity in the past 90 days unless they are less than 30 days old. An enabled account with an associated capability can display the capability status instead.

The opening says manually specified payment methods must be enabled. The eligibility table separately says an **Eligible** account that has not enabled the method can accept it when explicitly included on a transaction. These captured statements do not establish a universal rule for explicit inclusion.

**Capability requests.** Setting a method on by default triggers requests for existing eligible accounts that need the capability and have fulfilled its requirements. Automatic requests on new accounts apply only if the method adds no new requirements. Activation can take time. A request with unmet requirements can restrict the account. The Accounts v2 examples use Merchant capability fields and `2026-10-28.preview`. The Accounts v1 examples use the capability list and update endpoints.

See [[source-stripe-payment-method-connect-support#Activation and descriptors|Connect method activation and descriptors]].

- [[source-stripe-connect-supported-embedded-components-payment-method-settings#November 2026 Connect embedded payment method settings]] — Embedded payment method settings, Account Session and authentication control.

## Checkout wallet guidance

The May Checkout section gives Apple Pay enabled and Google Pay disabled as defaults. It says Stripe filters Google Pay if automatic tax is enabled without collecting a shipping address, and specifies that Stripe-hosted Checkout pages need no integration changes to enable either wallet. It says Stripe handles those wallet payments the same way as other card payments. These are dated Checkout statements. Newly created Dashboard configurations start with methods disabled as described above (May lines 148–154 and 29–46).

The November section says Checkout supports Apple Pay and Google Pay with no integration changes and links to the Checkout Sessions wallet test variant. Its wording omits the May defaults and the automatic-tax condition. The canonical wallet testing index lists separate testing variants. This leaves current defaults, filtering and rendering unresolved for a particular account or integration (November lines 127–132). [[raw/stripe-testing-wallets-2026-11-07|November wallet testing index, lines 5–16]]

## Configurations and transaction-level exclusions

Use configurations for broad categories of transactions and `excluded_payment_method_types` for fine-grained exclusions on PaymentIntents, SetupIntents, Checkout and Payment Element. A configuration and a per-transaction exclusion can be used together. The combined-use sentence in both captures shows the stray spelling `excluded_payment_methods_types`. The surrounding passages and the separate dynamic-payment-methods request example use `excluded_payment_method_types`.

Use the integration-specific `wallets` parameters to control Apple Pay, Google Pay or Link for one transaction. The exclusion field is for other supported methods (May lines 177–194, November lines 149–166). See [[source-stripe-dynamic-payment-methods]] and its November exclusion example. [[raw/stripe-payments-payment-methods-dynamic-payment-methods-2026-11-07|November dynamic payment methods, lines 89–105]]

## CDN Assets

- `raw/assets/stripe-payment-method-configurations.png` is the May Dashboard UI screenshot (168 KB). The November capture references a CDN image.

## Related Pages

- [[stripe-payment-method-configurations]]
- [[stripe-dynamic-payment-methods]]
- [[stripe-payment-method-rules]]
- [[stripe]]

## Raw Sources

- [[raw/stripe-api-payment-method-configurations-update-2026-12-29|December 29, 2026 · Update payment method configuration]]

- [[raw/stripe-api-payment-method-configurations-create-2026-12-29|December 29, 2026 · Create a payment method configuration]]

- [[raw/stripe-payments-payment-method-configurations-2026-12-29|December 29, 2026 · Payment method configurations]]

- [[raw/stripe-connect-manage-payment-methods-2026-11-07|Manage payment methods for connected accounts]]
- [[raw/stripe-connect-multiple-payment-method-configurations-2026-11-07|Multiple payment method configurations for connected accounts]]
- [[raw/stripe-api-payment-method-configurations-2026-11-07|Payment Method Configurations API overview, 2026-11-07]]
- [[raw/stripe-api-payment-method-configurations-create-2026-11-07|Create a Payment Method Configuration API, 2026-11-07]]
- [[raw/stripe-api-payment-method-configurations-update-2026-11-07|Update a Payment Method Configuration API, 2026-11-07]]
- [[raw/stripe-payments-payment-method-configurations-2026-11-07|Payment method configurations, captured 2026-11-07]] — full guide (166 lines) with cURL examples and Checkout wallet testing navigation.
- [[raw/stripe-payment-method-configurations-2025|Payment method configurations, captured 2026-05-08]] — full guide (194 lines) with Node examples and dated Checkout wallet defaults and filtering.
