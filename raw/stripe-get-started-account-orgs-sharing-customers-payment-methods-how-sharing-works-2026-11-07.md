<!-- Source URL: https://docs.stripe.com/get-started/account/orgs/sharing/customers-payment-methods/how-sharing-works -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# How customer and payment method sharing works

Learn how sharing groups sync customers and payment methods across accounts in an organization.

Organizations on Stripe can share customers and payment methods across multiple accounts. When you enable sharing, customers and supported payment methods are automatically accessible across all accounts in your sharing group, so you don’t need to collect payment details from your customers more than once across different parts of your business. This allows you to avoid:

- Recollecting payment methods or contact information multiple times from the same customer
- Introducing inconsistencies in a customer’s contact and payment details between accounts
- Maintaining and updating duplicate records

To start using sharing, see [Share customers and payment methods across accounts in an organization](https://docs.stripe.com/get-started/account/orgs/sharing/customers-payment-methods.md).

## Sharing groups

A sharing group is the set of accounts that share customers and payment methods with one another. An account can belong to only one sharing group.

When you enable sharing for a group of accounts, all customers and supported payment methods for those accounts are shared. You can’t configure sharing to apply only to specific customers or payment methods.

After you enable sharing for an account, you can’t disable it through the Dashboard. If you need to remove an account from sharing, contact [Stripe support](https://support.stripe.com/).

## Customers

After one account in the sharing group creates a customer, Stripe automatically creates that customer in all other accounts in the group. Each account in the sharing group maintains its own instance of the shared customer, but all instances have the same customer ID.

Any account in the sharing group can update the customer through the Dashboard or the API. When a customer field is updated in one account, certain fields sync across all accounts in the sharing group. Other fields remain local to the account that set them.

- **Fields that sync across the sharing group:**
  - [name](https://docs.stripe.com/api/customers/object.md#customer_object-name)
  - [email](https://docs.stripe.com/api/customers/object.md#customer_object-email)
  - [address](https://docs.stripe.com/api/customers/object.md#customer_object-address)
  - [phone](https://docs.stripe.com/api/customers/object.md#customer_object-phone)
  - [description](https://docs.stripe.com/api/customers/object.md#customer_object-description)
  - [tax_id](https://docs.stripe.com/api/customers/create.md#create_customer-tax_id_data)
  - [preferred_locales](https://docs.stripe.com/api/customers/object.md#customer_object-preferred_locales)
  - [metadata](https://docs.stripe.com/api/customers/object.md#customer_object-metadata)
  - [business_name](https://docs.stripe.com/api/customers/object.md#customer_object-business_name)
  - [shipping](https://docs.stripe.com/api/customers/object.md#customer_object-shipping)
  - [tax_exempt](https://docs.stripe.com/api/customers/object.md#customer_object-tax_exempt)
  - [invoice_prefix](https://docs.stripe.com/api/customers/object.md#customer_object-invoice_prefix)
  - timezone (Dashboard only)
- **Fields that remain per-account (not synced):**
  - [default_source](https://docs.stripe.com/api/customers/object.md#customer_object-default_source)
  - [invoice_settings.default_payment_method](https://docs.stripe.com/api/customers/object.md#customer_object-invoice_settings-default_payment_method)
  - [balance](https://docs.stripe.com/api/customers/object.md#customer_object-balance)
  - [discount](https://docs.stripe.com/api/customers/object.md#customer_object-discount)

Customers might have different values for unsynced fields in different accounts. This protects the integrity of customer data that might be proprietary, sensitive, or only relevant to one account.

It might take a few seconds for new customers to be available to other accounts in the sharing group. If this latency is an issue, you can:

- Listen for the [customer.created](https://docs.stripe.com/api/events/types.md#event_types-customer.created) event from each account before attempting to charge that customer on another account
- Wait a few seconds

Use best practices when you receive events:

- [Verify event signatures](https://docs.stripe.com/webhooks.md#verify-events)
- Use the [Stripe public IP address list](https://docs.stripe.com/ips.md)

### Compatibility with v2 customers

You can only share payment methods across v1 `Customer` objects. You can’t share payment methods across v2 `Account` objects that have a `customer` configuration. Because of this:

- You can’t add a v2 Account to a sharing group. If an account already has v2 Accounts configured as customers, you can’t include that account in a sharing group.
- You can’t create a v2 Account configured as a customer within a sharing group.

## Payment methods

Payment methods are stored with the account that created them, but all other accounts in the sharing group can access them. Any account in the group can [charge](https://docs.stripe.com/api/charges/create.md), [update](https://docs.stripe.com/api/payment_methods/update.md), or [detach](https://docs.stripe.com/api/payment_methods/detach.md) a shared [payment method](https://docs.stripe.com/api/payment_methods/object.md). Updating a shared payment method (including removal) affects its attached [customers](https://docs.stripe.com/api/customers/object.md) on all accounts in the sharing group.

Stripe only generates `payment_method.<action>` events for the originating account.

A payment method is only shared after it’s attached to a [customer](https://docs.stripe.com/api/customers/object.md). Unattached payment methods remain restricted to the account that created them.

It might take a few seconds before a newly attached payment method is available to other accounts in the sharing group.

When you list a customer’s payment methods, Stripe returns results from the requesting account and up to four other accounts in the sharing group that have the most recently attached payment methods. This limit balances completeness with performance.

## Supported payment methods

Sharing is available for some, but not all, payment method types.

| Payment method | Availability |
| --- | --- |
| Cards (`pm_` with `type=card`), including Google Pay, Apple Pay, and Link | Generally available |
| ACH Direct Debit | Private preview |
| SEPA Direct Debit | Private preview |

### Interested in ACH or SEPA payment method sharing?

Enter your email to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/get-started/account/orgs/sharing/customers-payment-methods/how-sharing-works" \
  -d '{"email": "EMAIL", "preview": "lynx_lpms_preview"}'
```

The following payment methods are **not supported** for sharing:

- Legacy card objects (identifiers beginning with [card_](https://docs.stripe.com/api/cards/object.md))
- Legacy source objects (identifiers beginning with [src_](https://docs.stripe.com/api/sources/object.md))
- Legacy bank accounts (identifiers beginning with [ba_](https://docs.stripe.com/api/customer_bank_accounts/object.md))
- Payment methods backed by Link (`pm_` with `type=link`)
- All other payment method types not listed above

You can attach other payment methods to a shared customer in one account, but they won’t be shared to other accounts in your organization.

Cards issued in India can’t be used for off-session charges by an account in a different region.

### ACH Direct Debit

ACH payment methods verified through Financial Connections (instant verification) are not supported for sharing. To share ACH payment methods, use microdeposit verification or direct entry of account and routing numbers instead. To check whether an ACH payment method is backed by Financial Connections, inspect the `us_bank_account.financial_connections_account` field on the payment method object.

### SEPA Direct Debit

If your sharing group accounts process SEPA Direct Debit payments, we recommend configuring the same Creditor Identifier (CID) for all accounts in the group. This ensures consistency in mandate references and debit notification emails sent to customers. [Learn more about SEPA Creditor Identifiers](https://docs.stripe.com/payments/sepa-debit.md#creditor-identifiers-creditor-id).

## Charges and subscriptions

Any account in the sharing group can create a Checkout Session, charge, or subscription using a shared customer or payment method. Charges appear on the Transactions page of the account that created the charge, not the account that owns the customer or payment method.

## Card account updater

Card account updater fees for shared payment methods are billed to the account that owns the payment method (the account that originally created it), regardless of which account in the sharing group processes a charge.

## Event behavior

If an account updates any of the shared fields for a customer, Stripe generates separate `customer.updated` events for each account in the sharing group. If an account updates an unshared field for the customer, Stripe sends the `customer.updated` event to only that account.

If an account attaches a payment method to a customer, Stripe generates a single `payment_method.attached` event for only the originating account.

We recommend all accounts in a sharing group listen for events using an [organization-level webhook](https://docs.stripe.com/webhooks.md#webhook-endpoint-def) so you’re aware of shared payment method activity. When receiving webhooks, [verify event signatures](https://docs.stripe.com/webhooks.md#verify-events) and use the [Stripe public IP address list](https://docs.stripe.com/ips.md).
