<!-- Source URL: https://docs.stripe.com/connect/account-balances -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Understanding Connect account balances

Learn how Stripe account balances work when using Connect.

Stripe accounts additionally have separate balances by [payment source](https://docs.stripe.com/connect/manual-payouts.md#regular-payouts). But for the sake of simplicity, this page focuses on the broader concept of account balances, regardless of the source.

Both your platform account and a connected account are nothing more than regular Stripe accounts, each with their own separate account balance.

All Stripe accounts can have balances in two states:

- `pending`, meaning the funds aren’t yet available to pay out
- `available`, meaning the funds are available to pay out now

With non-Connect accounts, processing charges increases the Stripe account balance. The charged amount, less any Stripe fees, is initially reflected on the pending balance, and becomes available on a 2-day rolling basis. (This timing can vary by country and account.) Available funds can be paid out to a bank account or debit card. *Payouts* (A payout is the transfer of funds to an external account, usually a bank account, in the form of a deposit) reduce the Stripe account balance accordingly.

With *Connect* (Connect is Stripe's solution for multi-party businesses, such as marketplace or software platforms, to route payments between sellers, customers, and other recipients), your platform account and each connected account has its own `pending` and `available` balances. The allocation of funds between them depends on [the type of charges](https://docs.stripe.com/connect/charges.md) that you use.

In addition, a platform account can also have a `connect_reserved` balance, used to offset negative balances on connected accounts.

> When you transfer funds between your platform’s balance and a connected account’s balance, Stripe doesn’t automatically retry failures. For example, if you attempt to transfer funds from your platform’s balance to a connected account’s balance, but your platform has insufficient available funds, that transfer attempt fails. If you then add funds to your available balance, they don’t automatically transfer to the connected account’s balance. You must explicitly attempt the transfer again.

## Check a connected account’s balance 

To check the balance of a connected account, perform a [retrieve balance](https://docs.stripe.com/api/balance/balance_retrieve.md) call authenticated as the connected account. The returned [Balance object](https://docs.stripe.com/api.md#balance_object) reflects the `pending` and `available` balances.

```curl
curl https://api.stripe.com/v1/balance \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Account: {{CONNECTED_ACCOUNT_ID}}"
```

## Account for negative balances 

To reduce the risk of financial loss, make sure each connected account has a valid [bank account](https://docs.stripe.com/connect/manage-connected-account-payouts.md#payout-management-configurations).

Some actions, such as refunds and chargebacks, create negative transactions in a Stripe account. Stripe handles negative transactions to help maintain a positive Stripe balance for related accounts:

- If at all possible, Stripe automatically offsets negative transactions against future payments.
- Stripe first assigns negative transactions to the account the associated charge was made on. For example, when charging on a connected account, a refund or chargeback comes from the connected account. When charging on your platform, a refund or chargeback comes from your platform account.

Despite these measures, a connected account balance can still become negative. To determine whether Stripe or your platform is responsible for covering a connected account’s negative balance, check the relevant account property. The property depends on the Accounts API version:

- **Accounts v2**: [defaults.responsibilities.losses_collector](https://docs.stripe.com/api/v2/core/accounts/object.md#v2_account_object-defaults-responsibilities-losses_collector). To retrieve the `defaults` hash, specify `defaults` in the `include` parameter.
- **Accounts v1**: [controller.losses.payments](https://docs.stripe.com/api/accounts/object.md#account_object-controller-losses-payments).

In both versions, the value is `stripe` if Stripe is responsible and `application` if your platform is responsible.

While an account’s balance is negative, you can’t send payouts to the account’s bank or debit card on their behalf. Stripe resumes sending payouts to the connected account when the account’s Stripe balance becomes positive.

### Automatically debit connected accounts

If Stripe hasn’t already attempted to debit a connected account’s external account for a negative balance, you can allow Stripe to do so by setting [debit_negative_balances](https://docs.stripe.com/api/balance-settings/object.md?api-version=2025-11-17.clover&rds=1#balance_settings_object-payments-debit_negative_balances) to `true`.

> Stripe can’t correct a negative Stripe account balance using a debit card.

Banks in the following countries support auto debit for negative balances:

- Australia
- Canada
- Europe (*SEPA* (Single Euro Payments Area (SEPA) is a payment-integration initiative to simplify bank transfers involving euros. Several dozen countries comprise SEPA. Most of the participating countries are in the European Union and have euro-based economies, but this is not a requirement) countries, which includes the UK)
- New Zealand
- United States

See the [Auto Debit FAQ](https://support.stripe.com/questions/auto-debit-faq) for a detailed breakdown of which countries and account types are supported.

Enabling `debit_negative_balances` triggers debits as needed, even when the connected account is on manual payouts. For more details, see [Impact from chargebacks and negative balances](https://docs.stripe.com/connect/risk-management/best-practices.md#impact-from-chargebacks-and-negative-balances).

Each debit appears on the connected account as a payout with a negative `amount`. To learn which events it triggers and what its balance transaction contains, see [Negative payouts](https://docs.stripe.com/payouts.md#negative-payouts).

## Understand connected reserve balances 

To protect against negative connected account `available` balances that your platform is responsible for, Stripe holds a reserve on your platform account’s `available` balance. Depending on the connected account’s country, Stripe initiates a bank withdrawal on the account’s bank account to cover the negative balance. Although the `available` balance for the account zeroes out as soon as the withdrawal posts, we hold the platform reserve for that account for an additional 3 business days. You see this reserve reflected in the [Dashboard](https://dashboard.stripe.com/test/balance/overview) and exported reports (as a **reserve transaction**).

Stripe has three kinds of balance activities related to reserves:

- Funds reserved to cover a negative balance on a connected account. When a connected account’s balance becomes negative, Stripe temporarily reserves a portion of your balance to make sure that funds can be covered by creating a balance transaction with the type `reserve_transaction`.
- Funds released after a positive balance change on a connected account. When a connected account’s previously negative balance becomes less negative due to activity on that account (for example, through new charges), a corresponding portion of your platform’s reserve balance is released through a balance transaction with the type `reserve_transaction`.
- Funds collected due to a long-standing negative balance on a connected account. When a connected account holds a negative balance amount for 180 days, Stripe transfers a portion of your balance to zero out that account’s balance by creating a balance transaction with the type `connect_collection_transfer`.

To see the current reserves held on your account, perform a retrieve balance API call but for your own account (that is, not authorized as another user as in the above).

To clear a connected account’s negative balance, and thereby remove the reserve on your account, send a [transfer](https://docs.stripe.com/connect/separate-charges-and-transfers.md) to the applicable account. If a connected account has a negative balance for more than 180 days, Stripe automatically transfers your reserves to the connected account to zero out the balance. Dashboard pages and reports show these transfers as Connect collection transfers.

> After a connected account’s balance is cleared through a collection transfer, we recommend that you [close](https://docs.stripe.com/api/v2/core/accounts/close.md) a v2 Account or [reject](https://docs.stripe.com/api.md#reject_account) a v1 Account to prevent future losses.

## Hold funds 

If you need more granular control over scheduling payouts to connected accounts where your platform is responsible for negative balances, you can take one of the following approaches:

- Hold funds in the platform balance before [transferring them to a connected account balance](https://docs.stripe.com/connect/separate-charges-and-transfers.md)
- Hold funds in a connected account’s balance before [paying them out](https://docs.stripe.com/connect/manual-payouts.md)

We recommend that platforms hold funds only when there’s a clear purpose and a commitment to transfer them or pay them out when an event occurs or a precondition is satisfied. The typical use case for holding funds is on-demand services platforms, where the marketplace usually waits for the service to be completed and confirmed before paying out to the service provider (for example, rentals, delivery services, and ride-sharing).

We advise against platforms holding funds arbitrarily, and instead paying out to their connected accounts as soon as they’re identified. This is usually when the charge is made. If you aren’t sure about holding funds, speak with your legal advisor.

For compliance reasons, we can hold funds in reserve for a period of time that’s based on the country the business is in, as shown below:

| Country | Holding Period |
| --- | --- |
| Thailand | 10 days |
| United States | 2 years |
| All other countries | 90 days |

## See also

- [Creating Direct Charges](https://docs.stripe.com/connect/direct-charges.md)
- [Creating Destination Charges on Your Platform](https://docs.stripe.com/connect/destination-charges.md)
- [Creating Separate Charges and Transfers](https://docs.stripe.com/connect/separate-charges-and-transfers.md)
