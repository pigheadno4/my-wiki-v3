<!-- Source URL: https://developer.paypal.com/platforms/checkout/advanced/customize/update-order-details.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Update order details
badges:
  - type: neutral
    text: JavaScript SDK v5
---

# Update order details (/platforms/checkout/advanced/customize/update-order-details)



Update order details to provide a unique buyer experience.

## Know before you code [#know-before-you-code]

* These capabilities *modify* an existing [checkout integration](/platforms/checkout/).

* Complete the steps in [Get started](/platforms/get-started/) to get the following sandbox account information from the Developer Dashboard:

  * Your sandbox account login information

  * Your access token

* These client-side and server-side integration capabilities use the following:

  * JavaScript SDK

  * [Orders REST API](/api/orders/v2/)  —
    [Create order](/api/orders/v2/orders-create/) and [Update order](/api/orders/v2/orders-patch/)

## Update order details [#update-order-details]

This procedure applies to [standard](/platforms/checkout/standard/) and [advanced](/platforms/checkout/advanced/) integrations.

For increased flexibility when obtaining payments from buyers, you can update the transaction after it has been set up. This allows you to:

* Determine additional amounts, including shipping and tax.

* Capture a different total amount without needing the buyer to re-approve the transaction.

* Update fields, such as shipping address, after collecting them from the buyer.

To update order details, complete the following steps:

1. If you are updating the final amount of the transaction after the buyer approves the payment, or if you are updating other amount fields, such as shipping or tax, add `commit=false` in the script tag as shown in the following example:

   ```html lineNumbers
   <script src="https://www.paypal.com/sdk/js?client-id=CLIENT_ID&commit=false">
   </script>
   ```

   Passing `commit=false` shows a **Continue** button during the buyer checkout experience rather than a **Pay Now** button, indicating to the buyer that the amount or other details might change before they complete the transaction.

   > **Note:** **Tip:** Using `commit=false` reduces the number of payment methods that are shown to your buyer, because not all funding sources can be used when modifying the transaction. When possible, determine the final amount before the buyer approves the transaction on PayPal, and avoid using `PATCH`.

2. Before you capture the money from the transaction, call the PayPal Orders API on your server with the `ORDER-ID`.

   * Change `ACCESS-TOKEN` to your [access token](/api/rest/authentication/).

   * Replace `BN-CODE` with your [PayPal attribution ID](/api/rest/requests/#paypal-partner-attribution-id) to receive revenue attribution. To find your BN code, see [Code and Credential Reference](/platforms/create-account/#bn-code).

   * Replace `AUTH-ASSERTION-JWT` with your [PayPal auth assertion](/api/rest/requests/#paypal-auth-assertion) token.

   You can pass in a different `amount`, `invoice_id`, and `custom_id`. See the following code sample:

   ```bash lineNumbers
   curl -v -X PATCH https://api-m.sandbox.paypal.com/v2/checkout/orders/{ORDER-ID} \
     -H 'Content-Type: application/json' \
     -H 'Authorization: Bearer ACCESS-TOKEN' \
     -H 'PayPal-Partner-Attribution-Id: BN-CODE' \
     -H 'PayPal-Auth-Assertion: AUTH-ASSERTION-JWT' \
     -d '{
      "op": "add",
      "path": "/purchase_units/@reference_id=='PUHF'/invoice_id",
      "value": {
      "integration_artifact": "INV-HighFashions"
      }
     }'
   ```
