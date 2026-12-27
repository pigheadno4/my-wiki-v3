<!-- Source URL: https://developer.paypal.com/api/rest/troubleshooting/rest_validation_error.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Invalid request or validation error
---

# Invalid request or validation error (/api/rest/troubleshooting/rest_validation_error)



The [Orders v2 API](/api/orders/v2/) returns the following issues under the INVALID\_REQUEST error name.

The [Payments v1 API](/api/deprecated/payments/v1) returns validation problems under a generic VALIDATION\_ERROR error name instead of the itemized issue codes on this page.

> **Info:** **Note:** If an issue persists or if you have further questions, reach out to
> [paypal-techsupport.com](https://www.paypal-techsupport.com).

## General causes [#general-causes]

Use this section if you're using the Payments v1 API, or if your Orders v2 error response doesn't include a specific issue code.

Cause

Missing or incorrect fields: Required fields are missing or contain
incorrect values.

Incorrect data types: Field values don't match the expected data
type.

Currency issues: The currency code isn't valid, or the amount
formatting is incorrect.

Malformed JSON: The request body isn't properly formatted as JSON.

Business rules: The transaction is blocked based on the account's
status or configuration.

API version conflicts: The request uses an incorrect or outdated
API version. Some validation rules change between versions.

Impact

The payment process is halted, preventing the buyer from finalizing
their purchase. This can lead to lost sales if the issue is not
resolved promptly.

Resolution

Review the error details: Check the error response from the API to
identify the exact field and issue.

Validate your data: Ensure all required fields are present, and
that each field contains valid data matching the expected format
and type.

Fix the data and retry: Update the request with correct data and
resend it.

## INVALID\_ARRAY\_MIN\_ITEMS [#invalid_array_min_items]

The Orders v2 API returns this error.

Cause

The number of items in an array parameter is too small. This can
happen when a required array field, such as purchase\_units,
is empty.

Impact

The payment process is halted, preventing the buyer from finalizing
their purchase. This can lead to lost sales if the issue is not
resolved promptly.

Resolution

Review the error details: Check the error response to identify the
array field that needs more items.

Add the required items: Include at least the minimum number of
items required for that field, then resend the request.

## INVALID\_PARAMETER\_SYNTAX [#invalid_parameter_syntax]

The Orders v2 API returns this error.

Cause

The value provided for a field doesn't match its required syntax or
format.

Impact

The payment process is halted, preventing the buyer from finalizing
their purchase. This can lead to lost sales if the issue is not
resolved promptly.

Resolution

Review the error details: Check the fields named in the error
response.

Correct the field syntax: Correct the value according to the regex
or format specified for that field. Refer to the API reference for
the expected format of each field.

The following fields return `INVALID_PARAMETER_SYNTAX` when their value doesn't match the required syntax or format:

* `application_context/locale`
* `payer/address/country_code`
* `payer/birth_date`
* `payer/email_address`
* `payer/payer_id`
* `payer/phone/phone_number/country_code`
* `payer/phone/phone_number/extension_number`
* `payer/phone/phone_number/national_number`
* `payment_source/paypal/experience_context/app_switch_preference/app_url`
* `payment_source/skrill/country_code`
* `payment_source/twint/country_code`
* `payment_source/wero/country_code`
* `purchase_units/0/amount/breakdown/discount/value`
* `purchase_units/0/amount/breakdown/handling/value`
* `purchase_units/0/amount/breakdown/item_total/value`
* `purchase_units/0/amount/breakdown/shipping/value`
* `purchase_units/0/amount/breakdown/shipping_discount/value`
* `purchase_units/0/amount/breakdown/tax_total/value`
* `purchase_units/0/amount/value`
* `purchase_units/0/items/0/tax/value`
* `purchase_units/0/items/1/unit_amount/value`
* `purchase_units/0/payee/display_data/business_email`
* `purchase_units/0/payee/email_address`
* `purchase_units/0/payee/merchant_id`
* `purchase_units/0/shipping/address/country_code`

## INVALID\_PARAMETER\_VALUE [#invalid_parameter_value]

The Orders v2 API returns this error.

Cause

The value of a field isn't valid, even though it matches the
field's expected format.

Impact

The payment process is halted, preventing the buyer from finalizing
their purchase. This can lead to lost sales if the issue is not
resolved promptly.

Resolution

Review the error details: Check the field named in the error
response and the reason the value isn't accepted.

Correct the value: Update the field with a supported or valid
value, then resend the request.

## INVALID\_STRING\_LENGTH [#invalid_string_length]

The Orders v2 API returns this error.

Cause

The value of a field is either too short or too long.

Impact

The payment process is halted, preventing the buyer from finalizing
their purchase. This can lead to lost sales if the issue is not
resolved promptly.

Resolution

Review the error details: Check the field named in the error
response for the minimum and maximum length allowed.

Adjust the value length: Update the field so its length falls
within the supported range, then resend the request.

## MISSING\_REQUIRED\_PARAMETER [#missing_required_parameter]

The Orders v2 API returns this error.

Cause

A required field or parameter is missing from the request.

Impact

The payment process is halted, preventing the buyer from finalizing
their purchase. This can lead to lost sales if the issue is not
resolved promptly.

Resolution

Review the error details: Check the error response to identify the
missing field.

Include the required field: Add the missing field or parameter with
a valid value, then resend the request.
