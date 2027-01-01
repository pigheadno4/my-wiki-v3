---
title: "November 2026 Accounts v2 connected account configuration"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/accounts-v2/connected-account-configuration"
raw_files:
  - "stripe-connect-risk-management-connected-accounts-with-managed-risk-2026-12-29.md"
  - "stripe-connect-marketplace-tasks-create-2026-12-29.md"
  - "stripe-connect-direct-charges-fee-payer-behavior-2026-12-29.md"
  - "stripe-connect-accounts-v2-connected-account-configuration-2026-12-29.md"
  - "stripe-connect-risk-management-connected-accounts-with-managed-risk-2026-11-07.md"
  - "stripe-connect-direct-charges-fee-payer-behavior-2026-11-07.md"
  - "stripe-connect-marketplace-tasks-create-2026-11-07.md"
  - "stripe-connect-accounts-v2-connected-account-configuration-2026-11-07.md"
tags: [stripe, connect, accounts-v2, kyc, fees]
---

## December 29, 2026 · Create connected accounts with Managed Risk

Connect platforms creating Accounts v2 connected accounts with Managed Risk set `defaults.responsibilities.losses_collector=stripe`. Stripe manages credit and fraud risk and bears unrecoverable connected-account negative balances. The December guide directs SaaS platforms to use Managed Risk and describes platform loss liability for marketplaces using destination charges or separate charges and transfers.

- For live-mode creation with a restricted API key and the `merchant` configuration, grant `v2_account_merchant_write`, which includes `v2_account_write`. The full Dashboard example uses `2026-12-16.preview`, sets both collectors to `stripe` and requests Merchant card payments. It supplies no creation result (lines 13–43).
- If creation failed because the request assigned negative balances to the platform, set `losses_collector=stripe` and retry creation. For new integrations use Accounts v2. Replace v1 `type` with Dashboard access, responsibilities and configurations. Map legacy Express to `dashboard=express` and Custom to `dashboard=none`. Check fee collection separately (lines 45–52).
- Review Managed Risk requirements before updating. Use Stripe-hosted or embedded onboarding. Without full or Express Dashboard access, add embedded Notification Banner and Account Management (lines 54–58).
- A marketplace using destination charges or separate charges and transfers can choose `losses_collector=application` and take on both credit and fraud risk and unrecoverable connected-account losses. Review and update the business model and loss-liability settings in Platform profile (lines 60–66).

November 7, 2026 specified `v2_account_storer_write` for restricted live-mode keys (line 15). December 29, 2026 specifies `v2_account_merchant_write`, including `v2_account_write`, for Merchant creation (line 15). November described experienced platforms choosing risk and loss liability and directed them to complete acknowledgment and applicable verification (lines 57–61). December describes the `application` option for marketplaces using destination charges or separate charges and transfers, directs them to review and update Platform profile settings and tells SaaS platforms to use Managed Risk (lines 60–66). The edit does not establish that acknowledgment or verification was abolished. November’s full Dashboard CLI sample had no explicit version and its separate Express public-preview example used `2026-10-28.preview` (lines 13–25 and 36–49). December’s full Dashboard curl sample uses `2026-12-16.preview` and the Express preview block is absent (lines 13–43 and 52–54). The omission does not resolve the historical Express compatibility question or establish general availability or a required version. The Managed Risk loss setting, creation retry and onboarding instructions remain (November lines 9, 27–34 and 51–55, December lines 9, 45–52 and 54–58).

Evidence — [[raw/stripe-connect-risk-management-connected-accounts-with-managed-risk-2026-12-29|Create connected accounts with Managed Risk, December 29]] · Lines 7–9 cover Managed Risk and recommended platforms. Code sample, lines 11–52, covers permissions, the Accounts v2 request and creation retry. Additional requirements for Managed Risk, lines 54–58. If your platform plans to assume loss liability, lines 60–66.

## December 29, 2026 · Create and prefill the connected account

A marketplace creating an Accounts v2 connected account with `configuration.recipient` must supply `contact_email` regardless of the capabilities requested. Omitting it causes a validation error.

