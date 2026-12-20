---
title: "November 2026 Accounts v2 connected account configuration"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/accounts-v2/connected-account-configuration"
raw_files:
  - "stripe-connect-risk-management-connected-accounts-with-managed-risk-2026-11-07.md"
  - "stripe-connect-direct-charges-fee-payer-behavior-2026-11-07.md"
  - "stripe-connect-marketplace-tasks-create-2026-11-07.md"
  - "stripe-connect-accounts-v2-connected-account-configuration-2026-11-07.md"
tags: [stripe, connect, accounts-v2, kyc, fees]
---

## November 2026 Accounts v2 connected account configuration

The November 7, 2026 Connect guide configures fees, losses, Dashboard access and KYC for connected Accounts v2. It says to define `defaults.responsibilities` when adding Merchant configuration and says those values cannot be updated afterward (raw lines 9–28).

### Fees and losses

For direct charges, `fees_collector=application` means the platform collects application fees and Stripe collects processing fees from the platform. `fees_collector=stripe` means Stripe collects payment fees directly from the connected account. Stripe collects fees from the platform for destination or separate charges. `losses_collector=application` assigns the connected-account negative balance and risk to the platform. `losses_collector=stripe` assigns the connected-account deficit to Stripe while the platform remains liable for its own account. Application loss collection requires application fee collection. Setting both to `application` is a recommendation for destination charges (lines 19–31).

If using application fees to monetize direct charges, set the amount to the platform fee alone for `fees_collector=stripe`, with Stripe deducting its own fee separately. For `fees_collector=application`, include both the platform and Stripe processing fees. The dated guide cautions that a mismatch between the fee calculation and pricing model or fee collector can overcharge or undercharge the connected account (lines 33–47). Its pricing caution does not establish a way to mutate existing responsibilities.

- [[raw/stripe-connect-direct-charge-buy-rate-reporting-overview-2026-11-07]] — Exact November Connect direct-charge buy-rate reporting overview.

