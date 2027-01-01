<!-- Source URL: https://docs.stripe.com/connect/accept-payments -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Accept payments with Connect

Choose how to charge customers and move funds between your platform and connected accounts.

Your [charge type](https://docs.stripe.com/connect/charges.md) determines where you create a charge and how funds reach your connected accounts.

## Choose a charge type

With [direct charges](https://docs.stripe.com/connect/direct-charges.md), the connected account charges its own customer. Your platform can collect an application fee on the sale.

With indirect charges, your platform creates the charge and transfers funds to connected accounts. A [destination charge](https://docs.stripe.com/connect/destination-charges.md) automatically transfers all or part of the payment to one account. With [separate charges and transfers](https://docs.stripe.com/connect/separate-charges-and-transfers.md), a marketplace can split one customer’s payment among several sellers.

A [statement descriptor](https://docs.stripe.com/connect/statement-descriptors.md) helps customers recognize the charge on their bank statement. Stripe assigns a [merchant category code (MCC)](https://docs.stripe.com/connect/setting-mcc.md) based on the connected account’s business. If you accept payments or pay out funds in different currencies, see [how currency conversion works with Connect](https://docs.stripe.com/connect/currencies.md).

## Configure payment methods

Your charge type and the [merchant of record](https://docs.stripe.com/connect/merchant-of-record.md) determine whether you [configure payment methods](https://docs.stripe.com/connect/manage-payment-methods.md) on the platform or the connected account.

With [dynamic payment methods](https://docs.stripe.com/payments/payment-methods/dynamic-payment-methods.md), Stripe determines which payment methods to offer the customer in each transaction. Your integration doesn’t have to handle them. You can define sets of payment methods for Stripe to select from in different scenarios by setting up [payment method configurations](https://docs.stripe.com/connect/multiple-payment-method-configurations.md). For example, you can make certain payment methods available for subscription purchases or for transactions in a certain currency. To let connected accounts manage their own payment methods, you can provide the [payment method settings](https://docs.stripe.com/connect/embed-payment-method-settings.md) embedded component.

## Collect payments

Each charge type has an integration guide for adding checkout to your site. You can also share a [payment link](https://docs.stripe.com/connect/payment-links.md) with any charge type, bill customers on a recurring schedule with [subscriptions](https://docs.stripe.com/connect/subscriptions.md), or send an [invoice](https://docs.stripe.com/connect/invoices.md) to a specific customer.

## Manage payments

- [Radar](https://docs.stripe.com/connect/radar.md) helps you screen transactions for fraud.
- If a customer [disputes a charge](https://docs.stripe.com/connect/disputes.md), the charge type and responsibility for negative balances determine whether your platform or the connected account handles the dispute.
- [Platform and connected account balances](https://docs.stripe.com/connect/account-balances.md) show how payments, transfers, and payouts affect the funds available to each account.