- Set up the Stripe marketplace account first and create a connected account for each seller or service provider. Indirect charges require Recipient `stripe_balance.stripe_transfers`. With only that configuration and capability, use `dashboard=none` or `express` and set both `defaults.responsibilities.fees_collector` and `defaults.responsibilities.losses_collector` to `application`. Other combinations require additional configurations. Add Merchant for direct charges or indirect charges using `on_behalf_of` to make the connected account merchant of record.
- With both collectors set to `application`, the marketplace pays Stripe fees, bears connected-account negative balances and manages credit and fraud risk. It must review and acknowledge its responsibilities in the Dashboard.
- Successful creation returns an Account ID and leaves the account pending. Prefill known Account information and create a Person for the person opening the account with `relationship.representative=true`. The example uses the v1 Persons endpoint. Connect Onboarding asks the account holder to confirm prefilled information before accepting the service agreement. Use test data when testing.

November 7, 2026 included `contact_email` in the Accounts v2 example without stating a Recipient-wide requirement (lines 28–39 and 44–48). December 29, 2026 explicitly requires it whenever creation includes `configuration.recipient`, regardless of requested capabilities, and documents validation failure on omission (lines 28–41 and 46–50). The sample header changed from `2026-10-28.preview` to `2026-12-16.preview` (November line 46, December line 48). Neither edit establishes when validation began or that the newer preview is mandatory. The transfer capability, Dashboard and collector restrictions, Merchant conditions and pending creation state remain unchanged (November lines 32–39 and 86, December lines 32–41 and 88).

Evidence — [[raw/stripe-connect-marketplace-tasks-create-2026-12-29|Create and prefill the connected account, December 29]] · Before you begin, lines 13–15. Create a connected account and Assign account configurations, lines 17–41. Code sample and response, lines 43–88. Prefill account information, lines 90–106.

## December 29, 2026 · Fee behavior on connected accounts

Stripe’s direct-charge fee guide documents explicit selection of `application_custom` or `application_express` at Accounts v2 creation with platform loss responsibility and the matching Dashboard setting. Accounts v1 prohibits explicit selection of either value, and the December Accounts v2 configuration chapter leaves compatibility of the documented v2 combinations unresolved.

- Inspect `defaults.responsibilities.fees_collector` with `include=defaults` in Accounts v2 or `controller.fees.payer` in Accounts v1. The fee guide limits payer selection to creation and rules out changing it on an already configured account. In v2, both legacy values require `defaults.responsibilities.losses_collector=application`. Use `dashboard=none` for `application_custom` and `dashboard=express` for `application_express`. Stripe recommends destination charges for both legacy settings (lines 9–21 and 63–78).

> [!warning] Contradiction
> The December 29, 2026 direct-charge fee guide documents both legacy collector values with `losses_collector=application` at Accounts v2 creation (lines 69–76). The December 29 Accounts v2 configuration chapter says `losses_collector=application` requires `fees_collector=application` (Set responsibilities, lines 17–29). The two instructions conflict. Their precedence and API acceptance of the legacy combinations remain unresolved.

- For direct charges monetized through application fees, include only the platform fee with v2 `stripe` or v1 `account`. With `application`, include the platform fee and Stripe processing fee. Review pricing to avoid overcharging or undercharging connected accounts. Platform-level activity always bills the platform, including destination charges with or without `on_behalf_of` (lines 15–37).
- Stripe first attempts to debit the disputed amount from the connected balance. If that fails, negative-balance responsibility governs. Dispute fees bill the platform for `application` and the connected account for v2 `stripe`, v1 `account` and both legacy values. Regardless of outcome, Stripe does not automatically return the application fee. The platform must issue any full or partial application fee refund from its own account (lines 82–95).
- Both legacy values bill the connected account for Stripe payment processing and the Stripe currency conversion fee, but bill the platform for instant currency conversion. Radar and 3D Secure vary (lines 99–120).