- [[source-stripe-connect-accounts-v2-connected-account-configuration#November 2026 Connect direct charge fee payer behavior]] — Dated Connect direct-charge fee billing and responsibility.

- [[raw/stripe-connect-marketplace-2026-11-07]] — Exact November Connect platform-MoR Marketplace overview.

- [[source-stripe-connect-risk-management-managed-risk#November 2026 Connect Managed Risk]] — Connect Managed Risk options, eligibility, implementation and losses.

- [[source-stripe-api-v2-core-accounts#November 2026 Connect SaaS platform payment and billing paths]] — SaaS platform payment configuration, pricing, costs and billing paths.

- [[source-stripe-connect-saas-tasks-app-fees#November 2026 Connect SaaS application fees]] — Connect SaaS application fees, fee-payer context and network cost reporting.

#### November 2026 Connect direct charge fee payer behavior

The [November 7, 2026 direct-charge guide](https://docs.stripe.com/connect/direct-charges-fee-payer-behavior) reads fee responsibility from `defaults.responsibilities.fees_collector` in Accounts v2 with `include=defaults`, or `controller.fees.payer` in Accounts v1. Platform-account activity is billed to the platform, including destination charges with or without `on_behalf_of`. See [[source-stripe-connect-charges#Direct and indirect charges]] for charge-type scope (fee guide lines 9–19).

The guide says fee payer can only be specified at Account creation. The separate Accounts v2 configuration guide above says to define responsibilities when adding Merchant configuration and that those values cannot be changed afterward. These are the captures' respective scopes. The direct-charge guide puts legacy Standard in the connected-account payer branch and assigns `application_custom` and `application_express` to the corresponding legacy account types. The latter two are assigned by legacy type and cannot be set explicitly. Stripe recommends destination charges for them (fee guide lines 37–75 and configuration guide lines 9–17).

For direct disputes, Stripe first attempts to debit the disputed amount from the connected balance. If that fails, ultimate responsibility follows the losses setting. The dispute fee follows a separate matrix: `application` bills the platform, while the direct account payer and the listed legacy values bill the connected account. The `application_unified_accounts_beta` rows in v1 and v2 also bill the connected account for dispute fees and route payer changes to Stripe Support. The product matrix separately lists legacy Custom/Express payment processing as connected-account billed, Invoicing and Subscriptions as platform billed, and Radar and 3D Secure as varying. See the full matrix for the other categories (fee guide lines 77–120).

- [[source-stripe-connect-disputes#November 2026 direct charge refunds and disputes for Connect SaaS]] — Connect SaaS direct-charge refunds, disputes and fee liability.

#### November 2026 Connect account creation with Managed Risk

The November 7, 2026 Managed Risk creation guide says to set Accounts v2 `defaults.responsibilities.losses_collector=stripe` so Stripe manages credit and fraud risk and bears unrecoverable negative balances on connected accounts. It recommends this configuration for SaaS platforms and for other platforms that want Stripe to manage risk and can use direct charges. The full Stripe Dashboard CLI example uses a US identity, Stripe as both fee and loss collector, and requests Merchant card payments. For a restricted key used in live mode, the guide says to grant `v2_account_storer_write`. [Managed Risk creation raw lines 5–25.](../../raw/stripe-connect-risk-management-connected-accounts-with-managed-risk-2026-11-07.md#L5-L25)

If an Account Create request errored because it assigned platform loss responsibility, the guide directs the platform to retry Create with Stripe as losses collector. Its migration guidance uses Dashboard, responsibilities and configurations in v2 in place of v1 `type`, using `dashboard=express` or `dashboard=none` for the referenced legacy Express or Custom cases and checking fee-collector guidance separately. The remedy is scoped to the creation request. [Managed Risk creation raw lines 27–34.](../../raw/stripe-connect-risk-management-connected-accounts-with-managed-risk-2026-11-07.md#L27-L34)

> [!warning] Express preview and Create error table
> The guide labels Express Dashboard with Managed Risk as public preview. Its CLI fixture uses `2026-10-28.preview`, `dashboard=express` and `stripe` for both fees and losses. The separate November [[source-stripe-api-v2-core-accounts-create#Platform and token conditions|Accounts v2 Create reference]] lists `account_controller_express_dash_without_application_losses_or_fees` and says Express requires both fields to be `application`. See the separately dated [[source-stripe-api-v2-core-accounts-create#June 2026 preview Express Accounts v2 pricing and loss responsibility|June 2026 Express preview notes]]. The November captures leave request compatibility and access to the public preview unresolved and supply no creation outcome for the Managed Risk fixture. [Managed Risk creation raw lines 36–49](../../raw/stripe-connect-risk-management-connected-accounts-with-managed-risk-2026-11-07.md#L36-L49) and [Accounts v2 Create raw lines 235–245.](../../raw/stripe-api-v2-core-accounts-create-2026-11-07.md#L235-L245)

Use Stripe-hosted or embedded onboarding in the described setup. With neither the full Stripe Dashboard nor Express Dashboard, the guide calls for embedded Notification Banner and Account Management. See [[source-stripe-connect-embedded-risk#November 2026 Connect embedded Managed Risk|embedded Managed Risk]] for the separate components workflow. If the platform instead chooses `losses_collector=application`, the capture says it assumes the associated credit and fraud risk and unrecoverable losses and completes the Dashboard acknowledgment and any applicable verification. [Managed Risk creation raw lines 51–61.](../../raw/stripe-connect-risk-management-connected-accounts-with-managed-risk-2026-11-07.md#L51-L61)

### Dashboard and KYC

Set `dashboard` when its existing value is null and the integration adds Merchant or requests Recipient `stripe_transfers`. Choose `express`, `full`, or `none`. Connect embedded components are possible with any setting. Use the [[source-stripe-api-v2-core-accounts-create#Platform and token conditions|Create endpoint conditions]] and its separately dated [[source-stripe-api-v2-core-accounts-create#June 2026 preview Express Accounts v2 pricing and loss responsibility|Express preview note]] for exact Express combinations (lines 49–59).

The platform collects KYC requirements only when `losses_collector=application` and `dashboard=none`. Read the derived `defaults.responsibilities.requirements_collector` for the actual assignment. It is calculated by Stripe and cannot be set directly (lines 61–76).

| Accounts v1 controller property | Accounts v2 counterpart |
| --- | --- |
| `controller.fees.payer` | `defaults.responsibilities.fees_collector` |
| `controller.losses.payments` | `defaults.responsibilities.losses_collector` |
| `controller.requirement_collection` | `defaults.responsibilities.requirements_collector` |
| `controller.stripe_dashboard.type` | `dashboard` |

This is the guide's correspondence (lines 67–76), with no specific v2 API request version or complete configuration matrix supplied.

- [[source-stripe-connect-customize-express-dashboard#November 2026 Express Dashboard customization]] — Dated Express Dashboard customization and enabled feature scope.

- [[source-stripe-connect-dashboard-change-connected-account-owner#November 2026 Connect Dashboard account owner change]] — Dated connected-account ownership transfer paths.

- [[source-stripe-connect-dashboard-managing-individual-accounts#November 2026 Connect Dashboard individual account management]] — Dated individual account management, identity review and Dashboard operations.

- [[source-stripe-connect-express-dashboard#November 2026 Express Dashboard]] — Dated Express Dashboard scope and connected account tools.

- [[source-stripe-connect-charges#November 2026 Express Dashboard payment visibility]] — Dated Express Dashboard charge-type visibility and feature-gated refund and dispute actions.

- [[source-stripe-connect-how-connect-works#November 2026 how Connect works]] — Dated Connect platform, charge, integration and account responsibility overview.

- [[source-stripe-connect-integrate-express-dashboard#November 2026 Connect Express Dashboard Login Links]] — Dated Express Dashboard Login Links integration, private redirect and sign-in.

- [[source-stripe-connect-interactive-platform-guide#November 2026 Connect interactive platform guide]] — Dated platform guide options, Managed Risk scope and Express preview.

- [[source-stripe-connect-accounts-v2-connected-account-configuration#November 2026 marketplace connected account creation and prefill]] — Dated Marketplace Accounts v2 creation, prefill and identity example.

- [[raw/stripe-connect-saas-tasks-dashboard-2026-11-07]] — Connect SaaS Dashboard setup task and dated interface navigation.

- [[raw/stripe-connect-stripe-dashboard-2026-11-07]] — Connected-account Stripe Dashboard surface selector.

### November 2026 marketplace connected account creation and prefill

The November Connect marketplace task creates Accounts v2 connected accounts for sellers and service providers. In its usual indirect-charge flow the platform is the merchant of record, handles refunds and disputes, and collects application fees.

Assign Recipient with `stripe_balance.stripe_transfers` for indirect charges so the connected Stripe balance can receive transfers. When Recipient and that capability are the only configuration and capability, the guide requires `dashboard=none` or `express` and both `defaults.responsibilities.fees_collector` and `losses_collector` set to `application`. The guide requires adding Merchant for direct charges or indirect charges that designate the connected account as merchant of record via `on_behalf_of`.

The v2 Create fixture uses `2026-10-28.preview`, a US identity, Express, application fee and loss collectors, and a request for Recipient transfers. Its `include` names Recipient, identity and requirements. The guide says the platform reviews and acknowledges loss responsibility in the Dashboard. It describes an Account ID and pending state after a successful request. The fixture supplies no returned object or evidence of active capabilities.

Prefill available Account information first. The separate Person example uses `POST /v1/accounts/{ACCOUNT_ID}/persons` with `relationship.representative=true`. The guide says Connect Onboarding skips asking for prefilled fields and asks the account holder to confirm them before accepting the Connect agreement. The examples leave general cross-version compatibility and completed onboarding unverified.

See [[source-stripe-api-v2-core-accounts-create#Create a configured Account|configured Account Create]], [[source-stripe-api-persons-create#Identity and representative details|person and representative details]], and [[source-stripe-connect-marketplace-tasks-accept-payment-destination-charges#November 2026 Marketplace destination charges|the destination-charge task]].

## Related Pages

- [[stripe]] and [[stripe-accounts-v2#Accounts and configurations]] — provider and configuration model.
- [[stripe-accounts-v2#Requirements and events]] — KYC requirement routing.
- [[source-stripe-api-v2-core-accounts-create#Related Pages]] — Create API and related operation authorities.

## Raw Sources

- [[raw/stripe-connect-direct-charges-fee-payer-behavior-2026-11-07|Connect direct-charge fee payer behavior, captured 2026-11-07]]
- [[raw/stripe-connect-marketplace-tasks-create-2026-11-07|Create and prefill a marketplace connected account]]
- [[raw/stripe-connect-accounts-v2-connected-account-configuration-2026-11-07|Accounts v2 connected account configuration, 2026-11-07]]
- [[raw/stripe-connect-risk-management-connected-accounts-with-managed-risk-2026-11-07|Connect connected-account creation with Managed Risk captured 2026-11-07]]
