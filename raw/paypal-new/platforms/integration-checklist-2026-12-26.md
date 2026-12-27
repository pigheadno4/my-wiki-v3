<!-- Source URL: https://developer.paypal.com/platforms/integration-checklist.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Integration checklist
description: Record API calls, transaction and debug IDs, sandbox details,
  videos, and questionnaire answers to send to your PayPal representative before
  you go live.
badges:
  - type: success
    text: CHECKLIST
---

# Integration checklist (/platforms/integration-checklist)



Complete this checklist to prepare for your live integration. Have the completed checklist ready before you contact a PayPal representative to go live.

This checklist includes:

* API calls
* Transaction IDs and debug IDs
* Sandbox account
* Video recordings
* Integration questionnaire
* Contact your PayPal representative

> **Info:** **Important:** Create a separate .txt file for API calls. Put the remaining checklist items in another .txt file. Send both files to your PayPal representative when you complete all checklist items.

## Create the API calls file [#create-the-api-calls-file]

Create a .txt file named `API_Calls`. For each API call in your solution, copy the following template and complete it.

### API calls [#api-calls]

```text
Title of Call:
(The title with the name of the API call, such as "Create Partner Referral Link" or "Get MerchantID from TrackingID".)

HTTP Request:
(The HTTP request that includes headers and parameters in this call.)

HTTP Response:
(The HTTP response received from the call.)
```

## Create the integration checklist file [#create-the-integration-checklist-file]

Create a .txt file named `Integration_Checklist`. Copy the text under each of the following headings and record your responses.

### Transaction IDs and debug IDs [#transaction-ids-and-debug-ids]

Record the test transaction IDs and debug IDs from the PayPal sandbox for:

* 2 completed sales. Include all the API calls, order IDs, and debug IDs for your flow.
  * Sale 1 order IDs:
  * Sale 1 debug IDs:
  * Sale 2 order IDs:
  * Sale 2 debug IDs:
* 1 refund. This is mandatory if you're using delayed disbursement.
  * Order IDs:
  * Debug IDs:
* 1 completed sale using a billing agreement ID. This is mandatory if you are using billing agreements.
  * Order IDs:
  * Debug IDs:

### Sandbox account [#sandbox-account]

Record the following sandbox information:

* Email address (sandbox REST App):
* Client ID (sandbox REST App):
* Webhooks (subscribed to):

### Video recordings [#video-recordings]

Add links to your recordings for each of the following scenarios:

* The steps a new seller would take to link their PayPal account to your platform and begin accepting payments.
  * Links:
* The process a buyer would then take to purchase items from that seller (multiple items if applicable).
  * Links:
* An example of each checkout method that your integration uses, such as the PayPal button, guest checkout, unbranded checkout, or billing agreements if applicable.
  * Links:
* A declined payment scenario. See [Simulate negative responses](/negative-testing/request-headers/) with request headers.
  * Links:
* Any tools or dashboards available to your sellers such as refunds, transaction dashboards, and unlinking accounts.
  * Links:

### Integration questionnaire [#integration-questionnaire]

Answer the questions in the following sections and include screenshots when available.

### Seller onboarding [#seller-onboarding]

1. Are you using the Partner Referrals API to onboard sellers?

   Answer:

2. If you are not using the Partner Referrals API, what method do you use to connect sellers to your platform?

   Answer:

3. What do you submit as the `product_name` when you generate an onboarding referral link?

   Answer:

4. Do you pass the following features when you generate an onboarding referral link?

   * `PAYMENT`
   * `REFUND`
   * `PARTNER_FEE`: Required if you use partner fees.
   * `DELAY_FUNDS_DISBURSEMENT`: Required if you use delayed disbursement.
   * `READ_SELLER_DISPUTE`: Required if you use the Disputes API.
   * `UPDATE_SELLER_DISPUTE`: Required if you use the Disputes API.
   * `ACCESS_MERCHANT_INFORMATION`: Required to access the seller's email, currency code, and country code.

   Answer:

5. Before you enable payments for a seller, do you send a `GET` request to `/v1/customer/partners/{partner_id}/merchant-integrations/{merchant_id}` to confirm that:

   * The `payments_receivable` flag is `true`.
   * The `primary_email_confirmed` flag is `true`.
   * The `oauth_third_party` field is not blank and has the set of third-party permissions that correspond with the required features in the previous question.

   Answer:

6. If you set `product_name` to `PPCP`, do you confirm that `vetting_status` is `SUBSCRIBED` and enable advanced card processing based on `CUSTOM_CARD_PROCESSING` capabilities? In the sandbox environment, `vetting_status` is `SUBSCRIBED` by default, but confirm this flag.

   Answer:

### Buyer checkout [#buyer-checkout]

1. Do you use the JavaScript SDK for the following:

   * Render a PayPal-branded button
   * Handle the buyer checkout experience
   * For payment buttons on the seller's product pages, set the layout to `horizontal`, size to `responsive`, and label to `buynow` in the button's style attributes
   * For payment buttons on the seller's cart or checkout page, set the layout to `vertical` and size to `responsive` in the button's style attributes

   Answer:

2. Do you wait to send the Create Order request until after the buyer selects the PayPal Checkout button?

   Answer:

3. Do you pass individual line-item details in the Create Order request?

   Answer:

4. Are you able to process a successful payment?

   Answer:

5. If you are using delayed disbursement, are you able to issue a refund?

   Answer:

6. Do you pass your BN code, which is the `PayPal-Partner-Attribution-Id` header, to PayPal with each payment?

   Answer:

7. Have you capitalized both Ps in PayPal wherever it appears?

   Answer:

8. Does your checkout button or payment selection take buyers directly to PayPal without any steps in between?

   Answer:

9. If an order does not require any shipping information, such as digital products or services:

   * Use `NO_SHIPPING` in the Create Order request to hide the shipping information on the PayPal review page. This is required when you charge the customer immediately after returning to your platform.
   * Set `application_context` > `user_action` to `PAY_NOW` and `commit` to `true`. This is required when the final amount of an order changes after the buyer selects shipping information at PayPal.
   * Set `application_context` > `user_action` to `CONTINUE`. In the same scenario, show PayPal as the payment method and show the shipping address information on pages after PayPal.

   Answer:

10. When a capture attempt returns an `INSTRUMENT_DECLINED` error, do you restart the payment so the buyer can select another funding source?

    Answer:

11. Does your checkout work across major browsers on desktop and mobile?

    Answer:

12. Are PayPal Checkout buttons included with equal prominence as other options on any platform page that starts checkout?

    Answer:

13. If you are subscribed to webhooks, are you following any changes to the transaction status?

    Answer:

14. If you use standard checkout with the PayPal button, does your checkout flow let buyers check out in only two steps?

    Answer:

### Reporting [#reporting]

If you are using the partner features, are you able to connect to your SFTP folder and receive your partner reports?

Answer:

### Troubleshooting [#troubleshooting]

Do you store the `PayPal-Debug-Id` header returned in the API response?

Answer:

### Additional comments [#additional-comments]

List any comments or observations that you have in this walkthrough that were not included in the questions above.

Answer:

## Contact your PayPal representative [#contact-your-paypal-representative]

You need to be an [approved partner](/platforms/get-started) to go live. PayPal assigns you a representative after approval. Contact your PayPal representative to review the checklist and go live.
