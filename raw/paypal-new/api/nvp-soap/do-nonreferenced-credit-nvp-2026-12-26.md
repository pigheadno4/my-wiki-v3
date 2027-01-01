<!-- Source URL: https://developer.paypal.com/api/nvp-soap/do-nonreferenced-credit-nvp.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: DoNonReferencedCredit API operation (NVP)
badges:
  - type: neutral
    text: API
---

# DoNonReferencedCredit API operation (NVP) (/api/nvp-soap/do-nonreferenced-credit-nvp)



> **Note:** **Important:** NVP/SOAP is a legacy integration method. We accept new integrations and support existing integrations, but there are newer solutions. If you're starting an integration, [we recommend our latest solutions](/).

Issues a credit to a card not referenced by the original transaction.

## DoNonReferencedCredit request message [#dononreferencedcredit-request-message]

### DoNonReferencedCredit request fields [#dononreferencedcredit-request-fields]

| Field                | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `METHOD`<br />       | *(Required)* Must be `DoNonReferencedCredit`.<br />                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `AMT`<br />          | *(Required)* Total of order, including shipping, handling, and tax. Amount = NetAmount + ShippingAmount + TaxAmount<br /> Character length and limitations: Value is typically a positive number that cannot exceed nine (9) digits in SOAP request/response for USD, CLP, or JPY or the [per transaction limit for the currency](/api/nvp-soap/currency-codes/). It includes no currency symbol. Most currencies require two decimal places. The decimal separator must be a period (`.`), and the optional thousands separator must be a comma (`,`). Some currencies do not allow decimals. For details, see the [currency codes page](/api/nvp-soap/currency-codes/). .<br />                                  |
| `NETAMT`<br />       | *(Optional)* Total amount of all items in this transaction.<br /> > **Note:** &#x2A;*Note:** The only valid currencies are AUD, CAD, EUR, GBP, JPY, and USD. Character length and limitations: Value is typically a positive number that cannot exceed nine (9) digits in SOAP request/response for USD, CLP, or JPY or the [per transaction limit for the currency](/api/nvp-soap/currency-codes/). It includes no currency symbol. Most currencies require two decimal places. The decimal separator must be a period (`.`), and the optional thousands separator must be a comma (`,`). Some currencies do not allow decimals. For details, see the [currency codes page](/api/nvp-soap/currency-codes/).<br /> |
| `TAXAMT`<br />       | *(Optional)* Sum of tax for all items in this order.<br /> > **Note:** &#x2A;*Note:** The only valid currencies are AUD, CAD, EUR, GBP, JPY, and USD. Character length and limitations: Value is typically a positive number that cannot exceed nine (9) digits in SOAP request/response for USD, CLP, or JPY or the [per transaction limit for the currency](/api/nvp-soap/currency-codes/). It includes no currency symbol. Most currencies require two decimal places. The decimal separator must be a period (`.`), and the optional thousands separator must be a comma (`,`). Some currencies do not allow decimals. For details, see the [currency codes page](/api/nvp-soap/currency-codes/).<br />        |
| `SHIPPINGAMT`<br />  | *(Optional)* Total shipping costs in this transaction.<br /> > **Note:** &#x2A;*Note:** The only valid currencies are AUD, CAD, EUR, GBP, JPY, and USD. Character length and limitations: Value is typically a positive number that cannot exceed nine (9) digits in SOAP request/response for USD, CLP, or JPY or the [per transaction limit for the currency](/api/nvp-soap/currency-codes/). It includes no currency symbol. Most currencies require two decimal places. The decimal separator must be a period (`.`), and the optional thousands separator must be a comma (`,`). Some currencies do not allow decimals. For details, see the [currency codes page](/api/nvp-soap/currency-codes/).<br />      |
| `NOTE`<br />         | *(Optional)* Field used by merchant to record why this credit was issued to a buyer. It is similar to a "memo" field (freeform text or string field).<br />                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `CURRENCYCODE`<br /> | *(Required)* [Currency code](/api/nvp-soap/currency-codes/) (default is USD).<br /> > **Note:** &#x2A;*Note:** The only valid currencies are `AUD`, `CAD`, `EUR`, `GBP`, `JPY`, and `USD`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |

### Credit card details type fields [#credit-card-details-type-fields]

