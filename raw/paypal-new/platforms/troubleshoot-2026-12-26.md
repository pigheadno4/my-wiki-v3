<!-- Source URL: https://developer.paypal.com/platforms/troubleshoot.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Troubleshoot PayPal Complete Payments integrations
description: Resolve common integration and live account issues. Contact your
  PayPal representative for support during testing and the first 30 days after
  going live.
badges:
  - type: neutral
    text: JavaScript SDK v5
  - type: success
    text: ADVANCED
---

# Troubleshoot PayPal Complete Payments integrations (/platforms/troubleshoot)



Find solutions to common issues partners encounter when they integrate PayPal Complete Payments (PPCP).

## Integration issues [#integration-issues]

Use the following solutions to resolve issues that occur while you build and test your integration.

### `TRANSACTION_REFUSED`: Seller onboarding is incomplete [#transaction_refused-seller-onboarding-is-incomplete]

To authorize an order with `intent=auth`, the seller needs to complete onboarding and grant your app permission.

### The Partner Referrals API returns "Something went wrong" [#the-partner-referrals-api-returns-something-went-wrong]

The `third_party_details` body in the Partner Referrals API has a 10-value limit. Remove values until the object contains 10 or fewer.

### `NOT_AUTHORIZED` returns from the Orders v2 API [#not_authorized-returns-from-the-orders-v2-api]

The `NOT_AUTHORIZED` error indicates that the `PayPal-Auth-Assertion` header is missing. Add a JSON Web Token (JWT) to the header.

This error can also occur when a partner issues a refund in the sandbox.

#### Construct a JWT [#construct-a-jwt]

You can use a signed or unsigned JWT. PayPal recommends an unsigned JWT for simplicity, because the information you pass in the JWT is not sensitive data.

A JWT consists of three parts:

1. **Header:** Identifies the algorithm that generated the signature. Because PayPal recommends an unsigned JWT, pass `none` as the algorithm.

2. **Payload:** Defines a set of claims, or statements, about an entity. For the `PayPal-Auth-Assertion` header, the entity is the seller. The payload can contain `iss`, which identifies the third party that calls the API, and either `email` or `payer_id` to identify the seller that the call is for.

3. **Signature:** Validates the token and consists of the encoded header, the encoded payload, a secret, and the algorithm. Because PayPal recommends an unsigned JWT, pass an empty string for the signature.

> **Note:** **Note:** Because a seller's email address can change, PayPal recommends using `payer_id` to specify a seller.

### Add a BN code when using the JavaScript SDK [#add-a-bn-code-when-using-the-javascript-sdk]

The JavaScript SDK has no header for the BN code (`PayPal-Partner-Attribution-Id`). Include the BN code with the `data-partner-attribution-id` attribute in the SDK script:

```html lineNumbers
<script src="https://www.paypal.com/sdk/js?client-id=CLIENT_ID&currency=USD" data-sdk-integration-source="button-factory" data-partner-attribution-id="BN_CODE"></script>
```

### `USER_BUSINESS_ERROR` or `NOT_AUTHORIZED` in sandbox [#user_business_error-or-not_authorized-in-sandbox]

These errors can occur when a sandbox request uses a live merchant ID. Use a merchant ID from the sandbox environment.

### Can't go live without line-item details [#cant-go-live-without-line-item-details]

PayPal requires line-item details for compliance review. Include them in the body of your Orders v2 API request, as shown in the following code sample. PayPal's compliance team uses them to review products bought or sold for potential Acceptable Use Policy violations.

```json lineNumbers
{
  "application_context": {
    "return_url": "http://localhost:5000/",
    "cancel_url": "http://localhost:5000/",
    "shipping_preference": "NO_SHIPPING"
  },
  "intent": "CAPTURE",
  "purchase_units": [
    {
      "custom_id": "Up to 127 characters can go here!",
      "payee": {
        "merchant_id": "ABCD12345ABCD"
      },
      "soft_descriptor": "1234567890123456789012",
      "items": [
        {
          "name": "A good of unspecified category.",
          "quantity": 1,
          "unit_amount": {
            "currency_code": "USD",
            "value": 3.14
          }
        }
      ],
      "amount": {
        "currency_code": "USD",
        "value": 3.14,
        "breakdown": {
          "item_total": {
            "currency_code": "USD",
            "value": 3.14
          }
        }
      }
    }
  ]
}
```

### Seller status messages [#seller-status-messages]

Show the following messages based on the seller's status.

If `primary_email_confirmed` is `false`, show this message:

