<!-- Source URL: https://docs.stripe.com/issuing/credit/manage-account-obligations -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Manage account obligations

Track the credit spend, lifecycle, and balances for your connected accounts.

After you activate the connected account’s [CreditPolicy](https://docs.stripe.com/api/issuing/credit_policy.md), Stripe creates a [FundingObligation](https://docs.stripe.com/api/issuing/funding_obligations.md) that allows you to track how much the account owes you throughout a credit period. The beginning of each period automatically creates a new `FundingObligation`, triggering an `issuing_funding_obligation.created` event.

The `FundingObligation` only tracks cleared [Transactions](https://docs.stripe.com/issuing/purchases/transactions.md) and doesn’t include pending [Authorizations](https://docs.stripe.com/issuing/purchases/authorizations.md). For information on pending Authorizations, refer to [List all authorizations](https://docs.stripe.com/api/issuing/authorizations/list.md#list_issuing_authorizations-status).

## How Credit Policies and Funding Obligations work together 

The diagram below shows how Credit Policies and Funding Obligations work together to track credit spend and balances:

A diagram showing the relationship between Platform, Connected Account, Credit Policy, and Funding Obligation. (See full diagram at https://docs.stripe.com/issuing/credit/manage-account-obligations)

```text
[Platform] --> [Credit Policy]
[Credit Policy] --> [Connected Account]
[Credit Policy] --> [Funding Obligation]
[Funding Obligation] --> [Platform]
```

**Key relationships:**

- **Platform** creates and manages Credit Policies for connected accounts
- **Credit Policy** defines credit limits and terms for each connected account
- **Funding Obligation** tracks how much each connected account owes the platform
- **Connected Account** uses credit based on their Credit Policy terms

To demonstrate the process of applying your platform’s funds to a connected account with a `CreditPolicy`, let’s say that Barbell (one of Gymbox’s connected accounts) has a 1,000 USD credit limit, and they spend 100 USD on a set of weights. The table below outlines the sequence of events on Stripe:

| Action | Barbell issuing balance | Barbell FundingObligation to Gymbox | Gymbox issuing balance |
| --- | --- | --- | --- |
| Barbell starts with a 0 USD balance and no prior spend. Gymbox starts with a 100 USD balance | 0 USD | 0 USD | 100 USD |
| Cardholder makes a 100 USD transaction, which is authorized since Gymbox has sufficient funds. Gymbox’s Issuing account drops by 100 USD as a result of an authorization hold. | -100 USD | 0 USD | 0 USD |
| During auth clearing (usually the next day), Stripe: 1. Transfers 100 USD from Gymbox’s Issuing account to Barbell’s connected account Issuing balance and immediately clears the authorization 2. Increment Barbell’s FundingObligation by 100 USD Refer to [Track the flow of funds](https://docs.stripe.com/issuing/credit/manage-account-obligations.md#track-the-flow-of-funds) for more details. | 0 USD | 100 USD | 0 USD |
| At the end of Barbell’s credit period, Barbell pays off their `FundingObligation` to Gymbox. | 0 USD | 0 USD | 0 USD |

## Track the FundingObligation Lifecycle 

Stripe creates a new `FundingObligation` on the connected account when the current credit period ends. For example, let’s assume Barbell has a 1 month credit period that ends on the 15th of each month. This means that on the 15th of every month, Stripe:

- Finalizes the `amount_total` of the current `FundingObligation`
- Creates a new `FundingObligation` for the new period

### FundingObligation status 

Every `FundingObligation` changes status based on the credit period set in the `CreditPolicy` and the written credit or collections policy agreed to with Stripe and the bank.

A diagram that shows how a FuningObligation's status changes based on its credit period duration. (See full diagram at https://docs.stripe.com/issuing/credit/manage-account-obligations)

```text
[pending] --> [past_due]
[pending] --> [unpaid]
[pending] --> [needs_refund]
[unpaid] --> [past_due]
[past_due] --> [charged_off]
[unpaid] --> [paid]
[paid] --> [unpaid]
[paid] --> [needs_refund]
[needs_refund] --> [paid]
[past_due] --> [paid]
[charged_off] --> [paid]
[paid] --> [past_due]
```

A `FundingObligation` can have one of the following statuses:

- **Pending**: The `FundingObligation` is still accruing spend from the current credit period and the `amount_total` might change.
- **Unpaid**: The `amount_total` on the `FundingObligation` is finalized, as indicated by the `finalized_at` timestamp. The account needs to fully pay off this obligation by the `due_at` timestamp.
- **Paid**: The `FundingObligation` is fully paid off by the connected account.
- **Past due:** The `FundingObligation` isn’t fully paid and the `due_at` timestamp has passed. Stripe might report past-due `FundingObligations` to bank partners.
- **Charged off** : The `FundingObligation` has exceeded the number of days until charge off specified in your written credit or collections policy. When setting up your program, Stripe configures the number of days until charge off after verifying this value against your written credit policy documentation. You can continue to collect repayment from the connected account after the `FundingObligation` reaches the charged off state. Stripe might report past-due `FundingObligations` to bank partners. Contact Stripe’s Compliance team by submitting a request through the [Change Request form](https://form.asana.com/?k=8K51UWmWhttehNFD5qBLdg&d=974470123217835) to:
  - Change the number of days until charge off, as specified in your policy documentation
  - Plan to sell your charged-off debt
- **Needs refund**: The `FundingObligation` has a negative `amount_total` where the platform owes the connected account. This can only happen when a connected account receives an amount from refunds or won disputes that exceeds the amount spent throughout the credit period.

The `due_at` field on the `FundingObligation` is determined by the `credit_period_ends_at` field on the `FundingObligation` and the `days_until_due` field on the `CreditPolicy`.

## Retrieve FundingObligations 

Over time, a connected account will have multiple paid off (or `past_due`) `FundingObligation` instances and at most a single currently pending `FundingObligation`. To fetch the `FundingObligation` for the current period, run this command:

```curl
curl -G https://api.stripe.com/v1/issuing/funding_obligations \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview; issuing_credit_beta=v1" \
  -H "Stripe-Account: {{CONNECTED_ACCOUNT_ID}}" \
  -d limit=1
```

### Example response 

```json
[
  {
    "id": "{{FUNDING_OBLIGATION_ID}}",
    "livemode": true,
    "created": 1654628149,
    "amount_total": 10000,
    "amount_outstanding": 10000,
    "amount_paid": 0,
    "currency": "usd",
    "status": "unpaid",
    "due_at": 1654714851,
    "owed_to": "acct_123",
    "credit_period_starts_at": 1654625149,
    "credit_period_ends_at":1654713851,
    "paid_at": null,
    "finalized_at": 1654713860
  }
]
```

To fetch `FundingObligations` with a particular status, pass in the specific status value when requesting a list of `FundingObligations`. This API call retrieves `FundingObligations` with a `status` of `past_due`:

```curl
curl -G https://api.stripe.com/v1/issuing/funding_obligations \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview; issuing_credit_beta=v1" \
  -H "Stripe-Account: {{CONNECTED_ACCOUNT_ID}}" \
  -d status=past_due
```

## Get Transactions for a FundingObligation 

Retrieve the list of transactions that contributed to a connected account’s `FundingObligation` by passing the [funding_obligation_for_account](https://docs.stripe.com/api/issuing/transactions/list.md#list_issuing_transactions-funding_obligation_for_account) parameter in the List all transactions API request:

```curl
curl -G https://api.stripe.com/v1/issuing/transactions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview; issuing_credit_beta=v1" \
  -H "Stripe-Account: {{CONNECTED_ACCOUNT_ID}}" \
  -d "funding_obligation_for_account={{ACCOUNT_FUNDING_OBLIGATION_ID}}"
```

### Example response 

```json
{
  "object": "list",
  "url": "/v1/issuing/transactions",
  "has_more": false,
  "data": [
    {
      "id": "ipi_123",
      "object": "issuing.transaction",
      // various other fields
      "funding_obligation_for_platform": "{{FUNDING_OBLIGATION_ID}}",
      "funding_obligation_for_account": "{{ACCOUNT_FUNDING_OBLIGATION_ID}}",
      // various other fields
    },
    {
      "id": "ipi_123",
      "object": "issuing.transaction",
      // various other fields
      "funding_obligation_for_platform": "ifo_789",
      "funding_obligation_for_account": "{{ACCOUNT_FUNDING_OBLIGATION_ID}}",
      // various other fields
    },
    {...}
  ]
}
```

## Summary of webhooks 

As a reminder, you can monitor these four webhooks:

- `issuing_credit_policy.created`: Triggers whenever a `CreditPolicy` is created, which happens when the capability becomes `active` for the connected account.
- `issuing_credit_policy.updated`: Triggers whenever a `CreditPolicy` is updated, which can happen when the platform updates the connected account’s policy.
- `issuing_funding_obligation.created`: Triggers whenever a `FundingObligation` is created, which happens around the beginning of each new credit period for the connected account.
- `issuing_funding_obligation.updated`: Triggers whenever a `FundingObligation` is updated, which happens whenever the funding obligation changes status or amount fields, or has been updated to indicate repayment.

## Pay off an account’s FundingObligation 

While the `FundingObligation` shows you how much is owed by a connected account at the end of the credit period, you’re still responsible for collecting repayment from the connected account. Use Stripe’s [Payment Intents API](https://docs.stripe.com/payments/payment-intents.md) to debit the connected account’s external bank account (or accept a card payment through Stripe Checkout or Stripe Invoicing).

Make sure you record any payments received from the connected account in the account’s `FundingObligation` to accurately reflect their available credit. Stripe determines whether to approve an authorization based on an account’s available credit. Stripe might report past-due and charged-off `FundingObligations` to bank partners.

### Collect repayment 

You can choose the best mechanism for collecting repayment from your end user, but we recommend that you use Stripe’s [Payments APIs](https://docs.stripe.com/payments/payment-intents.md) to keep all records within Stripe for better reconciliation of each user’s card spend and repayment. After successfully collecting payment, make sure you update the `FundingObligation` to reflect this. This step doesn’t happen automatically when you use Stripe’s [Payments APIs](https://docs.stripe.com/payments/payment-intents.md). Stripe determines `past_due` based on the `days_until_due` parameter set in the `CreditPolicy`. Stripe determines `charged_off` based on your written credit or collections policy that defines the number of days after a `past_due` obligation is `charged_off`.

### Record repayments in FundingObligation 

After collecting payment from a connected account, update their `FundingObligation` to reflect the repayment. `FundingObligations` states of `unpaid`, `past_due`, or `charged_off` impact how many funds are still available for the connected account to spend. For example, let’s assume Barbell has a 1,000 USD credit limit and they buy a treadmill for 900 USD. Barbell’s `FundingObligation` has 900 USD as the `amount_total` owed, and they have 100 USD of available credit left to spend until they start paying off what’s owed.

Let’s say Barbell pays back 500 USD to Gymbox at the end of the credit period. Gymbox must update Barbell’s `FundingObligation` to reflect the repayment. This update decreases the `amount_outstanding` on the `FundingObligation` to 400 USD and increases Barbell’s available credit from 100 to 600 USD.

Let’s say Barbell’s credit terms specify a 90-day period post `due_at` for the `amount_outstanding` on the `FundingObligation` to be charged off. On `past_due` over 90 days, Barbell’s `amount_outstanding` of 400 USD is charged off. 30 days after charging off the `amount_outstanding` on the `FundingObligation`, Gymbox receives a 100 USD payment from Barbell. Gymbox needs to record this repayment with the `/pay` endpoint to reduce the charged off `amount_outstanding` on the `FundingObligation`. This increases the available credit from 600 to 700 USD. If Gymbox closes Barbell’s credit line and reports the reason prior to collecting in full, the charged off `amount_outstanding` persists and subsequently recovered amounts can no longer be applied to reduce the `amount_outstanding`.

```curl
curl https://api.stripe.com/v1/issuing/funding_obligations/{{FUNDING_OBLIGATION_ID}}/pay \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview; issuing_credit_beta=v1" \
  -H "Stripe-Account: {{CONNECTED_ACCOUNT_ID}}" \
  -d amount=50000
```

#### Example response 

```json
{
  "id": "{{FUNDING_OBLIGATION_ID}}",
  "status": "unpaid",
  "amount_total": 90000,
  "amount_outstanding": 40000,
  "amount_paid": 50000,
  "owed_to": "acct_123",
  // other fields
}
```

This API call increases the `amount_paid` and decreases the `amount_outstanding` on the `FundingObligation`. When `amount_paid=amount_total` on a `FundingObligation`, Stripe updates the status of the obligation to `paid`, regardless of the previous state being `unpaid`, `past_due`, or `charged_off`. These updates trigger an `issuing_funding_obligation.updated` event.

We recommend that you automate both the process of collecting repayment and the process of updating the `FundingObligation`, and combine them into sequential calls. That way, immediately after you successfully collect repayment, you update the connected account’s `FundingObligation` to inform Stripe to increase their available credit.

### Update the paid amount on the FundingObligation 

If you make an erroneous repayment or want to update the connected account’s `amount_paid` for another reason, you can do it with the `/pay` endpoint using the `amount_paid` field.

```curl
curl https://api.stripe.com/v1/issuing/funding_obligations/{{FUNDING_OBLIGATION_ID}}/pay \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview; issuing_credit_beta=v1" \
  -H "Stripe-Account: {{CONNECTED_ACCOUNT_ID}}" \
  -d amount_paid=45000
```

#### Example response 

```json
{
  "id": "ifo_789",
  "status": "unpaid",
  "amount_total": 90000,
  "amount_outstanding": 45000,
  "amount_paid": 45000,
  "owed_to": "acct_123",
  // other fields
}
```

This sends an `issuing_funding_obligation.updated` event.

### Update metadata on FundingObligations 

You can update the [metadata](https://docs.stripe.com/api/metadata.md) on a `FundingObligation` to associate additional data with a `FundingObligation`. For example, you might want to record the OutboundPayment ID that corresponds to a repayment.

```curl
curl https://api.stripe.com/v1/issuing/funding_obligations/{{FUNDING_OBLIGATION_ID}}/ \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview; issuing_credit_beta=v1" \
  -H "Stripe-Account: {{CONNECTED_ACCOUNT_ID}}" \
  -d "metadata[repayment_id]={{OUTBOUND_PAYMENT_ID}}"
```

#### Example response 

```json
{
  "id": "ifo_789",
  "status": "unpaid",
  "amount_total": 90000,
  "metadata": {
    "repayment_id": "{{OUTBOUND_PAYMENT_ID}}"
  },
  "owed_to": "acct_123",
  // other fields
}
```

This sends an `issuing_funding_obligation.updated` event.

## Available credit 

Stripe doesn’t provide a field that shows the connected account’s available credit balance. You can compute this number through the following formula:

|  |
| available credit =  `credit_limit_amount` - sum(`FundingObligation.amount_outstanding`)1 |

The funds available for a CA to spend at all times is available credit and issuing balance.

1*sum(`FundingObligation.amount_outstanding`)* is shorthand for you to sum up the `amount_outstanding` on all `FundingObligations` in the connected account.

## Track the flow of funds 

While it’s not necessary for giving your connected accounts access to a credit account, you might want to track the state of authorizations, transactions, and transfers created when a connected account spends funds extended from your platform.

Assume the following starting state:

| Account | Issuing balance |
| --- | --- |
| Gymbox Issuing Account (Platform) | 70 USD |
| Barbell Issuing Balance (Connected Account) | 0 USD |

### Authorizations

Barbell, who has a `CreditPolicy` with a `credit_limit_amount` of 100 USD set up with Gymbox, spends 10 USD. This results in a 10 USD authorization on Barbell’s account:

```json
{
  "id": "iauth_1JVXl82eZvKYlo2CPIiWlzrn",
  "object": "issuing.authorization",
  "amount": 1000,
  "currency": "usd",
  "approved": true,
  "authorization_method": "online",
  "balance_transactions": [
      {
        "id": "txn_1234XYZ",
        "object": "balance_transaction",
        "amount": -1000,
        "type": "issuing_authorization_hold",
        ...
      }
  ],
  "card": {...},
  ...
}
```

Simultaneously, this generates a hold on Gymbox’s issuing balance for the same amount, making sure that the funds are reserved and can’t be used for transactions by Gymbox’s other connected accounts:

```json
{
  "id": "txn_1Mgr6fXpL7qsPGZtDwrMkq3S",
  "object": "balance_transaction",
  "amount": -1000,
  "available_on": 1677682692,
  "created": 1677682692,
  "currency": "usd",
  "description": "Platform hold for authorization (account: acct_1MgC5JRcH5icH3Nz, authorization: iauth_1Mgr6dRcH5icH3NzezZCHnJF)",
  "exchange_rate": null,
  "fee": 0,
  "fee_details": [],
  "net": -1000,
  "reporting_category": "issuing_authorization_hold",
  "source": {
    "id": "iph_1Mgr6eXpL7qsPGZtAMb7x0N6",
    "object": "issuing.platform_hold",
    "amount": 1000,
    "currency": "usd",
    "originating_account": "acct_1MgC5JRcH5icH3Nz",
    "originating_authorization": "iauth_1Mgr6dRcH5icH3NzezZCHnJF",
    "originating_balance_transaction": "txn_1Mgr6dRcH5icH3NzYGRkgcn7"
  },
  "status": "available",
  "type": "issuing_authorization_hold"
}
```

The balance is now:

| Account | Issuing balance |
| --- | --- |
| Gymbox Issuing Account (Platform) | 60 USD |
| Barbell Issuing Balance (Connected Account) | -10 USD |

### Transfers and transaction captures

Before Issuing authorizations are captured and Issuing transactions are created, funds are transferred to the connected accounts. Then, holds are released from the platform.

On Barbell’s account, the authorization has been updated and closed, releasing the held funds:

```json
{
  "id": "iauth_1JVXl82eZvKYlo2CPIiWlzrn",
  "object": "issuing.authorization",
  "amount": 1000,
  "currency": "usd",
  "approved": true,
  "authorization_method": "online",
  "balance_transactions": [
      {
        "id": "txn_1234XYZ",
        "object": "balance_transaction",
        "amount": -1000,
        "type": "issuing_authorization_hold",
        ...
      },
      {
        "id": "txn_4t355646t54w2",
        "object": "balance_transaction",
        "amount": 1000,
        "type": "issuing_authorization_release"
      }
  ],
  "card": {...},
  "status": "closed",
  "transactions": [
      {
        "id": "ipi_1032HU2eZvKYlo2CEPtcnUvl",
        "object": "issuing.transaction",
        "amount": -1000,
        "authorization": "iauth_1JVXl82eZvKYlo2CPIiWlzrn",
        "balance_transaction": "txn_1345r1KCr4trgtrg0WfNdUCbG1w",
        ...
     }
  ],
  ...
}
```

The funds held on the platform’s account are also released:

```json
{
  "id": "txn_1Mgr6fXpL7qsPGZtDwrPz7bA",
  "object": "balance_transaction",
  "amount": 1000,
  "available_on": 1677682692,
  "created": 1677682692,
  "currency": "usd",
  "description": "Released platform hold for authorization (account: acct_1MgC5JRcH5icH3Nz, authorization: iauth_1Mgr6dRcH5icH3NzezZCHnJF)",
  "exchange_rate": null,
  "fee": 0,
  "fee_details": [],
  "net": 1000,
  "reporting_category": "issuing_authorization_hold",
  "source": {
    "id": "iph_1Mgr6eXpL7qsPGZtAMb7m8Z3",
    "object": "issuing.platform_hold",
    "amount": -1000,
    "currency": "usd",
    "originating_account": "acct_1MgC5JRcH5icH3Nz",
    "originating_authorization": "iauth_1Mgr6dRcH5icH3NzezZCHnJF",
    "originating_balance_transaction": "txn_1Mgr6dRcH5icH3NzYGR7bA4c"
  },
  "status": "available",
  "type": "issuing_authorization_hold"
}
```

Stripe transfers funds from Gymbox to Barbell’s Issuing account and a [Transfer](https://docs.stripe.com/api/transfers.md) object is created:

```json
{
  "id": "tr_3JeQsp2eZvKYlo2C13DagtB0",
  "object": "transfer",
  "amount": 1000,
  "amount_reversed": 0,
  "balance_transaction": "txn_1032HU2eZvKYlo2CEPtcnUvl",
  "created": 1646912059,
  "currency": "usd",
  "description": null,
  "destination": "acct_1032D82eZvKYlo2C",
  "livemode": true,
  "metadata": {},
  "reversals": {
    "object": "list",
    "data": [],
    "has_more": false,
    "url": "/v1/transfers/tr_3JeQsp2eZvKYlo2C13DagtB0/reversals"
  },
  "reversed": false,
  "source_transaction": null,
  "issuing_transaction": "ipi_1032HU2eZvKYlo2CEPtcnUvl",
  "metadata": {},
  "source_balance": {
    "type": "issuing"
  },
  // New destination_balance returned field links to the BT on the connected account side
  "destination_balance": {
    "type": "issuing",
    "issuing": {
      "balance_transaction": "txn_123"
    }
  },
  // ... other fields ...
}
```

This sequence of hold, release and transfer happens before Stripe creates the associated Issuing transaction. The balance is now:

The balance is now:

| Account | Issuing balance |
| --- | --- |
| Gymbox Issuing Account (Platform) | 60 USD |
| Barbell Issuing Balance (Connected Account) | 0 USD |

If there is [no original authorization](https://docs.stripe.com/issuing/purchases/transactions.md?issuing-capture-type=force_capture) for a transaction and the connected account doesn’t have sufficient funds to cover it, the platform balance transfer and transaction creation flow still occurs.

## Refunds 

When a connected account receives a refund, Stripe attempts to determine whether it pertains to a transaction that’s funded from that connected account’s balance or platform’s account. If Stripe determines that it’s funded from the connected account’s balance, the funds return to the connected account’s balance. If the transaction is funded from the platform’s account (for example, from the connected account’s credit line), the connected account’s `FundingObligation` reduces  by that amount. The refund is then transferred to the platform’s account because the platform already paid Stripe for the transaction on behalf of the connected account.

Let’s say Barbell has a 100 USD `FundingObligation`. If the amount is refunded, then:

- Barbell’s `FundingObligation` decreases from 100 to 0 USD
- The 100 USD is transferred to Gymbox’s Issuing account, increasing their platform balance by 100 USD

It’s possible for the `amount_total` on a `FundingObligation` to be negative, which happens if the only transaction in a credit period is a refund and there’s no other card spend. The `FundingObligation` indicates a status of “Needs refund.” A negative `FundingObligation` can occur if there’s card spend but the amount of total refunds is higher than the total card spend.

### Disputes 

When a customer disputes a credit spend transaction on a connected account, the dispute follows the process outlined in [Issuing disputes](https://docs.stripe.com/issuing/purchases/disputes.md). Lost disputes result in no action (no credits are issued to the connected account). Won disputes issue a credit to the connected account in the same manner as described in the [Refunds section](https://docs.stripe.com/issuing/credit/manage-account-obligations.md#refunds).

## Authorization declines

Authorizations made on a connected account with a `CreditPolicy` could be declined for the following reasons:

- The connected account attempts to spend beyond its available credit limit. In this instance, the connected account might have unpaid `FundingObligations` that have reduced its available credit. Make sure that your connected account’s `FundingObligations` are always up to date to prevent `Authorization` declines.
- Your available platform Issuing account reaches zero, and the available Issuing balance of your connected account is also at zero. Top-up your Issuing account with sufficient funds to avoid declines.
