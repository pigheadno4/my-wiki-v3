> [Original Braintree page](https://developer.paypal.com/braintree/docs/reference/request/transaction/update-details/ruby/) · Ruby · HTML recovery preview · 2026-12-26

# Transaction: Update Details

##### Arguments

#### `transaction_id` · required, String

The unique transaction identifier. You can only update the details of transactions that have a status of submitted_for_settlement.

##### Additional Parameters

#### `:amount` · BigDecimal

The updated amount for the transaction. This value must be greater than 0, and must match the currency format of the merchant account.

#### `:descriptor`

*Dynamic descriptors are not enabled on all accounts by default. If you receive a [validation error](https://developer.paypal.com/braintree/docs/braintree/docs/reference/general/validation-errors/all) of `92203` or if your dynamic descriptors are not displaying as expected, please [contact us](https://developer.paypal.com/braintree/help?issue=updateDescriptor).*

Dynamic descriptors are sent on a per-transaction basis and define what will appear on your customers' credit card statements for a specific purchase. The clearer the description of your product, the less likely customers will issue chargebacks due to confusion or non-recognition.

See the dynamic descriptor [example](https://developer.paypal.com/braintree/docs/reference/request/transaction/sale#dynamic-descriptors) for additional information.

##### `:name` · String

The value in the business name field of a customer's statement. Company name/DBA section must be either 3, 7, or 12 characters and the product descriptor can be up to 18, 14, or 9 characters respectively (with an * in between for a total descriptor name of 22 characters).

##### `:phone` · String

The value in the phone number field of a customer's statement. Phone must be 10-14 characters and can only contain numbers, hyphens and parentheses.

##### `:url` · String

The value in the URL/web address field of a customer's statement. The URL must be 13 characters or shorter.

#### `:order_id` · String

Use this field to pass additional information about the transaction. On PayPal transactions, this field maps to the PayPal invoice number. PayPal invoice numbers must be unique in your PayPal business account. Maximum 255 characters or 127 for PayPal transactions.

#### `:risk_data`

Customer request information. Sent to processor to help verify transaction integrity.

##### `:customer_browser` · String

The User Agent field provided by the customer. 255 characters maximum.

##### `:customer_ip` · String

The customer's IP address.
