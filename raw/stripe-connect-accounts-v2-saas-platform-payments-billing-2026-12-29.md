<!-- Source URL: https://docs.stripe.com/connect/accounts-v2/saas-platform-payments-billing -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Compare SaaS platform configurations for Accounts v1 and Accounts v2

Learn how a SaaS platform charges its connected accounts with Stripe Billing using Accounts v2.

SaaS (Software as a Service) platforms using *Connect* (Connect is Stripe's solution for multi-party businesses, such as marketplace or software platforms, to route payments between sellers, customers, and other recipients) often charge subscription fees for providing their platform services. We recommend using Accounts v2 for all new platforms to take advantage of new features, such as the ability for a single connected account to pay for a subscription (as a `Customer`) and operate on the platform (as an `Account`). If you’re already familiar with Accounts v1, this document will help you get started with Accounts v2 by outlining the differences.

## The Accounts v2 API

In API v2, `Account` objects can have multiple configurations. Each configuration represents a different type of business relationship and enables different Stripe products. By assigning multiple configurations to an `Account`, a SaaS platform can enable both Connect and Billing for it without also having to create a `Customer`.

The Accounts v2 API provides:

- **Unified representation:** A single `Account` object can represent multiple relationships between connected accounts and your platform.
- **Flexible configurations:** Enable or change Stripe products and capabilities by changing the configurations assigned to an `Account`.
- **Centralized identity data:** The `Account` object stores all of a connected account’s identity data. When you add a configuration to an existing `Account`, you don’t have to collect requirements that they already provided.

When looking at Stripe documentation, be aware of the structural differences between an `Account` in API v2 and an `Account` in API v1. For example:

- In Accounts v2, some properties are part of an `Account`’s `configuration` or `identity` properties.
- `Accounts` in API v2 associate functionality such as `card_payments` and `stripe_balance.stripe_transfers` with a configuration type.
- In API v2, each requirement has its own `status` properties. In API v1, an `Account` includes arrays for each requirement status, and requirements appear in one or more of those arrays, according to their status.

The following table illustrates how some Accounts v1 properties map to Accounts v2 properties.

| Accounts v1 property | Accounts v2 property |
| --- | --- |
| [business_profile.url](https://docs.stripe.com/api/accounts/object.md#account_object-business_profile-url) | [defaults.profile.business_url](https://docs.stripe.com/api/v2/core/accounts/object.md#v2_account_object-defaults-profile-business_url) |
| [business_profile.support_url](https://docs.stripe.com/api/accounts/object.md#account_object-business_profile-support_url) | [configuration.merchant.support.url](https://docs.stripe.com/api/v2/core/accounts/object.md#v2_account_object-configuration-merchant-support-url) |
| [business_profile.product_description](https://docs.stripe.com/api/accounts/object.md#account_object-business_profile-product_description) | [defaults.profile.product_description](https://docs.stripe.com/api/v2/core/accounts/object.md#v2_account_object-defaults-profile-product_description) |
| Each requirement appears in one or more arrays, according to its status. - [requirements.currently_due](https://docs.stripe.com/api/accounts/object.md#account_object-requirements-currently_due) - [requirements.eventually_due](https://docs.stripe.com/api/accounts/object.md#account_object-requirements-eventually_due) - [requirements.past_due](https://docs.stripe.com/api/accounts/object.md#account_object-requirements-past_due) | All requirements are in a single array. To check a requirement’s status, look at its `minimum_deadline.status`. - Individual requirement status: [requirements.entries.minimum_deadline.status](https://docs.stripe.com/api/v2/core/accounts/object.md#v2_account_object-requirements-entries-minimum_deadline-status) - Earliest due status: [requirements.summary.minimum_deadline.status](https://docs.stripe.com/api/v2/core/accounts/object.md##v2_account_object-requirements-summary-minimum_deadline-status) |

To compare the required verification information between Accounts v1 and v2 for a specific configuration, use the [Required verification information](https://docs.stripe.com/connect/required-verification-information.md?selectedTab=account-setup-B&accountSetupKeys=account-setup-A%2Caccount-setup-B&account-setup-A%5BapiVersion%5D=v1&account-setup-A%5BplatformCountry%5D=US&account-setup-A%5BaccountCountry%5D=US&account-setup-A%5BdashboardType%5D=none&account-setup-A%5BtosType%5D=full&account-setup-A%5BlegalEntityType%5D=individual&account-setup-A%5BbusinessStructure%5D=undefined&account-setup-A%5Bcapabilities%5D=card_payments%2Ctransfers&account-setup-A%5BorrProgram%5D=undefined&account-setup-B%5BapiVersion%5D=v2&account-setup-B%5BplatformCountry%5D=US&account-setup-B%5BaccountCountry%5D=US&account-setup-B%5BdashboardType%5D=none&account-setup-B%5BtosType%5D=full&account-setup-B%5BlegalEntityType%5D=individual&account-setup-B%5BbusinessStructure%5D=undefined&account-setup-B%5Bcapabilities%5D=card_payments%2Ctransfers&account-setup-B%5BorrProgram%5D=undefined) page, which lets you compare requirements side by side.

## Use Connect and Billing in API v1 with Accounts and Customers 

In API v1, `Account` objects support only Connect features. To charge a connected account using a subscription, a platform must create a `Customer` object representing the same connected account. Accounts v1 and Customers v1 have no explicit relationship, so the platform must manage those objects separately and maintain a map of `Account` IDs to `Customer` IDs.



#### SaaS platform relationships with Accounts and Customers in API v1

Relationship of a SaaS platform with pairs of Accounts and Customers in API v1 (See full diagram at https://docs.stripe.com/connect/accounts-v2/saas-platform-payments-billing)

```text
[platform] -- Create payments --> [account]
[platform] -- Bill by subscription --> [customer]
```

## Use Connect and Billing in API v2 with Accounts 

With Accounts v2, a connected account that collects payments and pays you a subscription fee doesn’t require both an `Account` object and a `Customer` object. Instead, you represent it by assigning the applicable configurations to the `Account`.

To enable a connected account to collect payments from customers, assign the Merchant configuration to the corresponding `Account`.

#### Platform and Account with Merchant configuration

An Accounts v2 platform integration with accounts that have the Merchant configuration (See full diagram at https://docs.stripe.com/connect/accounts-v2/saas-platform-payments-billing)

```text
[Shopper] -- Direct payment --> [Payment]
[Payment] -- Application fees --> [platform]
[Payment] -- Payment less fees --> [Account (Merchant)]
```

To enable the platform to collect payments, including subscription payments, from the connected account, add the Customer configuration to the `Account`.

#### Platform and Account with Merchant and Customer configurations

An Accounts v2 platform integration with accounts that have the Merchant and Customer configurations (See full diagram at https://docs.stripe.com/connect/accounts-v2/saas-platform-payments-billing)

```text
[Shopper] -- Direct payment --> [Payment]
[Payment] -- Application fees --> [platform]
[Payment] -- Payment less fees --> [Account (Merchant + Customer)]
[Account (Merchant + Customer)] -- Payment --> [Subscription]
[Subscription] -- Payment --> [platform]
```

> You can collect application fees from an `Account` with the Merchant configuration. Assigning the Customer configuration to it doesn’t affect that ability.

## Accounts API v2 limitations

You must use Accounts v1 in the following cases:

- Using [OAuth to authenticate connected accounts](https://docs.stripe.com/connect/oauth-standard-accounts.md)
- Signing connected accounts to a [recipient service agreement](https://docs.stripe.com/connect/service-agreement-types.md#recipient)
- To request or manage the following capabilities:
  - `treasury`
  - `card_issuing_*`
  - [deprecated capabilities](https://docs.stripe.com/connect/account-capabilities.md?accounts-namespace=v2#deprecated-capabilities) such as `legacy_payments`
  - deprecated payment methods
  - certain payment methods in public or private preview

New Connect integrations might need to [enable Accounts v1 support](https://docs.stripe.com/connect/accounts-v2/account-creation.md) before they can use the Accounts v1 API.

> #### Cross-border payouts
> 
> To transfer funds to connected accounts in other countries, use [Connect cross-border payouts](https://docs.stripe.com/connect/connect-cross-border-payouts.md). To pay recipients that aren’t connected accounts, or that are in countries that don’t support Connect cross-border payouts, use [Global Payouts](https://docs.stripe.com/global-payouts.md). For a comparison, see [Global Payouts and Connect cross-border payouts](https://docs.stripe.com/connect/cross-border-payouts-to-recipients/compare-global-payouts.md).
