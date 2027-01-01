> [Original Braintree page](https://developer.paypal.com/braintree/docs/reference/request/report/transaction-level-fees/python/) · Python · HTML recovery preview · 2026-12-26

# Report: Transaction Level Fees

##### Arguments

#### `date` · required, datetime

Date to request data for. Note that this corresponds with the  *disbursement*  date of each transaction, so the results will contain all transactions disbursed on this day.

#### `merchant_account_id` · str

The id of the merchant account to get data for. If not specified, the default merchant account is assumed.
