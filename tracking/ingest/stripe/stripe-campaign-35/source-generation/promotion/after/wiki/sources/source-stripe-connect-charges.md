---
title: "November 2026 Connect charge types"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/charges"
raw_files:
  - "stripe-connect-statement-descriptors-2026-11-07.md"
  - "stripe-connect-configuration-migration-guide-2026-11-07.md"
  - "stripe-connect-connect-cross-border-payouts-2026-11-07.md"
  - "stripe-connect-direct-charges-multiple-accounts-2026-11-07.md"
  - "stripe-connect-express-dashboard-payments-2026-11-07.md"
  - "stripe-connect-charges-2026-11-07.md"
tags: [stripe, connect, charges, transfers, refunds]
---

## November 2026 Connect charge types

The November 7, 2026 guide uses charge type to determine where the payment appears, how connected accounts receive funds, whose statement details apply and which balance covers refunds and chargebacks (raw lines 9–35).

- [[source-stripe-connect-margin-reports#November 2026 Connect Margin Reports]] — Dated reporting dimensions and margin reconciliation scope.

- [[source-stripe-connect-marketplace-quickstart#November 2026 Connect Marketplace quickstart]] — Dated hosted Checkout Marketplace examples with separate payment and onboarding scopes.

### Direct and indirect charges

| Charge type | Payment and transfer | Fee and balance responsibility |
| --- | --- | --- |
| Direct | The charge appears on one connected account's balance and settles in its country. It requires active `card_payments`. An application fee can credit the platform. | The Stripe fee payer is configurable. Refunds and disputed amounts debit the connected account. The dispute fee depends on configuration. |
| Destination | The platform creates the charge and immediately transfers some or all funds to one connected account. | Stripe fees, refunds and chargebacks debit the platform. |
| Separate charges and transfers | The platform creates the charge and sends decoupled transfers to one or more accounts, including when the recipient is unknown at charge time. | Stripe fees, refunds and chargebacks debit the platform. Transfers depend on available platform funds. A transfer associated with a charge can wait for those funds to become available. |

The guide recommends avoiding direct charges for legacy v1 Express and Custom accounts, suggesting Accounts v2 or destination charges instead. It describes Managed Risk on direct charges subject to availability and labels the destination-charge option private preview. Destination and separate charges have region-specific cross-border support. The guide describes a same-region requirement elsewhere unless using `on_behalf_of`, and routes exact regional eligibility to separate documentation (lines 37–114, 156–164).

- [[source-stripe-legacy-apis#November 2026 legacy Connect customer cloning with Tokens]] — Dated legacy Connect shared-customer cloning and direct-charge scope.

- [[source-stripe-connect-charges#November 2026 supported Connect configuration migration]] — Dated charge and account-model migration through new accounts.

- [[source-stripe-connect-charges#November 2026 Connect cross-border payouts]] — Dated Connect cross-border payout eligibility, agreements and charge scope.

- [[source-stripe-connect-cost-passthrough#November 2026 Connect cost passthrough]] — Dated fee collection, passthrough and account balance handling.

- [[raw/stripe-connect-direct-charge-buy-rate-reporting-overview-2026-11-07]] — Exact November Connect direct-charge buy-rate reporting overview.

- [[raw/stripe-connect-direct-charges-2026-11-07]] — Exact November Connect direct-charge integration guide.

- [[source-stripe-connect-accounts-v2-connected-account-configuration#November 2026 Connect direct charge fee payer behavior]] — Dated Connect direct-charge fee billing and responsibility.

- [[source-stripe-connect-charges#November 2026 Connect direct-charge PaymentMethod cloning]] — Dated platform PaymentMethod reuse across separate connected accounts.

- [[source-stripe-connect-embedded-risk#November 2026 Connect embedded Managed Risk]] — Dated risk communications, component routes and Managed Risk scope.

- [[raw/stripe-connect-end-to-end-saas-platform-2026-11-07]] — Exact dated Accounts v1 SaaS integration option chooser.

- [[source-stripe-connect-how-connect-works#November 2026 how Connect works]] — Dated Connect platform, charge, integration and account responsibility overview.

- [[source-stripe-connect-integration-recommendations#November 2026 Connect integration recommendations]] — Dated Connect integration recommendations for charges, fraud and payment tools.

- [[source-stripe-connect-interactive-platform-guide#November 2026 Connect interactive platform guide]] — Dated platform guide options, Managed Risk scope and Express preview.

- [[raw/stripe-connect-marketplace-2026-11-07]] — Exact November Connect platform-MoR Marketplace overview.

- [[raw/stripe-connect-marketplace-essential-tasks-2026-11-07]] — Exact November Marketplace task checklist and overview.

- [[raw/stripe-connect-marketplace-tasks-accept-payment-2026-11-07]] — Exact Marketplace payment architecture chooser.

- [[source-stripe-connect-marketplace-tasks-accept-payment-destination-charges#November 2026 Marketplace destination charges]] — Dated Marketplace destination charge, account routing and fulfillment example.

- [[source-stripe-connect-marketplace-tasks-accept-payment-separate-charges-and-transfers#November 2026 Marketplace separate charges and transfers]] — Dated Marketplace use of separate charges, transfers and payment confirmation.

- [[source-stripe-connect-marketplace-tasks-app-fees#November 2026 Marketplace application fees]] — Dated Marketplace application fee and platform balance treatment.

- [[source-stripe-connect-payment-links#November 2026 Connect Payment Links]] — Connect Payment Links charge-type scope, Dashboard transfer steps and webhook evidence.

- [[source-stripe-connect-risk-management-managed-risk#November 2026 Connect Managed Risk]] — Connect Managed Risk options, eligibility, implementation and losses.

- [[source-stripe-connect-saas-tasks-accept-payment#November 2026 acceptance of direct charges in Connect SaaS]] — Connect SaaS hosted Checkout direct charges and fulfillment scope.

- [[raw/stripe-connect-separate-charges-and-transfers-2026-11-07]] — Seven Connect separate charges and transfers integration selectors.

- [[source-stripe-connect-subscriptions#November 2026 subscriptions with Connect]] — Connect direct and destination subscriptions, fee behavior and billing connected businesses.

- [[source-stripe-data-query-connect-data#November 2026 querying Connect data]] — Connect SQL query paths for charges, transfers and account context.

### November 2026 supported Connect configuration migration

The [November 7, 2026 migration guide](https://docs.stripe.com/connect/configuration-migration-guide) says that for destination charges and separate charges and transfers the platform covers negative balances and pays Stripe fees, and connected accounts cannot manage refunds or disputes. Stripe recommends assigning both responsibilities to the platform for these charge types, with or without `on_behalf_of`. Direct charges in the same integration still follow connected-account settings (raw lines 9–21).

- [[source-stripe-connect-charges#November 2026 Express Dashboard payment visibility]] — The separate November Express Dashboard guide describes feature-gated refund and dispute actions on destination charges using on_behalf_of.

- [[source-stripe-api-account-sessions-object#November 2026 Connect embedded disputes list]] — The separate November embedded Disputes List guide describes feature-gated destination on_behalf_of actions. Scope overlap remains unresolved.

- [[source-stripe-api-account-sessions-object#November 2026 embedded disputes for an individual payment]] — The separate per-payment component documents an on_behalf_of destination route with its own permissions.

- [[source-stripe-connect-supported-embedded-components-payment-details#November 2026 Connect embedded payment details]] — Separate Payment Details overlay guidance for connected-account Charge context and feature-gated on_behalf_of actions.

- **Switch to direct charges.** This option preserves the described configuration where Stripe bears negative balance liability and connected accounts pay processing fees. It shifts charge events, stored customer and payment data, revenue recording, and refund and dispute handling to connected-account context. The connected account must be merchant of record. The guide separately says that for indirect charges the platform is merchant of record by default, with `on_behalf_of` able to designate the connected account. Clone relevant saved PaymentMethods from the platform explicitly. The API changes section announces PaymentIntent examples without including request examples in the capture (raw lines 23–72).
- **Keep indirect charges and change who is responsible.** Move users from the full Stripe Dashboard to an Express Dashboard or embedded experience. Create new connected accounts with the desired configuration and re-onboard because Stripe does not support directly changing an existing account's type. Plan for terms changes, communications, support, and feature parity. A new Account's `metadata.migrated_from_account_id` can record the old ID. Copying customers and payment methods is a separate step. The documented options include networked onboarding or prefill, with confirmation and renewed acceptance of Connect terms when completing the described hosted or embedded onboarding. Stripe recommends starting with a small group and onboarding new users on the new configuration while moving existing accounts in phases (raw lines 74–108).

See [[source-stripe-api-v2-core-accounts-create#Create a configured Account]] for account creation and [[source-stripe-connect-accounts-v2-migrate-integration#November 2026 Connect integration migration to Accounts v2]] for the separate API transition.

### November 2026 Connect direct-charge PaymentMethod cloning

The [November 7, 2026 guide](https://docs.stripe.com/connect/direct-charges-multiple-accounts) sets up a platform Customer and PaymentMethod for later direct charges across multiple connected accounts. Confirm the platform SetupIntent on the client so the customer can complete any required authentication. Successful confirmation creates and attaches the PaymentMethod to the platform Customer. The guide says country-specific authentication may require `on_behalf_of` for an account in the connected account's country. As a setup alternative, a PaymentIntent with `setup_future_usage` accepts the customer's payment on the platform and credits the platform balance. The connected-account direct charge is a separate step (cloning guide lines 11–47).

Clone a `card` or `us_bank_account` PaymentMethod by using the connected account in `Stripe-Account` and passing the original platform Customer and PaymentMethod IDs. The clone has its own ID and inherits the setup. It remains independent of the platform original and is not synchronized (cloning guide lines 49–67).

- **One-time direct charge.** The example requests confirmation with `off_session=true`. Creating a charge using an unattached clone consumes the clone and leaves the original available to clone again. The guide gives no consumption rule for a failed confirmation attempt. For one-time use, update platform objects and clone again for each direct charge (cloning guide lines 69–84 and 92–94).
- **Recurring direct charges.** Create a separate Customer on the connected account, attach the clone and create a Subscription. Update each corresponding connected Customer when platform Customer data changes. When the original platform PaymentMethod changes, create a replacement clone and attach it to the connected Customer and Subscription in every account storing the method for recurring payments (cloning guide lines 86–96).

The examples show no observed payment or setup result. See [[source-stripe-payment-methods#Single-use and reusable methods]] for PaymentMethod lifecycle and [[source-stripe-legacy-apis#November 2026 legacy Connect customer cloning with Tokens]] for the separately deprecated Tokens workflow.

### Settlement and payment methods

On an indirect charge, `on_behalf_of` sets the connected account as the business of record, uses its country for settlement and fee structure, and uses its statement descriptor. For a connected account in a different country, the guide also names its address and phone. On indirect charges the fee remains assessed on the platform. Dynamic payment method configurations can target connected accounts for direct charges or indirect charges with `on_behalf_of`. Indirect charges without it use the platform's settings. Some methods can only be enabled by the account owner (lines 116–136, 166–170).

- [[source-stripe-connect-charges#November 2026 Connect cross-border payouts]] — Dated Connect cross-border payout eligibility, agreements and charge scope.

- [[source-stripe-connect-invoices#November 2026 Connect invoicing]] — Dated Connect invoicing, account context and payment routes.

- [[source-stripe-connect-marketplace-tasks-accept-payment-destination-charges#November 2026 Marketplace destination charges]] — Dated Marketplace destination charge, account routing and fulfillment example.

- [[source-stripe-connect-merchant-of-record#November 2026 Connect merchant of record]] — Dated Connect merchant of record, charge structures and disclosures.

#### November 2026 Connect statement descriptor resolution

The November 7, 2026 Connect descriptor guide distinguishes a full static descriptor from a static prefix plus dynamic suffix. The platform and connected accounts with `card_payments` must have a descriptor of at least five characters. Create or update it by API, set it in hosted or embedded onboarding, or use the full or Express Dashboard. The platform must set it if it handles onboarding. After onboarding, the documented Account Update route for descriptor and prefix applies to accounts without the full Stripe Dashboard. [Descriptor raw lines 11–41.](../../raw/stripe-connect-statement-descriptors-2026-11-07.md#L11-L41)

For hosted and embedded onboarding, the guide describes assembling an unset full descriptor from the business profile name, doing-business-as wording, URL and legal name. It describes taking the first ten characters of that descriptor for a generated prefix. The generation prose names `settings.payments.statement_descriptor_prefix`, while the setter examples use `settings.card_payments.statement_descriptor_prefix`. A higher-priority value can reset an auto-derived descriptor, with business profile name before URL before legal name. Changing the full descriptor recalculates the prefix even if the previous prefix was manually set. See [[source-stripe-api-accounts-update#October 2023 Account statement descriptor defaults|the separate Account descriptor-default change]]. [Descriptor raw lines 28–41](../../raw/stripe-connect-statement-descriptors-2026-11-07.md#L28-L41), [74–76](../../raw/stripe-connect-statement-descriptors-2026-11-07.md#L74-L76) and [112–143.](../../raw/stripe-connect-statement-descriptors-2026-11-07.md#L112-L143)

Destination charges and separate charges and transfers without `on_behalf_of` use the platform’s static component. Direct charges and those two indirect types with `on_behalf_of` use the connected account’s static component, which requires `card_payments`. For general support information, the guide looks at the account’s business-profile support fields, then the platform’s corresponding fields, then the account’s identity. With `on_behalf_of`, it first looks at the designated connected account, then falls back for missing business information to the platform’s business profile and then the platform’s identity. A missing connected-account prefix for a dynamic descriptor falls back separately to the platform prefix. The card prefix is 2–10 characters. The first 22 characters sent to card networks include the separator `*` and space. The guide supplies no observed bank statement. [Descriptor raw lines 78–110](../../raw/stripe-connect-statement-descriptors-2026-11-07.md#L78-L110) and [141–147.](../../raw/stripe-connect-statement-descriptors-2026-11-07.md#L141-L147)

- **Charges API.** From `2019-02-19`, `/v1/charges` treats `statement_descriptor` as the dynamic component and uses `statement_descriptor_suffix` if both are sent. Before that API version, the guide says those inputs are ignored and the platform’s static descriptor is used. [Descriptor raw lines 95–99.](../../raw/stripe-connect-statement-descriptors-2026-11-07.md#L95-L99)
- **One-time PaymentIntents.** Use `statement_descriptor_suffix` for cards and `statement_descriptor` for a non-card override. See [[source-stripe-payment-intents#Descriptor and metadata boundaries|PaymentIntent descriptor fields]]. [Descriptor raw lines 145–165.](../../raw/stripe-connect-statement-descriptors-2026-11-07.md#L145-L165)
- **Subscriptions and invoices.** Stripe creates the associated PaymentIntent. For a subscription payment the guide uses the Invoice descriptor first, then the Product descriptor for the first qualifying item in the Subscription’s `items.data`, then the charge-type default. Finalized subscription invoices normally cannot be edited. To add a custom descriptor, the guide instructs setting Subscription `collection_method=send_invoice` and possibly Invoice `auto_advance=false`. [Descriptor raw lines 167–182.](../../raw/stripe-connect-statement-descriptors-2026-11-07.md#L167-L182)
- **Japanese accounts.** The v1 fixtures set Kanji and Kana static descriptors and prefixes under `settings.payments` and `settings.card_payments`, respectively. Dynamic Kanji and Kana card suffixes are under `payment_method_options[card]`. [Descriptor raw lines 184–240.](../../raw/stripe-connect-statement-descriptors-2026-11-07.md#L184-L240)

- [[source-stripe-get-started-account-statement-descriptors#November 2026 Stripe account statement descriptors]] — Direct-account descriptor validation, payment and subscription precedence and Japanese script scope.

### November 2026 Connect cross-border payouts

The [November 7, 2026 Connect cross-border payouts guide](https://docs.stripe.com/connect/connect-cross-border-payouts) describes transfers in the connected account's local currency across supported regions. It lists the US, UK, EEA, Canada and Switzerland for both platform and connected-account location, regardless of the payment settlement currency. Stripe says self-serve cross-border payouts outside those regions are unsupported and points to sales or Global Payouts. Fees depend on the recipient's location. The capture links to pricing, verification, currencies and bank account formats for the details (raw lines 7–26 and 36–40).

The guide lists three eligible funds flows for this named product: separate charges and transfers without `on_behalf_of`, top-ups and transfers, and destination charges without `on_behalf_of`. It excludes connected accounts under a recipient service agreement and routes those accounts to [Global Payouts](https://docs.stripe.com/global-payouts.md) (raw lines 28–34).

The separately scoped [legacy Express guide](../../raw/stripe-connect-express-accounts-2026-11-07.md#L32-L42) describes a recipient service agreement as a way for legacy Express platforms to enable cross-border transfers, with restricted access to capabilities. That guidance is for platforms already using legacy connected account types (Express raw lines 11–13 and 32–42). The two guides do not establish interchangeable eligibility.

- [[source-stripe-connect-express-accounts#Legacy prerequisites and account creation]] — The November legacy Express guide separately describes the recipient-agreement path for legacy cross-border transfers.

### Refunds and disputes

If the debited balance lacks refund funds, the guide describes `pending` refunds that Stripe automatically processes when funds become sufficient. In a destination refund that also requests reversal, an insufficient connected balance produces an error instead of a pending refund. Transfers can be reversed to recover indirect refund or dispute costs. For indirect disputes, with or without `on_behalf_of`, Stripe debits the platform for the disputed amount and fee. The guide separately says attempting an external-account debit for a negative connected balance requires `debit_negative_balances=true` (lines 138–164). This capture supplies no account-specific eligibility or observed payment, reversal, refund or dispute result.

- [[source-stripe-connect-disputes#November 2026 Connect payment disputes]] — Dated direct and indirect dispute, fee and reversal responsibilities.

- [[raw/stripe-connect-marketplace-essential-tasks-2026-11-07]] — Exact November Marketplace task checklist and overview.

- [[source-stripe-connect-marketplace-tasks-refunds-disputes#Keep insufficient-balance cases scoped]] — The Marketplace guide compares insufficient platform and connected balances and distinguishes the guides’ successful wording from the Refund object status succeeded.

- [[source-stripe-connect-merchant-of-record#November 2026 Connect merchant of record]] — Dated Connect merchant of record, charge structures and disclosures.

- [[source-stripe-connect-disputes#November 2026 direct charge refunds and disputes for Connect SaaS]] — Connect SaaS direct-charge refunds, disputes and fee liability.

#### November 2026 Express Dashboard payment visibility

Enabling `View payments` adds a payments tab to the Express Dashboard. What a connected account sees and can do in that list depends on the charge type and the platform's enabled features.

| Charge type | Information in the payments list | Refund and dispute controls |
| --- | --- | --- |
| Direct charges and destination charges with `on_behalf_of` | Full payment information, including payment method details, processing and platform fees, customer information, and refund and dispute history | `Issue refunds` and `Manage disputes` enable the respective actions |
| Destination charges without `on_behalf_of` and separate charges and transfers | Only the transfer amount associated with the selected charge | No additional payment details or refund or dispute actions |

The November [[source-stripe-connect-charges#November 2026 supported Connect configuration migration|Connect configuration migration guide]] says connected accounts cannot manage refunds or disputes for indirect charges regardless of connected-account settings. The November Express Dashboard Payments guide describes separately enabled actions in the payments list for destination charges with `on_behalf_of`. The captures leave the overlap unresolved. The baseline charge debit and liability guidance above remains a separate question from these interface permissions.

The capture separately labels the component as a preview demo that behaves differently from live usage with real connected accounts. Its production example of no user authentication is explicitly for Custom accounts without Stripe Dashboard access. The feature matrix documents permissions in the Express payments list. It supplies no evidence that a refund or dispute action succeeded or that the platform or connected account assumes liability because of those permissions.

See [[source-stripe-connect-accounts-v2-connected-account-configuration#Dashboard and KYC|connected account Dashboard configuration]] and [[source-stripe-connect-express-dashboard#Related Pages|Express Dashboard routes]].

## Related Pages

- [[stripe]] and [[stripe-connect-transfers#Related routes]] — provider and Connect transfer routing.
- [[source-stripe-payment-method-connect-support#Activation and descriptors]] — payment method activation and descriptors.
- [[source-stripe-connect-account-balances]] — separate balance, external debit and reserve guide.

- [[raw/stripe-connect-destination-charges-2026-11-07]] — Exact destination-charge integration option chooser.

- [[raw/stripe-connect-end-to-end-marketplace-2026-11-07]] — Exact November Marketplace integration option chooser.

## Raw Sources

- [[raw/stripe-connect-configuration-migration-guide-2026-11-07|Connect supported configuration migration, captured 2026-11-07]]
- [[raw/stripe-connect-connect-cross-border-payouts-2026-11-07|Connect cross-border payouts, captured 2026-11-07]]
- [[raw/stripe-connect-direct-charges-multiple-accounts-2026-11-07|Share PaymentMethods across accounts for direct charges, captured 2026-11-07]]
- [[raw/stripe-connect-express-dashboard-payments-2026-11-07|View payments in the Express Dashboard]]
- [[raw/stripe-connect-charges-2026-11-07|Connect charge types, 2026-11-07]]
- [[raw/stripe-connect-statement-descriptors-2026-11-07|November 7, 2026 Connect statement descriptor guide]]
