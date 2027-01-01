<!-- Source URL: https://developer.paypal.com/api/nvp-soap/bill-outstanding-amount-nvp.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: BillOutstandingAmount API operation (NVP)
badges:
  - type: neutral
    text: API
---

# BillOutstandingAmount API operation (NVP) (/api/nvp-soap/bill-outstanding-amount-nvp)



> **Note:** **Important:** NVP/SOAP is a legacy integration method. We accept new integrations and support existing integrations, but there are newer solutions. If you're starting an integration, [we recommend our latest solutions](/).

Bills the buyer for the outstanding balance associated with a recurring payments profile.

To bill the outstanding amount:

* The profile status must be active or suspended.

* The profile must have a non-zero outstanding balance.

* The amount of the payment cannot exceed the outstanding amount for the profile.

The `BillOutstandingAmount` call cannot be within 24 hours of a regularly scheduled payment for this profile.

> **Note:** **Note:** If another outstanding balance payment is already queued, an API error is returned.

IPN informs you about the success or failure of the outstanding payment. For Express Checkout-created profiles, the buyer receives an email notification of the payment.

## BillOutstandingAmount request message [#billoutstandingamount-request-message]

### BillOutstandingAmount request fields [#billoutstandingamount-request-fields]

| Field<br />       | Description<br />                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| ----------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `METHOD`<br />    | (Required) Must be `BillOutstandingAmount`.<br />                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `PROFILEID`<br /> | *(Required)* Recurring payments profile ID returned in the `CreateRecurringPaymentsProfile` response.<br />                   > **Note:** &#x2A;*Note:** The profile must have a status of either `Active` or `Suspended`.                  Character length and limitations: 14 single-byte alphanumeric characters. 19 character profile IDs are supported for compatibility with previous versions of the PayPal API.<br />                                                                                                                                                                                                                                                                                                                                                                  |
| `AMT`<br />       | *(Optional)* The amount to bill. The amount must be less than or equal to the current outstanding balance of the profile. If no value is specified, PayPal attempts to bill the entire outstanding balance amount.<br />                  Character length and limitations: Value is typically a positive number that cannot exceed nine (9) digits in SOAP request/response for USD, CLP, or JPY or the [per transaction limit for the currency](/api/nvp-soap/currency-codes/). It includes no currency symbol. Most currencies require two decimal places. The decimal separator must be a period (`.`), and the optional thousands separator must be a comma (`,`). Some currencies do not allow decimals. For details, see the [currency codes page](/api/nvp-soap/currency-codes/).<br /> |
| `NOTE`<br />      | *(Optional)* The reason for the non-scheduled payment. For Express Checkout-created profiles, this message is included in the email notification to the buyer for the non-scheduled payment transaction, and can also be seen by both you and the buyer on the Status History page of the PayPal account.<br />                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |

## BillOutstandingAmount response message [#billoutstandingamount-response-message]

### BillOutstandingAmount response fields [#billoutstandingamount-response-fields]

| Field<br />       | Description<br />                                                                                                                                                                                                            |
| ----------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `PROFILEID`<br /> | Recurring payments profile ID returned in the `CreateRecurringPaymentsProfile` response. An error is returned if the profile specified in the `BillOutstandingAmount` request has a status of `canceled` or `expired`.<br /> |

## Additional information [#additional-information]

* [API error codes](/api/nvp-soap/errors/)
