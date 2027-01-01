<!-- Source URL: https://docs.stripe.com/api/v2/money-management/outbound-payments/create -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Create an Outbound Payment

Creates an OutboundPayment.

## Request

```curl
curl -X POST https://api.stripe.com/v2/money_management/outbound_payments \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.endive" \
  --json '{
    "from": {
        "financial_account": "{{FINANCIAL_ACCOUNT_ID}}",
        "currency": "usd"
    },
    "to": {
        "recipient": "{{ACCOUNT_ID}}",
        "payout_method": "{{PAYOUT_METHOD_ID}}",
        "currency": "usd"
    },
    "amount": {
        "value": 1000,
        "currency": "usd"
    },
    "description": "Streamer earnings"
  }'
```

### Response

```json
{
  "id": "obp_test_65OAfT9tVl3u223h0he16NybHIZ4SQ3LORe4rpuNGDIKCO",
  "object": "v2.money_management.outbound_payment",
  "amount": {
    "value": 1000,
    "currency": "usd"
  },
  "from": {
    "debited": {
      "value": 1000,
      "currency": "usd"
    },
    "financial_account": "fa_test_65NybHaQx7KJxDc22rZ16NybHIZ4SQ3LORe4rpuNGDIXEO"
  },
  "to": {
    "credited": {
      "value": 1000,
      "currency": "usd"
    },
    "recipient": "acct_1Nv0FGQ9RKHgCVdK",
    "payout_method": "usba_test_61Nyd9YFBVUzLyxXZ16Nyc6oZ4SQv89ZZAqvHiCEC9VQ"
  },
  "delivery_options": {
    "bank_account": "automatic"
  },
  "statement_descriptor": "Payment for streaming",
  "cancelable": true,
  "description": "Streamer earnings",
  "status": "processing",
  "status_transitions": {},
  "receipt_url": "https://payments.stripe.com/transaction_receipt/CCMaIwohd2tzcF90ZXN0XzZOeWJISVo0U1EzTE9SZTRycHVOR0RJKOPfpqIGMgZn4xRNQi06oQGUu_fPQJBHgptVXysoOIKNwdFbokEtoKYNk662ox8FRx8ldoJpnlZyFXloJjMW5AQ5dqSks8HidH5PkHyYO91-dYHRZ8kj93mfh2l_efexFDN6EmiZj21RiNDALXuagy2MHFmfrkh6ZiAnjp-MOgqg8IM1RA5Ry5IDL-21Xiair1jWxuVJb3inbrbntL3nk6yjUtXcd_QLofG-Sj2Yz9-NEA",
  "created": "2023-04-26T23:12:35.952Z",
  "expected_arrival_date": "2023-04-28T00:00:00Z",
  "recipient_notification": {
    "setting": "configured"
  },
  "livemode": false
}
```

## Parameters

