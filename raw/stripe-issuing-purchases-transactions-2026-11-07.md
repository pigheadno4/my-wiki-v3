<!-- Source URL: https://docs.stripe.com/issuing/purchases/transactions -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Issuing transactions

Learn how to use Issuing to handle transactions.

After an [authorization](https://docs.stripe.com/issuing/purchases/authorizations.md) is approved and is captured, the `status` on the authorization is set to `closed` and a [Transaction](https://docs.stripe.com/api.md#issuing_transaction_object) object is created. This normally happens within 24 hours; however hotels, airlines, and car rental companies are able to capture up to 31 days after authorization.

When an authorization is captured, two things happen.

- The `status` on the authorization is set to `closed`, releasing the purchase amount held by that authorization. A [balance transaction](https://docs.stripe.com/reports/balance-transaction-types.md) of type `issuing_authorization_release` is created to represent this.
- A new transaction object of type `capture` is created. The purchase amount is deducted from the [balance you’re using for Issuing](https://docs.stripe.com/issuing/funding/balance.md).

(See full diagram at https://docs.stripe.com/issuing/purchases/transactions)

```text
+----------------------------------------+
| Authorization                          |
+----------------------------------------+
| ID: iauth_123                          |
| status: closed                         |
| amount: 10 USD                         |
| transactions: ipi_123                  |
| balance_transactions: txn_123, txn_456 |
+----------------------------------------+

+------------------------------+
| Transaction                  |
+------------------------------+
| ID: ipi_123                  |
| type: capture                |
| amount: -10 USD              |
| authorization: iauth_123     |
| balance_transaction: txn_789 |
+------------------------------+

+----------------------------------+
| Balance Transaction              |
+----------------------------------+
| ID: txn_123                      |
| type: issuing_authorization_hold |
| amount: -10 USD                  |
+----------------------------------+

+-------------------------------------+
| Balance Transaction                 |
+-------------------------------------+
| ID: txn_456                         |
| type: issuing_authorization_release |
| amount: 10 USD                      |
+-------------------------------------+

+---------------------------+
| Balance Transaction       |
+---------------------------+
| ID: txn_789               |
| type: issuing_transaction |
| amount: -10 USD           |
+---------------------------+

[Authorization.transactions] --> [Transaction]
[Authorization.balance_transactions] --> [Balance Transaction]
[Authorization.balance_transactions] --> [Balance Transaction]
[Transaction.balance_transaction] --> [Balance Transaction]
```

[Spending controls](https://docs.stripe.com/issuing/controls/spending-controls.md), [real time authorization controls](https://docs.stripe.com/issuing/controls/real-time-authorizations.md), and card status (whether a card is active or not) don’t apply for capture. They can be used to determine whether authorizations are approved, but captures for approved authorizations always succeed.

## Handling other transactions

In addition to regular transactions, there are a few other cases that you should be ready to handle.

#### Refunds

Refunds are transactions with [type](https://docs.stripe.com/api/issuing/transactions/object.md#issuing_transaction_object-type) of `refund`.

When we create a transaction representing a refund or credit, we try to link it to the original payment authorization. Refunds aren’t necessarily tied to the original payment transaction or authorization, so linking them is an inexact science. As a result, we might link to an unrelated authorization or be unable to link to an authorization at all (for example, if the card is credited rather than refunded). In these cases, the [authorization](https://docs.stripe.com/api/issuing/transactions/object.md#issuing_transaction_object-authorization) field of the transaction is set to `null`, and the transaction won’t be linked to the authorization. We process all refunds and credits the same way, regardless of their linkage to a payment authorization.

> Refunds will still be processed and credited to you even if your card [status](https://docs.stripe.com/api/issuing/cards/object.md#issuing_card_object-status) is `inactive` or `canceled`.

### Standard refund example

```json
{
  "id": "ipi_1GTG10EEsyYlpYZ9VJn2xV3B",
  "object": "issuing.transaction",
  "amount": 100,
  "authorization": "iauth_1GBZQyEEsyYlpYZ9255L8GQC",
  "balance_transaction": null,
  "card": "{{CARD_ID}}",
  "cardholder": null,
  "created": 1585783834,
  "currency": "usd",
  "livemode": false,
  "merchant_amount": 100,
  "merchant_currency": "usd",
  "merchant_data": {
    "category": "taxicabs_limousines",
    "city": "San Francisco",
    "country": "US",
    "name": "Rocket Rides",
    "network_id": "1234567890",
    "postal_code": "94111",
    "state": "CA",
    "url": null
  },
  "metadata": {},
  "type": "refund"
}
```

### Refund reversals

In rare cases, a refund might need to be reversed. This typically occurs when duplicate refunds were processed and one needs to be reversed. Refund reversals are represented as transactions with [type](https://docs.stripe.com/api/issuing/transactions/object.md#issuing_transaction_object-type) set to `refund` and a negative [amount](https://docs.stripe.com/api/issuing/transactions/object.md#issuing_transaction_object-amount) field (the [amount](https://docs.stripe.com/api/issuing/transactions/object.md#issuing_transaction_object-amount) field is positive for standard refunds).

For example, if a merchant accidentally processes two refunds of 17.70 USD for the same transaction, the system creates a refund reversal transaction with an amount of -17.70 USD (or a similar amount, accounting for foreign exchange differences) to reverse one of the duplicate refunds.

```json
{
  "id": "ipi_1SftmD05sFo7Lo8prb0oyBgc",
  "object": "issuing.transaction",
  "amount": -1770,
  "authorization": "iauth_1GBZQyEEsyYlpYZ9255L8GQC",
  "balance_transaction": null,
  "card": "{{CARD_ID}}",
  "cardholder": null,
  "created": 1585783834,
  "currency": "usd",
  "livemode": false,
  "merchant_amount": -1770,
  "merchant_currency": "usd",
  "merchant_data": {
    "category": "taxicabs_limousines",
    "city": "San Francisco",
    "country": "US",
    "name": "Rocket Rides",
    "network_id": "1234567890",
    "postal_code": "94111",
    "state": "CA",
    "url": null
  },
  "metadata": {},
  "type": "refund"
}
```

### Testing refunds

To simulate the creation of a refund transaction, you can use the [Transaction Refund API](https://docs.stripe.com/api/issuing/transactions/test_mode_refund.md) in the Issuing test helpers.

```curl
curl -X POST https://api.stripe.com/v1/test_helpers/issuing/transactions/{{ISSUINGTRANSACTION_ID}}/refund \
  -u "<<YOUR_SECRET_KEY>>:"
```

To create a refund transaction that doesn’t link to an authorization, use the [Create Unlinked Refund API](https://docs.stripe.com/api/issuing/transactions/test_mode_create_unlinked_refund.md) in the Issuing test helpers.

```curl
curl https://api.stripe.com/v1/test_helpers/issuing/transactions/create_unlinked_refund \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "card={{ISSUINGCARD_ID}}" \
  -d amount=1000
```

#### Partial capture

Merchants can capture an amount that’s less than the authorized amount. As a result, a transaction might display an amount that’s lower than its linked authorization. In this case, the amount of funds held by Stripe for an authorization is the difference of the authorization amount and all linked capture transaction amounts.

### Testing

To simulate the capture of an authorization that’s below the authorized amount, you can use the [Authorization Capture API](https://docs.stripe.com/api/issuing/authorizations/test_mode_capture.md) in the Issuing test helpers.

```curl
curl https://api.stripe.com/v1/test_helpers/issuing/authorizations/{{ISSUINGAUTHORIZATION_ID}}/capture \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d capture_amount=1000
```

#### Over capture

Businesses in some [merchant categories](https://docs.stripe.com/issuing/categories.md) (including vehicle rentals, bars and restaurants, and ground transportation) won’t know the final transaction amount at the time of authorization. These businesses can authorize a card for an amount and then capture funds greater than that amount.

For example, a restaurant often authorizes a charge for the bill amount and then captures an amount that includes the tip. In this case, the authorized amount is a relatively close estimate of the amount to be captured. However, in a case such as ground transportation, the authorized amount is typically a minimal amount, whereas the captured amount reflects the actual transaction by the cardholder.

Sometimes the additional amount captured is excessive and could be the result of fraudulent behavior. It’s up to you (or your cardholder) to recognize when this is the case and [dispute](https://docs.stripe.com/issuing/purchases/disputes.md) illegitimate transactions. Because over capturing is often legitimate, you can’t block these transactions.

### Testing

To simulate the capture of an authorization above the authorized amount, you can use the [Authorization Capture API](https://docs.stripe.com/api/issuing/authorizations/test_mode_capture.md) in the Issuing test helpers.

```curl
curl https://api.stripe.com/v1/test_helpers/issuing/authorizations/{{ISSUINGAUTHORIZATION_ID}}/capture \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d capture_amount=1000
```

#### Multi capture

Certain [merchant categories](https://docs.stripe.com/issuing/categories.md) (including airlines, cruise lines, or railway merchants) might authorize a transaction, then capture funds multiple times. This situation might occur when you purchase multiple items that ship separately as they become available. This results in the creation of multiple `issuing_authorization.updated` [webhook events](https://docs.stripe.com/api/events/types.md#event_types-issuing_authorization.updated) and multiple [transactions](https://docs.stripe.com/api.md#issuing_transaction_object).

### Testing

To simulate the capture of an authorization multiple times, you can use the [Authorization Capture API](https://docs.stripe.com/api/issuing/authorizations/test_mode_capture.md) in the Issuing test helpers.

```curl
curl https://api.stripe.com/v1/test_helpers/issuing/authorizations/{{ISSUINGAUTHORIZATION_ID}}/capture \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d capture_amount=1000 \
  -d close_authorization=false
```

You can repeatedly capture the authorization while setting `close_authorization = false`. To close the authorization, either set the value to `true` or omit the parameter.

#### Force capture

Merchants might initiate a capture despite receiving a declined authorization, or even without an authorization. In either case, Stripe creates transaction objects, and we deduct the captured amount from your  Issuing balance  and send it to the merchant. If we didn’t receive an authorization request for the capture, the transaction objects won’t have a linked authorization object.

Sometimes these transactions correspond to legitimate purchases. In other cases, these transactions are unauthorized purchases or a result of fraudulent behavior. It’s up to you (or your cardholder) to recognize when this is the case and [dispute](https://docs.stripe.com/issuing/purchases/disputes.md) illegitimate transactions. Because some of these transactions are legitimate, you can’t block them.

An example of a legitimate transaction without an authorization is a payment on an airplane. The terminals used on airplanes are usually not connected to the internet. Purchases on flights aren’t able to create authorizations and instead create transactions that are sent after the plane lands.

```json
{
  "id": "ipi_1GTG10EEsyYlpYZ9VJn2xV3B",
  "object": "issuing.transaction",
  "amount": -100,
  "authorization": null,
  "balance_transaction": null,
  "card": "{{CARD_ID}}",
  "cardholder": null,
  "created": 1585783834,
  "currency": "usd",
  "livemode": false,
  "merchant_amount": -100,
  "merchant_currency": "usd",
  "merchant_data": {
    "category": "airlines_air_carriers",
    "city": "San Francisco",
    "country": "US",
    "name": "Rocket Rides",
    "network_id": "1234567890",
    "postal_code": "94111",
    "state": "CA",
    "url": null
  },
  "metadata": {},
  "type": "capture"
}
```

### Testing

To simulate the creation of a force capture, you can use the [Transaction Create Force Capture API](https://docs.stripe.com/api/issuing/transactions/test_mode_create_force_capture.md) in the Issuing test helpers.

```curl
curl https://api.stripe.com/v1/test_helpers/issuing/transactions/create_force_capture \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "card={{ISSUINGCARD_ID}}" \
  -d amount=100
```

## Transactions

Transactions captured on or refunded to a [FinancialAccount](https://docs.stripe.com/api/treasury/financial_accounts.md) also have a corresponding [ReceivedDebit](https://docs.stripe.com/treasury/connect/legacy/v1/moving-money/out-of/received-debits.md) or [ReceivedCredit](https://docs.stripe.com/treasury/connect/legacy/v1/moving-money/into/received-credits.md) linked under the [treasury](https://docs.stripe.com/api/issuing/transactions/object.md#issuing_transaction_object-treasury) field.

#### Capture/ReceivedDebit

```json
{
  "id": "ipi_1GTG10EEsyYlpYZ9VJn2xV3B",
  "object": "issuing.transaction",
  "type": "capture",
  "treasury": {
    "received_debit": "rd_1KsVPhACgxNDEoMCiKgN6Fm4"
  }
}
```

#### Refund / ReceivedCredit

```json
{
  "id": "ipi_1KsZDkACgxNDEoMCiTUeOVGE",
  "object": "issuing.transaction",
  "type": "refund",
  "treasury": {
    "received_credit": "rc_1KsZDlACgxNDEoMCLbv2O2PP"
  }
}
```

The balance impact these captures and refunds have on FinancialAccounts is reflected on [Transactions](https://docs.stripe.com/api/treasury/transactions.md). There are no [BalanceTransactions](https://docs.stripe.com/api/balance_transactions.md).
