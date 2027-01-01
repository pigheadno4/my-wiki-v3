<!-- Source URL: https://docs.stripe.com/connect/configuration-migration-guide -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Migrate to a supported Connect configuration

Learn how to migrate your Connect integration to a supported configuration.

When you create indirect charges ([destination charges](https://docs.stripe.com/connect/destination-charges.md) or [separate charges and transfers](https://docs.stripe.com/connect/separate-charges-and-transfers.md)), the following are always true, regardless of your connected account settings:

- Your platform is responsible for negative balances.
- Your connected accounts can’t manage refunds or disputes, except on destination charges with `on_behalf_of` when you enable refund and dispute management in the [Express Dashboard](https://docs.stripe.com/connect/express-dashboard/payments.md) or [embedded components](https://docs.stripe.com/connect/supported-embedded-components/payments.md#disputes-and-refunds-for-destination-charges).
- Stripe collects its fees directly from the platform.
- If you also use direct charges, their behavior is still controlled by your connected account settings. This can require you to maintain two different monetization flows.

If you use indirect charges, Stripe recommends that you assign responsibility for Stripe fees and negative balances [to your platform](https://docs.stripe.com/connect/integration-recommendations.md#configurations-for-destination-charges-or-separate-charges-and-transfers). Otherwise, the actual behavior can conflict with your settings. This recommendation applies regardless of whether you use the [on_behalf_of](https://docs.stripe.com/connect/charges.md#on_behalf_of) parameter or not.

If your existing integration violates this recommendation, we recommend that you either:

- [Change your payments to direct charges](https://docs.stripe.com/connect/configuration-migration-guide.md#change-charge-type). Doing so makes your connected accounts the merchant of record and allows them to handle their own refunds and disputes.
- [Change responsibility for negative balances and paying Stripe fees to your platform](https://docs.stripe.com/connect/configuration-migration-guide.md#change-connected-account-config). In this case, your connected accounts can no longer use the full Stripe Dashboard.

## Change the charge type to direct charges 

Change your charge type to [direct charges](https://docs.stripe.com/connect/direct-charges.md) if:

- Your Connect integration currently uses indirect charges ([destination charges](https://docs.stripe.com/connect/destination-charges.md) or [separate charges and transfers](https://docs.stripe.com/connect/separate-charges-and-transfers.md))
- You want to keep using the same connected account configuration where:
  - Stripe owns negative balance liabilities
  - Your connected accounts pay payment processing fees

Changing your charge type affects several aspects of your workflow, including data availability, revenue reporting, and how you handle refunds and chargebacks.

### API changes

These examples show the different approaches for [creating a PaymentIntent](https://docs.stripe.com/api/payment_intents/create.md) when you use direct charges instead of indirect charges.

### Webhooks

| **Indirect charges** | **Direct charges** |
| --- | --- |
| These charge types are associated with the platform, and you can listen for [charge-related events](https://docs.stripe.com/connect/webhooks.md) from your platform account. Additionally, consider listening for payout and transfer events, which can affect your connected accounts. | Direct charges are associated with the connected account, and you can listen for [charge-related events](https://docs.stripe.com/connect/webhooks.md) from connected accounts. |

### Data availability and migration

| **Indirect charges** | **Direct charges** |
| --- | --- |
| Stripe saves all customer, transaction, and payment method information at the platform level. Your platform can’t immediately access saved information from connected accounts, or the other way around. | Stripe saves all customer, transaction, and payment method information at the connected account level. |

#### Migrate payment methods from the platform to connected accounts

Use the [Payment Methods API](https://docs.stripe.com/api/payment_methods.md) to clone the relevant PaymentMethods saved on your platform account to each desired connected account. See how to [share payment methods](https://docs.stripe.com/connect/direct-charges-multiple-accounts.md#clone-and-create-direct-charges) across multiple accounts for direct charges.

### Merchant of record

Because the charge type you use determines the merchant of record, make sure the charge type you use aligns with your business model. Correctly designate the merchant of record to avoid fines for your platform.

| **Indirect charges** | **Direct charges** |
| --- | --- |
| The platform is the *merchant of record* (The legal entity responsible for facilitating the sale of products to a customer that handles any applicable regulations and liabilities, including sales taxes. In a Connect integration, it can be the platform or a connected account) by default. You can set the connected account as the merchant of record using the [on_behalf_of](https://docs.stripe.com/connect/charges.md#on_behalf_of) parameter. | The connected account must be the *merchant of record* (The legal entity responsible for facilitating the sale of products to a customer that handles any applicable regulations and liabilities, including sales taxes. In a Connect integration, it can be the platform or a connected account). |

### Revenue reporting

| **Indirect charges** | **Direct charges** |
| --- | --- |
| You see a unified view of revenue in your Dashboard, which includes all transaction amounts, fees, and refunds. | Revenue is recorded directly to the connected account, and you don’t have a direct view into the revenue or processing fees generated from those charges. |

### Refunds and chargebacks

| **Indirect charges** | **Direct charges** |
| --- | --- |
| You’re liable for [refunds](https://docs.stripe.com/connect/charges.md#refund-creation) and [chargebacks](https://docs.stripe.com/connect/charges.md#disputes-and-chargebacks). | The connected account handles [refunds](https://docs.stripe.com/connect/charges.md#refund-creation) and [chargebacks](https://docs.stripe.com/connect/charges.md#disputes-and-chargebacks) directly. You monitor the performance of each connected account separately. |

## Change your connected account configuration 

Change your connected account configuration if:

- Your Connect integration uses indirect charges ([destination charges](https://docs.stripe.com/connect/destination-charges.md) or [separate charges and transfers](https://docs.stripe.com/connect/separate-charges-and-transfers.md)) and you want to keep using this charge type
- Stripe owns negative balance liabilities
- Your connected accounts pay payment processing fees

Instead of the standard Stripe Dashboard, migrate to using an [Embedded](https://docs.stripe.com/connect/get-started-connect-embedded-components.md) or [Express](https://docs.stripe.com/connect/express-dashboard.md) Dashboard.

Stripe doesn’t support directly changing the type of an existing connected account. Instead, you need to create new connected accounts with the desired account configuration and re-onboard your users.

### Prerequisites

- **Use controller properties**: If you use [legacy account types](https://docs.stripe.com/connect/accounts.md) (Standard, Express, or Custom), we recommend that you [migrate your accounts to use controller properties](https://docs.stripe.com/connect/migrate-to-controller-properties.md) instead of using account types.
- **Potential legal or TOS updates**: Confirm with your legal team that you can update your platform terms of service with the ability to manage and control connected accounts. You might already have provisions laid out in your terms of service. The Stripe terms of service account for changes in management and control of the connected account by Connect platforms. Depending on the configuration of the connected account, you might also need to include the [Stripe connected account agreement](https://docs.stripe.com/connect/updating-service-agreements.md) in your platform terms of service.
- **Communicate with connected accounts about the migration**: Prepare to send a message to your users about the updates to their migration. Include the following information in your message:
  - Any updates to the terms of service
  - Reasons why the user is onboarding to a new account
  - Any updates or changes to user experience
  - How the user can reach out to your support team with questions
- **Prepare your support and ops teams**: We recommend documenting all the changes that users might experience on their new accounts, and any changes to pricing, risk management, and account management. Prepare an answer sheet your support team can use to help users who have questions. If your users still have access to Stripe support after the migration, coordinate with your Stripe account team to build support for handling exceptions and to create a library of FAQs.
- **Ensure feature parity for standard accounts migrating to Express or Custom**: If you have standard accounts who use their Stripe Dashboard regularly, let them know that they won’t be able to access their Dashboard, and that they still have access to any functionality they expect to retain through either an Express Dashboard or your platform UI using embedded components.

### Create new connected accounts

1. Create a [connected account](https://docs.stripe.com/api/v2/core/accounts/create.md) with the new account configuration and store the existing Account ID in its [metadata property](https://docs.stripe.com/api/v2/core/accounts/create.md#v2_create_accounts-metadata) (for example, `metadata.migrated_from_account_id`). That records the association between the `Account` objects, but doesn’t automatically copy any data. Copying customers and payment methods is a separate migration step.
2. (Optional) Use [networked onboarding](https://docs.stripe.com/connect/networked-onboarding.md) for your connected accounts, which allows connected account owners to reuse certain information, such as their legal company name or business details. Alternatively, [prefill account information](https://docs.stripe.com/connect/hosted-onboarding.md#create-account) from the old account to expedite the process for connected accounts. Hosted or embedded onboarding skips prefilled fields, and the connected account must confirm their information and re-accept the Connect Terms of Service before completing onboarding.
3. Invite your connected accounts to complete onboarding.

### Batch the migration into phases

We recommend batching the migration for existing users into phases, depending on your platform’s specific use cases. Start the migration with a small group of users to make sure that the integration works and that you can work with these users and collect feedback during the process.

Platforms can have Standard, Express, and Custom connected accounts at the same time. We recommend onboarding new accounts using the new connected account configuration and migrating existing accounts in parallel.
