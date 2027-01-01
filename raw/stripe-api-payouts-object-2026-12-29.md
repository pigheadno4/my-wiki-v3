<!-- Source URL: https://docs.stripe.com/api/payouts/object -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The Payout object

### The Payout object

```json
{
  "id": "po_1OaFDbEcg9tTZuTgNYmX0PKB",
  "object": "payout",
  "amount": 1100,
  "arrival_date": 1680652800,
  "automatic": false,
  "balance_transaction": "txn_1OaFDcEcg9tTZuTgYMR25tSe",
  "created": 1680648691,
  "currency": "usd",
  "description": null,
  "destination": "ba_1MtIhL2eZvKYlo2CAElKwKu2",
  "failure_balance_transaction": null,
  "failure_code": null,
  "failure_message": null,
  "livemode": false,
  "metadata": {},
  "method": "standard",
  "original_payout": null,
  "reconciliation_status": "not_applicable",
  "reversed_by": null,
  "source_type": "card",
  "statement_descriptor": null,
  "status": "pending",
  "type": "bank_account"
}
```

## Attributes

- `id` (string)
  Unique identifier for the object.

- `object` (string, value is "payout")
  String representing the object’s type. Objects of the same type share the same value.

- `amount` (integer)
  The amount (in the smallest currency unit) that transfers to your bank account or debit card.

- `application_fee` (string, nullable, expandable (can be expanded into an object with the `expand` request parameter))
  The application fee (if any) for the payout. [See the Connect documentation](https://docs.stripe.com/connect/instant-payouts.md#monetization-and-fees) for details.

- `application_fee_amount` (integer, nullable)
  The amount of the application fee (if any) requested for the payout. [See the Connect documentation](https://docs.stripe.com/connect/instant-payouts.md#monetization-and-fees) for details.

- `arrival_date` (timestamp)
  Date that you can expect the payout to arrive in the bank. This factors in delays to account for weekends or bank holidays.

- `automatic` (boolean)
  Returns `true` if the payout is created by an [automated payout schedule](https://docs.stripe.com/payouts.md#payout-schedule) and `false` if it’s [requested manually](https://docs.stripe.com/payouts.md#manual-payouts).

- `balance_transaction` (string, nullable, expandable (can be expanded into an object with the `expand` request parameter))
  ID of the balance transaction that describes the impact of this payout on your account balance.

- `created` (timestamp)
  Time at which the object was created. Measured in seconds since the Unix epoch.

- `currency` (enum)
  Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://docs.stripe.com/currencies.md).

- `description` (string, nullable)
  An arbitrary string attached to the object. Often useful for displaying to users.

- `destination` (string, nullable, expandable (can be expanded into an object with the `expand` request parameter))
  ID of the bank account or card the payout is sent to.

- `failure_balance_transaction` (string, nullable, expandable (can be expanded into an object with the `expand` request parameter))
  If the payout fails or cancels, this is the ID of the balance transaction that reverses the initial balance transaction and returns the funds from the failed payout back in your balance.

- `failure_code` (string, nullable)
  Error code that provides a reason for a payout failure, if available.

- `failure_message` (string, nullable)
  Message that provides the reason for a payout failure, if available.

- `livemode` (boolean)
  If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.

- `metadata` (map, nullable)
  Set of [key-value pairs](https://docs.stripe.com/api/metadata.md) that you can attach to an object. This can be useful for storing additional information about the object in a structured format.

- `method` (string)
  The method used to send this payout, which can be `standard` or `instant`. `instant` is supported for payouts to debit cards and bank accounts in certain countries. Learn more about [bank support for Instant Payouts](https://docs.stripe.com/payouts/instant-payouts-banks.md).

- `original_payout` (string, nullable, expandable (can be expanded into an object with the `expand` request parameter))
  If the payout reverses another, this is the ID of the original payout.

- `payout_method` (string, nullable)
  ID of the v2 FinancialAccount the funds are sent to.

- `reconciliation_status` (enum)
  If `completed`, you can use the [Balance Transactions API](https://docs.stripe.com/api/balance_transactions/list.md#balance_transaction_list-payout) to list all balance transactions that are paid out in this payout.
Possible enum values:
  - `completed`
    The Balance Transactions paid out in this payout. You can query it with the [Balance Transactions API](https://docs.stripe.com/api/balance_transactions/list.md#balance_transaction_list-payout).

  - `in_progress`
    You can query the Balance Transactions paid out in this payout soon.

  - `not_applicable`
    We don’t support listing Balance Transactions for this payout. We only support this for standard automatic payouts.

- `reversed_by` (string, nullable, expandable (can be expanded into an object with the `expand` request parameter))
  If the payout reverses, this is the ID of the payout that reverses this payout.

- `source_type` (string)
  The source balance this payout came from, which can be one of the following: `card`, `fpx`, or `bank_account`.

- `statement_descriptor` (string, nullable)
  Extra information about a payout that displays on the user’s bank statement.

- `status` (string)
  Current status of the payout: `paid`, `pending`, `in_transit`, `canceled` or `failed`. A payout is `pending` until it’s submitted to the bank, when it becomes `in_transit`. The status changes to `paid` if the transaction succeeds, or to `failed` or `canceled` (within 5 business days). Some payouts that fail might initially show as `paid`, then change to `failed`.

- [`trace_id`](https://docs.stripe.com/api/payouts/object.md?query=trace_id) (object, nullable)
  A value that generates from the beneficiary’s bank that allows users to track payouts with their bank. Banks might call this a “reference number” or something similar.

- `type` (enum)
  Can be `bank_account` or `card`.
Possible enum values:
  - `bank_account`
  - `card`
