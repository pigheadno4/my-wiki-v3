<!-- Source URL: https://docs.stripe.com/payments/customer-balance/migrating-from-sepa-credit-transfer -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# [Deprecated] Migrate from Sources-based Credit Transfers

Migrate your Sources-based SEPA Credit Transfer payment method to EUR bank transfers.

The content on this page is deprecated and is superseded by:

- [Migrate to the Payment Intents and Payment Methods APIs](https://docs.stripe.com/payments/payment-methods/transitioning.md)

> #### Deprecated
> 
> We deprecated the Sources API and plan to remove support for local payment methods. If you currently integrate with SEPA Credit Transfer payments using the Sources API, you must [migrate to the Payment Methods API](https://docs.stripe.com/payments/payment-methods/transitioning.md).
> 
> For information about migrating to EUR Bank Transfer supported by the current APIs, refer to the documentation below.

Stripe’s EUR Bank Transfer product replaces the Sources-based [SEPA Credit Transfer](https://docs.stripe.com/sources/sepa-credit-transfer.md) payment method, incorporating additional features and enhancements to improve functionality and payment capabilities. You can use it with Stripe [PaymentIntents](https://docs.stripe.com/api/payment_intents.md), *Stripe Checkout* (A low-code payment integration that creates a customizable form for collecting payments. You can embed Checkout directly in your website, redirect customers to a Stripe-hosted payment page, or create a customized checkout page with Stripe Elements), and Payment Element to streamline operations, reconciliation, and refunds.

## Non-migration consequences

Stripe plans to disable support for local payment methods in the Sources API. If you currently handle any local payment methods using the Sources API, you must [migrate them to the Payment Methods API](https://docs.stripe.com/payments/payment-methods/transitioning.md). We’ll provide further information about this end of support through email notifications.

## Impact on SEPA Credit Transfers customers

After migrating to Bank Transfers, Stripe will issue new bank account information for each of your existing users. Communicate this change to your users to start sending funds to the new bank account. Stripe doesn’t support redirecting funds sent to existing SEPA Credit Transfer bank accounts and will reject any funds sent to these VBANs. Stripe won’t notify you about any rejected funds because these accounts are considered dormant, and will automatically reject any incoming funds.

## Limitations for EUR Bank Transfers

Stripe allocates a new VBAN for customers after you migrate to Bank Transfers. As a result, VBAN limits will apply to your Bank Transfers integration. Learn more about [VBAN limits](https://docs.stripe.com/payments/customer-balance/virtual-bank-account-numbers.md#limits-and-best-practices).

During the migration process, only transfer customers who are actively making payments using bank transfers. For customers who aren’t actively using bank transfer as a payment method, Stripe performs a clean up of all Credit Transfer sources at a later date.

## Differences between Credit Transfers and Bank Transfers

| Feature | SEPA Credit Transfer | Bank Transfers |
| --- | --- | --- |
| [Checkout Support](https://docs.stripe.com/payments/bank-transfers/accept-a-payment.md?payment-ui=stripe-hosted) | No ❌ Unsupported | Yes ✓ Supported |
| [Payment Element Support](https://docs.stripe.com/payments/bank-transfers/accept-a-payment.md?payment-ui=elements) | No ❌ Unsupported | Yes ✓ Supported |
| [Dynamic payment methods support](https://docs.stripe.com/payments/payment-methods/dynamic-payment-methods.md) | No ❌ Unsupported | Yes ✓ Supported |
| International Wires Support | No ❌ Unsupported | Yes ✓ Supported |
| Refunds | Require customer action | Partially automated |
| Funds land in | Source | [Cash balance](https://docs.stripe.com/payments/customer-balance.md) |
| API | Sources | Payment Intents |
| VBAN Availability | Only DE VBANs | Local VBANs in supported countries |

### How Stripe migrates customer objects to support bank transfers

When you activate bank transfers, Stripe automatically enables your customer objects to support the cash balance, one of the main features of the bank transfers product.

- For a customer with no attached Credit Transfer Sources, Stripe provisions a new virtual account number for the cash balance.
- For a customer with attached Credit Transfer Sources, Stripe consumes the Credit Transfer Source object and moves the full remaining amount into the customer’s cash balance. See new transfers sent by the customer to the Source bank account number in the customer’s cash balance instead. *The virtual account number changes during the migration process, and you’ll need to communicate the new destination to the customer.*
- Single customers are automatically migrated after the following:
  - Request of [Customer Balance Funding Instructions](https://docs.stripe.com/payments/customer-balance/funding-instructions.md) (recommended if you’re upgrading your integration)
  - Confirmation of a `customer_balance` Payment Intent
  - Creation of an invoice or subscription using bank transfers
  - For customers in [sandboxes](https://docs.stripe.com/sandboxes.md), [simulation of a funding transaction](https://docs.stripe.com/payments/bank-transfers/accept-a-payment.md?payment-ui=direct-api#test-your-integration)
- We guarantee that funds sent to the virtual account at any point in the future will be added to the correct customer cash balance.

## Migrate Invoicing or Billing

If you’re using SEPA Credit Transfer payments with Invoicing or Billing and want to migrate, follow the steps in the [Invoicing migration guide](https://docs.stripe.com/payments/customer-balance/invoicing-sepa-ct-migration.md).

## Migrate your direct integration with the Sources or Charges API

If you’re using SEPA Credit Transfers with the Sources API without Invoicing or Billing, follow the steps in the [Sources migration guide](https://docs.stripe.com/payments/customer-balance/direct-sepa-ct-sources-migration.md).

## Migrate your Connect integration

If your Connect platform integrates with Standard connected accounts using SEPA Credit Transfers, follow the steps in the [Standard Connect integration guide](https://docs.stripe.com/payments/customer-balance/sepa-ct-connect-migration.md).