| Field                  | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| ---------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `CREDITCARDTYPE`<br /> | *(Optional)* Type of credit card. For UK, only `Maestro`, `Mastercard`, `Discover`, and `Visa` are allowable. For Canada, only `Mastercard` and `Visa` are allowable and Interac debit cards are not supported. Value is:<br /> `Visa``Mastercard``Discover``Amex``JCB``Maestro`: See note. > **Note:** &#x2A;*Note:** If the credit card type is `Maestro`, you must set `CURRENCYCODE` to `GBP`. In addition, you must specify either `STARTDATE` or `ISSUENUMBER`. Character length and limitations: Up to 10 single-byte alphabetic characters<br /> |
| `ACCT`<br />           | *(Required)* Credit card number.<br /> Character length and limitations: Numeric characters only with no spaces or punctuation. The string must conform with modulo and length required by each credit card type.<br />                                                                                                                                                                                                                                                                                                                                  |
| `EXPDATE`<br />        | Credit card expiration date. This field is required if you are using recurring payments with direct payments.<br /> Character length and limitations: 6 single-byte alphanumeric characters, including leading zero, in the format MMYYYY<br />                                                                                                                                                                                                                                                                                                          |
| `CVV2`<br />           | Card Verification Value, version 2. Your Merchant Account settings determine whether this field is required. To comply with credit card processing regulations, you must not store this value after a transaction has been completed.<br /> Character length and limitations: For Visa, Mastercard, and Discover, the value is exactly 3 digits. For American Express, the value is exactly 4 digits.<br />                                                                                                                                              |
| `STARTDATE`<br />      | *(Optional)* Month and year that Maestro card was issued.<br /> Character length and limitations: Must be 6 digits, including leading zero, in the format MMYYYY<br />                                                                                                                                                                                                                                                                                                                                                                                   |
| `ISSUENUMBER`<br />    | *(Optional)* Issue number of Maestro card.<br /> Character length and limitations: 2 numeric digits maximum<br />                                                                                                                                                                                                                                                                                                                                                                                                                                        |

### Payer name type fields [#payer-name-type-fields]

| Field              | Description                                                                                               |
| ------------------ | --------------------------------------------------------------------------------------------------------- |
| `SALUTATION`<br /> | *(Optional)* Buyer's salutation.<br /> Character length and limitations: 20 single-byte characters<br />  |
| `FIRSTNAME`<br />  | *(Optional)* Buyer's first name.<br /> Character length and limitations: 64 double-byte characters<br />  |
| `MIDDLENAME`<br /> | *(Optional)* Buyer's middle name.<br /> Character length and limitations: 64 double-byte characters<br /> |
| `LASTNAME`<br />   | *(Optional)* Buyer's last name.<br /> Character length and limitations: 64 double-byte characters<br />   |
| `SUFFIX`<br />     | *(Optional)* Buyer's suffix.<br /> Character length and limitations: 12 single-byte characters<br />      |

### Payer information fields [#payer-information-fields]

| Field             | Description                                                                                                   |
| ----------------- | ------------------------------------------------------------------------------------------------------------- |
| `EMAIL`<br />     | *(Optional)* Email address of buyer.<br /> Character length and limitations: 127 single-byte characters<br /> |
| `FIRSTNAME`<br /> | *(Required)* Buyer's first name.<br /> Character length and limitations: 64 single-byte characters<br />      |
| `LASTNAME`<br />  | *(Required)* Buyer's last name.<br /> Character length and limitations: 64 single-byte characters<br />       |

### Address fields [#address-fields]

| Field                  | Description                                                                                                                             |
| ---------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| `STREET`<br />         | *(Required)* First street address.<br /> Character length and limitations: 100 single-byte characters<br />                             |
| `STREET2`<br />        | *(Optional)* Second street address.<br /> Character length and limitations: 100 single-byte characters<br />                            |
| `CITY`<br />           | *(Required)* Name of city.<br /> Character length and limitations: 40 single-byte characters<br />                                      |
| `STATE`<br />          | *(Required)* State or province.<br /> Character length and limitations: 40 single-byte characters<br />                                 |
| `COUNTRYCODE`<br />    | *(Required)* Country code.<br /> Character length and limitations: 2 single-byte characters<br />                                       |
| `ZIP`<br />            | *(Required)* US ZIP code or other country-specific postal code.<br /> Character length and limitations: 20 single-byte characters<br /> |
| `SHIPTOPHONENUM`<br /> | *(Optional)* Phone number.<br /> Character length and limitations: 20 single-byte characters<br />                                      |

## DoNonReferencedCredit response message [#dononreferencedcredit-response-message]

### DoNonReferencedCredit response fields [#dononreferencedcredit-response-fields]

| Field                 | Description                                                                                                                                                                                                        |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `TRANSACTIONID`<br /> | Unique identifier of a transaction.<br /> Character length and limitations: 17 characters. [Orders](/archive/paypal-payments-standard/admin/auth-capture#types-of-authorizations) transactions have 19 characters. |
| `CURRENCYCODE`<br />  | Currency code.<br /> > **Note:** &#x2A;*Note:** The only valid currencies are `AUD`, `CAD`, `EUR`, `GBP`, `JPY` and `USD`.                                                                                         |

## Additional information [#additional-information]

* [API error codes](/api/nvp-soap/errors/)
