<!-- Source URL: https://docs.stripe.com/data/query-transactions -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Query transactional data

Create custom reports for charges, refunds, transfers, and more.

Use the data in the tables within the [schema](https://docs.stripe.com/data/write-queries.md) for reporting on your account’s balance activity. The tables in the **Payment Tables** sections represent funds that flow between your customers and your Stripe account, such as charges or refunds. The **Transfer Tables** section has information about transfers of your Stripe account balance to your bank account (*payouts* (A payout is the transfer of funds to an external account, usually a bank account, in the form of a deposit)).

Use the `balance_transactions` table as a starting point for accounting purposes. Unlike using separate tables (such as `charges` or `refunds`), it provides a ledger-style record of every [type](https://docs.stripe.com/api.md#balance_transaction_object-type) of transaction that comes into or flows out of your Stripe account balance. Use balance transactions to generate frequently used reports and to simplify how you report on financial activity. Some common types of balance transactions include:

- `charge`
- `refund`
- `transfer`
- `payout`
- `adjustment`
- `application_fee`

Each balance transaction row represents an individual [balance_transaction](https://docs.stripe.com/api.md#balance_transaction_object) object that doesn’t change after it’s created. For example, creating a charge also creates a corresponding balance transaction of type `charge`. Refunding this charge creates a separate balance transaction of type `refund`—but it doesn’t modify the original balance transaction. Similarly, receiving a payout in your bank account (represented as a transfer) creates a balance transaction.

The following example query uses this table to retrieve some information about the five most recent balance transactions.

```sql
select
  date_format(created, '%m-%d-%Y') as day,
  id,
  amount,
  currency,
  source_id,
  type
from balance_transactions
order by day desc
limit 5
```

| day | id | amount | currency | source_id | type |
| --- | --- | --- | --- | --- | --- |
| 12/29/2026 | txn_orWziM4j7CiRL8J | -1,000 | usd | re_orWziM4j7CiRL8J | refund |
| 12/29/2026 | txn_orWziM4j7CiRL8J | 1,000 | usd | ch_orWziM4j7CiRL8J | charge |
| 12/29/2026 | txn_orWziM4j7CiRL8J | 1,000 | usd | ch_orWziM4j7CiRL8J | charge |
| 12/29/2026 | txn_orWziM4j7CiRL8J | 1,000 | eur | ch_orWziM4j7CiRL8J | charge |
| 12/29/2026 | txn_orWziM4j7CiRL8J | -1,000 | usd | re_orWziM4j7CiRL8J | refund |

You can calculate the most common financial summaries by joining the `balance_transactions` table with other tables containing the appropriate information. Some of our query templates (such as the [daily balance](https://dashboard.stripe.com/sigma/queries/templates/Daily%20balance) and [monthly summary and balance](https://dashboard.stripe.com/sigma/queries/templates/Monthly%20summary%20and%20balance)) work by joining this table to others.
![](https://b.stripecdn.com/docs-statics-srv/assets/balance-transactions.f272cb17ff065ae1c02b320a235f0b3e.png)

## Balance transaction fee details

The `balance_transaction_fee_details` table provides fee information about each individual balance transaction. Joining this table to `balance_transactions` in the manner below allows you to return fee information for each balance transaction.
![](https://b.stripecdn.com/docs-statics-srv/assets/balance_transaction_fee_details.e8c6bba21d6e26ee77157a3fd6b797be.png)

The following query joins the `balance_transactions` and `balance_transaction_fee_details` tables together. Each balance transaction item returned includes the amount, fee, type of fee applied, and a description of the fee.

```sql
select
  date_format(date_trunc('day', balance_transactions.created), '%m-%d-%Y') as day,
  balance_transactions.id,
  balance_transactions.amount,
  balance_transactions.fee,
  balance_transaction_fee_details.type
from balance_transactions
inner join balance_transaction_fee_details
  on balance_transaction_fee_details.balance_transaction_id=balance_transactions.id
order by day desc
limit 5
```

| day | id | amount | fee | type |
| --- | --- | --- | --- | --- |
| 12/29/2026 | txn_orWziM4j7CiRL8J | 1,000 | 59 | stripe_fee |
| 12/29/2026 | txn_orWziM4j7CiRL8J | 1,000 | 59 | stripe_fee |
| 12/29/2026 | txn_orWziM4j7CiRL8J | 1,000 | 59 | stripe_fee |
| 12/29/2026 | txn_orWziM4j7CiRL8J | 1,000 | 59 | stripe_fee |
| 12/29/2026 | txn_orWziM4j7CiRL8J | 1,000 | 59 | stripe_fee |

## Charges

The `charges` table contains data about [Charge](https://docs.stripe.com/api.md#charge_object) objects. Use this table for queries that focus on charge-specific information rather than for accounting or reconciliatory purposes. It also supplements accounting reports with additional customer data. For example, the [payment card breakdown](https://dashboard.stripe.com/sigma/queries/templates/Payment%20card%20breakdown) template query uses the `charges` table to report on the different types of cards your customers have used.

You can join the `charges` table to a number of others to retrieve more information with your queries.
![](https://b.stripecdn.com/docs-statics-srv/assets/charges.6bba866fbd70648f58b7af6bcf425c3e.png)

The following example uses the `charges` table to report on failed charges, returning the card brand and a failure code and message.

```sql
select
  date_format(date_trunc('day', created), '%m-%d-%Y') as day,
  id,
  card_brand,
  failure_code,
  failure_message
from charges
  where status = 'failed'
order by day desc
limit 5
```

| day | id | card_brand | failure_code | failure_message |
| --- | --- | --- | --- | --- |
| 12/29/2026 | ch_orWziM4j7CiRL8J | Visa | card_declined | Your card was declined. |
| 12/29/2026 | ch_orWziM4j7CiRL8J | MasterCard | card_declined | Your card doesn’t support this type of purchase. |
| 12/29/2026 | ch_orWziM4j7CiRL8J | Visa | card_declined | Your card has insufficient funds. |
| 12/29/2026 | ch_orWziM4j7CiRL8J | Visa | card_declined | Your card was declined. |
| 12/29/2026 | ch_orWziM4j7CiRL8J | MasterCard | card_declined | Your card was declined. |

## Customers

The `customers` table contains data about [Customer](https://docs.stripe.com/api.md#customers) objects (this table isn’t part of the **Payment Tables** group). Use it if you’re creating charges using customers (for example, with saved payment information). It’s also useful if you’re using [subscriptions](https://docs.stripe.com/data/query-billing-data.md).
![](https://b.stripecdn.com/docs-statics-srv/assets/customers.44a1f795dc4ca7d4df666617f45855e9.png)

The following example retrieves a list of failed charges, with the ID and email address for each customer.

```sql
select
  date_format(date_trunc('day', charges.created), '%m-%d-%Y') as day,
  customers.id,
  customers.email,
  charges.id
from charges
inner join customers
on customers.id=charges.customer_id
where charges.status = 'failed'
order by day desc
limit 5
```

## Refunds

Charges and refunds are separate objects within the API. Refunding a charge creates a [Refund](https://docs.stripe.com/api.md#refund_object). This data is available in the `refunds` table and provides in-depth information about completed refunds. Similar to reporting on charges, a best practice is to start with information about balance transactions. If necessary, you can then gather additional details using the `refunds` table.

You can join the `refunds` table to the `balance_transactions` and `charges` tables to further explore refund data.
![](https://b.stripecdn.com/docs-statics-srv/assets/refunds.aebf78debf4de6e9ee96a477b23fc198.png)

The following example joins the `balance_transactions` and `refunds` tables together using the `refunds.balance_transaction_id` and `balance_transactions.id` columns. Each balance transaction item returned is a refund, displaying the charge ID and amount.

```sql
select
  date_format(date_trunc('day', balance_transactions.created), '%m-%d-%Y') as day,
  balance_transactions.source_id,
  refunds.charge_id,
  balance_transactions.amount
from balance_transactions
inner join refunds
on refunds.balance_transaction_id=balance_transactions.id
  where balance_transactions.type = 'refund'
order by day desc
limit 5
```

| day | source_id | charge_id | amount |
| --- | --- | --- | --- |
| 12/29/2026 | re_orWziM4j7CiRL8J | ch_orWziM4j7CiRL8J | -1,000 |
| 12/29/2026 | re_orWziM4j7CiRL8J | ch_orWziM4j7CiRL8J | -1,000 |
| 12/29/2026 | re_orWziM4j7CiRL8J | ch_orWziM4j7CiRL8J | -1,000 |
| 12/29/2026 | re_orWziM4j7CiRL8J | ch_orWziM4j7CiRL8J | -1,000 |
| 12/29/2026 | re_orWziM4j7CiRL8J | ch_orWziM4j7CiRL8J | -1,000 |

## Partial capture refunds

If you use [auth and capture](https://docs.stripe.com/payments/place-a-hold-on-a-payment-method.md) and capture only some of the authorized amount, the result depends on the API version used for the capture. An authorized charge doesn’t have a balance transaction until you capture it. With API version [2025-03-31.basil](https://docs.stripe.com/changelog/basil/2025-03-31/remove-refund-from-partial-capture-and-payment-cancellation-flow.md) or later, a partial capture creates a single `charge` balance transaction for the captured amount, and the uncaptured amount is released without creating a `refund`. With earlier API versions, a partial capture creates a `charge` balance transaction for the full authorized amount. The uncaptured amount is then released and a `refund` is created with a `reason` field of `partial_capture` along with an associated balance transaction.

For example, with an API version earlier than `2025-03-31.basil`, authorizing a 10 USD charge but only capturing 7 USD creates a `charge` balance transaction for 10 USD. This also creates a `refund` with the reason `partial_capture` for the remaining 3 USD. With `2025-03-31.basil` or later, the same capture creates only a `charge` balance transaction for 7 USD.

If your data includes partial captures made with an API version earlier than `2025-03-31.basil`, take this into account as you’re creating reports to review customer refund rates. Without consideration, auth and capture can misrepresent the number of refunds on your account. Use the refund’s `reason` field to filter out partial capture refunds when retrieving payment information.

```sql
select
  balance_transactions.id,
  balance_transactions.amount
from balance_transactions
inner join refunds
on refunds.id=balance_transactions.source_id
where refunds.reason is null or refunds.reason != 'partial_capture'
limit 5
```

## Transfers and payouts

The `transfers` table contains data about [payouts](https://docs.stripe.com/payouts.md) made from your Stripe balance to your bank account. You can use this table to reconcile each payout with the specific charges, refunds, and adjustments that comprise it, as long as you’re using [automatic payouts](https://docs.stripe.com/payouts.md).

For *Connect* (Connect is Stripe's solution for multi-party businesses, such as marketplace or software platforms, to route payments between sellers, customers, and other recipients) platforms, this table also includes data about transfers of funds to connected Stripe accounts.
![](https://b.stripecdn.com/docs-statics-srv/assets/transfers.f4311836b58c92e30de891a4d124d402.png)

If you’re performing payouts manually, the amount in each payout to your bank account is arbitrary. As such, you can’t reconcile it to specific balance transactions and it only reflects the amount you requested to pay out to your bank account.

The following example joins the `balance_transactions` and `transfers` tables together. It returns a list of charges, the payout they relate to, and the date that the payout is scheduled to arrive into your bank account.

```sql
select
  date_format(date_trunc('day', balance_transactions.created), '%m-%d-%Y') as bt_created,
  balance_transactions.source_id,
  balance_transactions.type,
  balance_transactions.net as net_amount,
  balance_transactions.automatic_transfer_id as transfer_id,
  date_format(date_trunc('day', transfers.date), '%m-%d-%Y') as transfer_date
from balance_transactions
inner join transfers
on balance_transactions.automatic_transfer_id=transfers.id
where balance_transactions.type = 'charge'
order by bt_created desc
limit 5
```

| day | source_id | type | net_amount | transfer_id | transfer_date |
| --- | --- | --- | --- | --- | --- |
| 05-22-2017 | ch_orWziM4j7CiRL8J | charge | 941 | po_orWziM4j7CiRL8J | 05-24-2017 |
| 05-22-2017 | ch_orWziM4j7CiRL8J | charge | 941 | po_orWziM4j7CiRL8J | 05-24-2017 |
| 05-21-2017 | ch_orWziM4j7CiRL8J | charge | 941 | po_orWziM4j7CiRL8J | 05-23-2017 |
| 05-21-2017 | ch_orWziM4j7CiRL8J | charge | 941 | po_orWziM4j7CiRL8J | 05-23-2017 |
| 05-21-2017 | ch_orWziM4j7CiRL8J | charge | 941 | po_orWziM4j7CiRL8J | 05-23-2017 |

> Payouts before 04-06-2017 have a TRANSFER_ID with a `tr_` prefix.

## Transfer reversals

You can reverse a manually created payout (or transfer to a connected Stripe account) if it hasn’t been paid out yet by using funds returned to the available balance in your account. These are represented as [Transfer_reversal](https://docs.stripe.com/api.md#transfer_reversal_object) objects and reside in the `transfer_reversals` table.

Transfer reversals only apply to payouts and transfers that have been created manually—you can’t reverse automatic payouts.
