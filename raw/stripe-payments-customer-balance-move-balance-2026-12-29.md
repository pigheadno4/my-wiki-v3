<!-- Source URL: https://docs.stripe.com/payments/customer-balance/move-balance -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Move funds between customer cash balances

Move a bank transfer payment to the correct customer when funds arrive on the wrong cash balance.

> #### Request access
> 
> Moving funds between customer cash balances is available in private preview through the Dashboard only. Request access using the form. Stripe reviews your request before enabling access.

## Request access 

### Request access to move funds between customer cash balances

Enter your email address to request Dashboard-only access. Submitting a request doesn't automatically enable the feature.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/payments/customer-balance/move-balance" \
  -d '{"email": "EMAIL", "preview": "cash_balance_transfer_between_customers"}'
```

When a customer sends a bank transfer to a [virtual bank account number (VBAN)](https://docs.stripe.com/payments/customer-balance/virtual-bank-account-numbers.md) that belongs to a different customer, the funds arrive in the wrong customer cash balance. You can move those funds to the correct customer in the Dashboard.

You must have [access to this feature](https://docs.stripe.com/payments/customer-balance/move-balance.md#request-access), the Admin or Operator role, and permission to edit customers to move funds between customer cash balances.

## Before you begin

Make sure that:

- Both customers belong to the same Stripe account.
- Both customer cash balances use the same currency.
- The amount you move doesn’t exceed the source customer’s available cash balance.

Stripe assigns each VBAN to a specific customer. Learn more about how funds sent to a [VBAN](https://docs.stripe.com/payments/customer-balance/virtual-bank-account-numbers.md) are allocated to that customer’s cash balance.

## Unreconcile the funds first

You can only move available funds from an incoming bank transfer. If Stripe already applied the funds to a payment or invoice, [unreconcile the funds](https://docs.stripe.com/payments/customer-balance/reconciliation.md) to return them to the source customer’s cash balance before continuing.

## Move the funds

To move funds between customer cash balances in the Dashboard:
![The cash balance actions menu with the Move balance option](https://b.stripecdn.com/docs-statics-srv/assets/move-balance-action-menu.bf0128b086c071d4ed62606b23871e26.png)

Move your balance using the Dashboard

1. Select the customer whose cash balance received the funds, then find **Cash Balance** in the **Payment methods** section.
2. Expand the overflow menu (⋯) next to the cash balance details, then select **Move balance**.
3. Select the incoming funding that you want to move. Only incoming funding transactions with a positive available amount appear.
4. Enter the amount to move. The amount defaults to the full available funding amount, but you can reduce it to move only part of the funding.
5. Select the destination customer, then click **Review**.
6. Confirm the transfer details and, optionally, add an internal note.
7. Click **Submit**.
![The Move balance dialog with fields for the source customer, incoming funding, and amount](https://b.stripecdn.com/docs-statics-srv/assets/move-balance-funding-selection.d51434fa0641f9366a90f6a77ff9d47b.png)

Select the incoming funding and amount to move

## After the transfer

The moved funds become available in the destination customer’s cash balance. You can then [reconcile the funds](https://docs.stripe.com/payments/customer-balance/reconciliation.md) to a payment or invoice as usual.

The cash balance transaction lists for both the source customer and the destination customer show the movement.

## Fees

Bank transfer fees are charged when you reconcile funds. If you unreconcile funds and then reconcile them again after moving them, you can incur the fee twice.

For customers who usually send payments to a single VBAN, consider setting the source customer to [manual reconciliation mode](https://docs.stripe.com/payments/customer-balance/reconciliation.md#cash-override-reconciliation-behavior). This prevents Stripe from automatically reconciling incoming funds before you can move a payment sent to the wrong VBAN.