- [`amount`](https://docs.stripe.com/api/v2/money-management/outbound-payments/create.md?query=amount) (object, required)
  The requested amount and currency for the OutboundPayment.

- [`from`](https://docs.stripe.com/api/v2/money-management/outbound-payments/create.md?query=from) (object, required)
  From which FinancialAccount and BalanceType to pull funds from.

- [`to`](https://docs.stripe.com/api/v2/money-management/outbound-payments/create.md?query=to) (object, required)
  To which payout method to send the OutboundPayment.

- `description` (string, optional)
  An arbitrary string attached to the OutboundPayment. Often useful for displaying to users.

- `metadata` (map, optional)
  Set of key-value pairs that you can attach to an object. This can be useful for storing additional information about the object in a structured format.

- [`recipient_notification`](https://docs.stripe.com/api/v2/money-management/outbound-payments/create.md?query=recipient_notification) (object, optional)
  Details about the notification settings for the OutboundPayment recipient.

- `recipient_verification` (string, optional)
  The ID of the RecipientVerification for this OutboundPayment. Required where recipient-name verification is mandated before creating an OutboundPayment.

- `statement_descriptor` (string, optional)
  The description that appears on the receiving end for an OutboundPayment (for example, on a bank statement). Must be between 3 and 22 characters long for most payout methods (500 for FinancialAccount payout methods), and not contain profanity.

## Returns

Returns an [Outbound Payment object](https://docs.stripe.com/api/v2/money-management/outbound-payments/object.md).

## Error Codes

| HTTP status code | Code | Description |
| --- | --- | --- |
| 400 | account_not_configured_as_recipient | Error returned when the recipient account in the OutboundPayment request is not configured as a recipient. |
| 400 | amount_too_large_for_payout_method | Error returned when the specified amount exceeds the payout method’s amount limits. |
| 400 | amount_too_large_for_preferred_networks | Error returned when the amount is too large for the requested preferred_networks. |
| 400 | amount_too_large_for_selected_delivery_option | Error returned when user selected a delivery option but the specified amount exceeds the method limits. |
| 400 | approvals_cannot_be_only_approver_of_own_request | This error is thrown when a user is the only approver for their own request. |
| 400 | blocked_payout_method | Returned when a payout method is blocked by Stripe. |
| 400 | business_network_profile_hidden | The authenticated party’s Stripe profile is hidden. |
| 400 | business_network_profile_not_found | The authenticated party does not have a Stripe network profile. |
| 400 | card_payout_method_not_supported | Error returned when the provided Card payout method is not eligible for outbound payment or outbound transfer. |
| 400 | cop_not_accepted | Error returned when the Confirmation of Payee is not accepted. |
| 400 | currency_required | Error returned when an OutboundPayment is created without a destination currency specified, no payout method is specified, and the recipient has more than one currency default pair set. |
| 400 | default_payout_method_config_not_found | Error returned when a payout method is not provided in the OutboundPayment request and the recipient account does not have a default payout method. |
| 400 | delivery_option_not_available | Error returned when real time rails are undergoing downtime. |
| 400 | delivery_option_not_supported | Error returned when the selected delivery option is not supported for the payout method. |
| 400 | financial_account_capability_not_enabled | Error thrown when attempting to add currencies that require capabilities that are not enabled. |
| 400 | financial_account_capability_restricted | Error thrown when attempting to add currencies that require capabilities that are restricted. |
| 400 | financial_account_operation_unsupported_for_property | Operation not supported on Financial Accounts with this type and property. |
| 400 | financial_account_operation_unsupported_for_type | Operation not supported on Financial Accounts with this type. |
| 400 | financial_address_creation_required | Error returned when there is no active financial address required for GB and EU OBPs or OBTs. |
| 400 | from_balance_unsupported_currency | Error returned when the balance type in the OutboundPayment/OutboundTransfer request does not support the provided currency. |
| 400 | fx_quote_expired | Error returned when rate locking in the used OBPQ is expired. |
| 400 | incompatible_delivery_options | Error returned when the delivery option type and speed chosen is incompatible. |
| 400 | insufficient_funds | Error returned when the balance of provided financial account and balance type in the OutboundPayment/OutboundTransfer request does not have enough funds. |
| 400 | invalid_outbound_flow | Error returned when the outbound flow is invalid. |
| 400 | invalid_payout_method_country | Error returned when the payout method country does not match the recipient account country. |
| 400 | invalid_payout_method_options | Error returned when payout method options do not match the supplied payout method type. |
| 400 | large_rate_drift | Error returned when the FX rate drift beyond threshold. |
| 400 | network_not_supported_for_payout_method | Error returned when the requested networks are not supported for the provided payout method. |
| 400 | no_suitable_delivery_options_for_large_amount | Error returned when user does not specify the delivery option or provides automatic, and the amount exceeds all the possible delivery options for this payout method. |
| 400 | outbound_flow_from_closed_financial_account_not_supported | The user attempts to create an outbound flow from a closed Financial Account. |
| 400 | outbound_flow_from_closed_financial_account_unsupported | The user attempts to create an outbound flow from a closed Financial Account. |
| 400 | outbound_flow_unsupported_country | Error returned when the payout method country is not supported for the outbound payment. |
| 400 | outbound_flow_unsupported_currency | Error returned when the payout method supported currencies are not supported for this outbound flow. |
| 400 | outbound_payment_amount_limit_exceeded | Error returned when the OutboundPayment would exceed a sending limit on your account. |
| 400 | outbound_payment_cannot_be_processed | Error returned when the OutboundPayment cannot be processed due to a Stripe review rejection. |
| 400 | outbound_payment_check_recipient_name_too_long | Error returned when the check recipient name is too long. |
| 400 | outbound_payment_ineligible_recipient_address | Error returned when the recipient’s address is invalid. |
| 400 | outbound_payment_invalid_check_attachment | Error returned when the check attachment is invalid. |
| 400 | outbound_payment_invalid_check_signature | Error returned when the check signature is invalid. |
| 400 | outbound_payment_invalid_paper_check_attachment | Error returned when the paper check attachment is invalid. |
| 400 | outbound_payment_invalid_paper_check_signature | Error returned when the paper check signature is invalid. |
| 400 | outbound_payment_memo_restricted_term | Error returned when the paper check outbound payment’s memo contains restricted words. |
| 400 | outbound_payment_not_allowed | Error returned when the user is not allowed to make this OutboundPayment request. |
| 400 | outbound_payment_paper_check_recipient_name_too_long | Error returned when the paper check recipient name is too long. |
| 400 | outbound_payment_quote_mismatch | Error returned when key money movement fields on outbound payment quote creation request don’t match outbound payment creation request, including from, to, amount and delivery_options. |
| 400 | outbound_payment_quote_missing | Error returned when outbound payment quote is missing for CBPs that requires fee and amount estimates prior to OBP initiation. |
| 400 | outbound_payment_recipient_verification_already_consumed | Error returned when the provided recipient verification has been used for another payment. |
| 400 | outbound_payment_recipient_verification_awaiting_acknowledgement | Error returned when provided recipient verification has not been acknowledged. |
| 400 | outbound_payment_recipient_verification_expired | Error returned when provided recipient verification is expired. |
| 400 | outbound_payment_recipient_verification_missing | Error returned when recipient verification is missing for OBPs which requires recipient verification prior to OBP initiation. |
| 400 | outbound_payment_recipient_verification_payout_method_mismatch | Error returned when payout method on recipient verification creation request don’t match outbound payment creation request. |
| 400 | outbound_payment_recipient_verification_recipient_mismatch | Error returned when recipient on recipient verification creation request don’t match outbound payment creation request. |
| 400 | outbound_payment_recipient_verification_recipient_name_outdated | Error returned when the recipient account name of the recipient verification no longer matches the verified name. |
| 400 | outbound_payment_requires_payout_intent | Error returned when an outbound payment requires upfront fee and FX disclosure, and a Payout Intent with an FX Quote is available to review them before confirming the payment. |
| 400 | payout_method_archived | Error returned when the payout method in the OutboundPayment/OutboundTransfer request is archived and invalid. |
| 400 | payout_method_disabled | Error returned when the payout method in the OutboundPayment/OutboundTransfer request is disabled and needs to be enabled via OutboundSetupIntent. |
| 400 | payout_method_expired | Error returned when the provided payout method is expired. |
| 400 | payout_method_unsupported_currency | Error returned when the payout method does not support the request’s payout method currency. |
| 400 | payout_method_unusable | Returned if the payout method used for the outbound payment is based on a tokenized account number that is no longer transactable. |
| 400 | pending_financial_account | Error returned when the source financial account is in a pending state and not yet active. |
| 400 | preferred_networks_not_available | Error returned when the requested network is temporarily unavailable. |
| 400 | recipient_amount_limit_exceeded | Error returned when the recipient’s recent total amount in outbound payments has exceeded its limit. |
| 400 | recipient_capability_not_active | Error returned when recipient does not have the active capabilities required to receive funds from this request. |
| 400 | recipient_count_limit_exceeded | Error returned when the recipient’s recent outbound payment count has exceeded its limit. |
| 400 | recipient_email_does_not_exist | Error returned when the user enables notifications in the OutboundPayment request, but an email is not set up on the recipient account. |
| 400 | recipient_feature_not_active | Error returned when recipient does not have the active features required to receive funds from this OutboundPayment request. |
| 400 | recipient_feature_not_active_for_suitable_delivery_option | Error returned when user does not specify the delivery option or provides automatic, and recipient feature is not active for suitable delivery option. |
| 400 | storer_capability_missing | The required storer capabilities are missing. |
| 400 | storer_capability_not_active | The required storer capabilities are not active. |
| 400 | submission_not_supported | Error returned when an unsupported ACH submission value is provided. |
| 400 | transaction_limit_exceeded | Error returned when the OutboundPayment/OutboundTransfer would exceed a sending limit on your account. |
| 400 | unsupported_currency | The currency is not supported for Financial Accounts. |
| 400 | unsupported_operation_with_managed_financial_account | Creation of an object is not allowed with a managed account. |
| 400 | unsupported_parameter_delivery_options | Error returned when delivery_options and payout_method_options are both specified (mutually exclusive). |
| 403 | approval_required | This error is thrown when an operation requires approval. |
| 403 | approvals_request_blocked | This error is thrown when an approval rule blocks a request. |
| 403 | business_network_insufficient_permissions | The authenticated party does not have sufficient permissions. |
| 403 | hitl_confirmation_required | The requester must confirm the operation in the Dashboard before it can execute. |
| 404 | from_balance_type_not_found | Deprecated. Error returned when balance type of provided financial account in the OutboundPayment/OutboundTransfer request cannot be identified. |
| 404 | from_financial_account_not_found | Error returned when financial account in the OutboundPayment/OutboundTransfer request cannot be identified. |
| 404 | outbound_payment_recipient_verification_not_found | Error returned when the provided recipient verification cannot be identified. |
| 404 | payout_method_invalid | Error returned when the payout method in the OutboundPayment/OutboundTransfer request cannot be identified. |
| 404 | to_recipient_not_found | Error returned when the recipient account in the OutboundPayment request cannot be identified. |
| 409 | approvals_conflicting_approval_request_exists | This error is thrown when a conflicting approval request already exists. |
| 409 | idempotency_conflict | An idempotent retry results in resource conflicts. |
| 409 | idempotency_error | An idempotent retry occurred with different request parameters. |