"Attention: Please confirm your email address on [https://www.paypal.com/businessprofile/settings](https://www.paypal.com/businessprofile/settings) in order to receive payments! You currently cannot receive payments."

If `payments_receivable` is `false`, show this message:

"Attention: You currently cannot receive payments due to restriction on your PayPal account."

When a seller disconnects, show this disclaimer:

"Disconnecting your PayPal account will prevent you from offering PayPal services and products on your website. Do you wish to continue?"

## Live account issues [#live-account-issues]

Use the following solutions to resolve issues with your live account.

### Webhook not received [#webhook-not-received]

Allowlist the following PayPal webhook server IP addresses:

```text lineNumbers
§ 173.0.80.0/20 § 64.4.240.0/21 § 64.4.248.0/22 § 66.211.168.0/22 § 91.243.72.0/23
```

### Payments not received or pending [#payments-not-received-or-pending]

Sellers need to verify their PayPal account.

### Requests are rate limited [#requests-are-rate-limited]

Email your technical account manager (TAM) or open a ticket with merchant technical support (MTS). Include the IP addresses or IP ranges to allowlist in the email.

## For additional questions [#for-additional-questions]

Contact your PayPal representative with additional questions. Your representative supports you from testing until 30 days after you go live.

After 30 days, contact MTS for any issues. If you're not working with a PayPal representative on the integration, complete the [platform information form](/platforms/overview#tell-us-about-your-platform) to become an approved partner. A PayPal representative contacts you shortly.

### Log an MTS ticket [#log-an-mts-ticket]

Log an MTS ticket if you have additional questions.

To submit a ticket to MTS, go to [PayPal Support](https://www.paypal-support.com/) and select **Log in**.

If you haven't created an account since October 23, 2018, see [Create a merchant technical support account](https://www.paypal-support.com/s/login/SelfRegister?language=en_US).

PayPal's technical support system requires a separate account to submit support requests or questions. Accounts created for the previous system don't carry over, so create a new account to log support requests. Go to [PayPal Support](https://www.paypal-support.com/s/?language=en_US) to create your account.

If your organization permits shared logins, PayPal suggests one shared login to the system. Otherwise, create an account for each person. Use an email address that is externally available so you can connect it to a distribution list. Enter your on-call phone number or first point of contact number.

If you have an account, fill in the form with these steps:

1. Select **Log in** at the top right corner of the page.

2. There are two options: **Login with PayPal** or **Merchant Technical Support Login**. Use the **Merchant Technical Support** option. During account creation, if your organization permits it, you can share the login with multiple people in your organization to log support requests.

3. After you log in, you see the following:

   * Select **Contact Us** to log a ticket.

   * 2 completed sales. Include all the API calls, order IDs, and debug IDs for your flow.

   * 1 refund. This is mandatory if you're using delayed disbursement.

   * 1 completed sale using a billing agreement ID. This is mandatory if you're using billing agreements.

Complete the fields in the following table.

> **Warning:** **Important:** To get priority support, include the primary email address associated with your seller account in the form when you create the issue. An incorrect email address affects how PayPal's system prioritizes the ticket. If more than one account is affected, use the email address of the most significant account to get the highest priority.

| Field                               | What to enter                                                                                                                                                                                |
| ----------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Product selector                    | Select PayPal.                                                                                                                                                                               |
| Email address                       | Use the primary email address associated with the PayPal account.                                                                                                                            |
| Subject & Description               | Enter the details of the issue or request. Provide as much information as possible, including the research you have done to resolve the issue.                                               |
| Percentage of transactions impacted | Select the percentage of transactions that the issue affects. If you enter the primary email for the account in the email address field, this value doesn't lower the priority of the issue. |
| Urgency of the request              | Select the level of urgency. If you enter the primary email for the account in the email address field, this value doesn't lower the priority of the issue.                                  |
| Product you are contacting us about | Select from the drop-down menu. **Express Checkout** is the same as PayPal Checkout.                                                                                                         |
| Environment                         | Select **Production** (live) or **Sandbox**.                                                                                                                                                 |
| Shopping Cart                       | Indicate whether your integration uses a shopping cart.                                                                                                                                      |
| Case Collaborators                  | Enter the email addresses of your enterprise account manager and technical account manager, separated by a semicolon, to notify them about the issue.                                        |
| Technical Support Identifiers       | Provide log data here or in the description field. Don't send any API password information.                                                                                                  |
| Upload Attachments                  | Add attachments, such as screenshots or source code.                                                                                                                                         |