November 7, 2026 said neither legacy payer value could be set explicitly at creation (lines 37–39 and 65–73). December 29, 2026 restricts that prohibition to Accounts v1 and documents conditional selection at Accounts v2 creation, with no switch for configured accounts. The destination-charge recommendation remains (lines 19–21 and 63–78). The separate December 29 Accounts v2 configuration chapter’s requirement for matching `application` fee and loss collectors conflicts with those legacy options (Set responsibilities, lines 17–29). December adds explicit instructions for returning application fees on disputed charges and omits November’s `application_unified_accounts_beta` dispute-fee and Support rows (November lines 77–96, December lines 82–95). The omission does not establish a billing change or withdrawal of beta support. December adds instant currency conversion separately from the unchanged Stripe currency conversion fee (November lines 98–120, December lines 97–120).

Evidence — [[raw/stripe-connect-direct-charges-fee-payer-behavior-2026-12-29|Fee behavior on connected accounts, December 29]] · Lines 9–21 cover payer lookup and creation timing. Application fee behavior, lines 23–37. Payer options, lines 41–80. Dispute fees, lines 82–95. List of fee behaviors for payer values, lines 97–120.

Related — [[stripe]] · [[stripe-connect-accounts]]

## December 29, 2026 · Configure the behavior of connected accounts

Stripe rejects `defaults.responsibilities` or `dashboard` on a Customer-only Accounts v2 account with `unsupported_field_for_configs`. If the platform created that account to bill for its subscription, it must include both properties in the update that adds Merchant or requests Recipient `stripe_transfers`.

- Define responsibilities when adding Merchant. The values cannot be changed afterward. Setting `losses_collector=application` requires `fees_collector=application`. For destination charges, Stripe recommends both be `application`.
- Set `dashboard` if null when adding Merchant or requesting Recipient `stripe_transfers`. With `none`, the platform must provide all Stripe functionality. It collects KYC only when `dashboard=none` and `losses_collector=application`. Stripe calculates `defaults.responsibilities.requirements_collector`. Take on collection only if prepared to verify information and maintain compliance as requirements change.

November 7, 2026 already required immutable responsibilities when adding Merchant and a Dashboard setting if null when adding Merchant or requesting Recipient `stripe_transfers` (lines 17 and 51). December 29, 2026 retains both rules and explicitly documents the Customer-only error and the requirement to include both properties in the later update for a platform subscription account (lines 17–19 and 51). The fee and loss table was reformatted without changing the assignments (November lines 21–24, December lines 23–24).

Evidence — [[raw/stripe-connect-accounts-v2-connected-account-configuration-2026-12-29|Configure the behavior of connected accounts, December 29]] · Set responsibilities, lines 17–29. Application fee behavior, lines 35–47. Set Dashboard access and Collect Know Your Customer (KYC) requirements, lines 51–65. Accounts v1 controller property map, line 75.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-connect-risk-management-connected-accounts-with-managed-risk-2026-12-29|December 29, 2026 · Create connected accounts with Managed Risk]]

- [[raw/stripe-connect-marketplace-tasks-create-2026-12-29|December 29, 2026 · Create and prefill the connected account]]

- [[raw/stripe-connect-direct-charges-fee-payer-behavior-2026-12-29|December 29, 2026 · Fee behavior on connected accounts]]

- [[raw/stripe-connect-accounts-v2-connected-account-configuration-2026-12-29|December 29, 2026 · Configure the behavior of connected accounts]]

- [[raw/stripe-connect-direct-charges-fee-payer-behavior-2026-11-07|Connect direct-charge fee payer behavior, captured 2026-11-07]]
- [[raw/stripe-connect-marketplace-tasks-create-2026-11-07|Create and prefill a marketplace connected account]]
- [[raw/stripe-connect-accounts-v2-connected-account-configuration-2026-11-07|Accounts v2 connected account configuration, 2026-11-07]]
- [[raw/stripe-connect-risk-management-connected-accounts-with-managed-risk-2026-11-07|Connect connected-account creation with Managed Risk captured 2026-11-07]]
