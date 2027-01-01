<!-- Source URL: https://docs.stripe.com/invoicing/india-emandate-guide -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Integrate India e-mandates

Learn how to integrate India e-mandates with Stripe Invoicing.

Learn more about [India off-session payments](https://docs.stripe.com/india-recurring-payments.md).

This guide provides an overview of how to generate and use India e-mandates with Stripe Invoicing for one-time payments. You can only integrate with India e-mandates through the API.

We use the term *off-session* (A payment is described as off-session if it occurs without the direct involvement of the customer, using previously-collected payment information) to describe payments that occur without the customer’s direct involvement. These types of payments use previously collected customer payment information. In contrast, *on-session* (A payment is described as on-session if it occurs while the customer is actively in your checkout flow and able to authenticate the payment method) payments occur when a customer is directly involved in making a payment. This can be either through the user-interface or to complete a two-factor authentication flow like 3D Secure (3DS).

## Generate a mandate 

To generate a mandate, while your customer is signed in, make a call to create a [SetupIntent](https://docs.stripe.com/api/setup_intents.md) that includes the payment method ID and mandate details.

> When you submit a request to create a SetupIntent, the start date must be a timestamp and within 1 day of today.

```curl
curl https://api.stripe.com/v1/setup_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  -d "automatic_payment_methods[enabled]=true" \
  -d "payment_method_options[card][mandate_options][reference]={{REFERENCE}}" \
  -d "payment_method_options[card][mandate_options][description]={{DESCRIPTION}}" \
  -d "payment_method_options[card][mandate_options][amount]=2000" \
  -d "payment_method_options[card][mandate_options][currency]=inr" \
  -d "payment_method_options[card][mandate_options][amount_type]=fixed" \
  -d "payment_method_options[card][mandate_options][start_date]=1672549767" \
  -d "payment_method_options[card][mandate_options][end_date]=1685592567" \
  -d "payment_method_options[card][mandate_options][interval]=month" \
  -d "payment_method_options[card][mandate_options][interval_count]=1" \
  -d "payment_method_options[card][mandate_options][supported_types][]=india"
```

After creating the SetupIntent, use the Payment Element to collect the customer’s payment details and [set up future payments](https://docs.stripe.com/payments/save-and-reuse.md?platform=web&ui=elements#collect-payment-details). Use [stripe.confirmSetup](https://docs.stripe.com/js/setup_intents/confirm_setup) to complete the setup using details collected by the Payment Element.

```javascript
stripe.confirmSetup({
  elements,
  confirmParams: {
    // Return URL where the customer should be redirected after the SetupIntent is confirmed.
    return_url: 'https://example.com',
  },
})
.then(function(result) {
  if (result.error) {
    // Inform the customer that there was an error.
  }
});
```

Confirming the SetupIntent transitions it to `requires_action` state, along with the `next_action` property describing what action needs to be taken for completing the payment.

```json
{
  "payment_method_options": {
    "card" : {
      "mandate_options" : {
        "reference" : "{{REFERENCE}}",
        "description" : "{{DESCRIPTION}}",
        "amount" : "{{AMOUNT}}",
        "currency" : "inr",
        "type" : "{{AMOUNT_TYPE}}",
        "start_date" : "{{START_DATE}}",
        "end_date" : "{{END_DATE}}",
        "interval" : "{{INTERVAL}}",
        "interval_count" : "{{INTERVAL_COUNT}}"
      }
    }
  },
  "status": "requires_action",
  "next_action": {
    "type": "use_stripe_sdk",
    "use_stripe_sdk": {
      "type": "three_d_secure_redirect",
      "stripe_js": "https://hooks.stripe.com/redirect/authenticate/src_xxxxxxxxxxx",
      "source": "src_xxxxxxxx"
    }
  },
  // Other existing SetupIntent params
}
```

Upon successful completion of AFA (3DS) by the cardholder, the SetupIntent transitions to a `succeeded` state and Stripe creates a mandate. The mandate is available on the `SetupIntent` object.

```json
{
  "mandate": "{{MANDATE_ID}}",
  "payment_method_options": {
    "card" : {
      "mandate_options" : {
        "reference" : "{{REFERENCE}}",
        "description" : "{{DESCRIPTION}}",
        "amount" : "{{AMOUNT}}",
        "currency" : "inr",
        "type" : "{{AMOUNT_TYPE}}",
        "start_date" : "{{START_DATE}}",
        "end_date" : "{{END_DATE}}",
        "interval" : "{{INTERVAL}}",
        "interval_count" : "{{INTERVAL_COUNT}}"
      }
    }
  },
  "status": "succeeded",
  // Other existing SetupIntent params
}
```

> You can pass the `payment_method_options[card][mandate_options]` parameter for all subscription registrations requests. Stripe ignores these parameters if your customer is using a non-Indian card for their subscription as the regulation doesn’t apply to them.

## Use a mandate to create an invoice 

When you create an invoice, you can set the default mandate for any of the invoice’s off-session payments. When you use default mandates, we recommend that you set the corresponding payment method and the `default_payment_method`:

```curl
curl https://api.stripe.com/v1/invoices \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  -d "default_payment_method={{PAYMENT_METHOD_ID}}" \
  -d "payment_settings[default_mandate]={{MANDATE_ID}}"
```

Eventually, this invoice might attempt an off-session charge of the payment method. This is because you’ve either configured the invoice to automatically advance, have manually advanced it using the [Invoice Pay](https://docs.stripe.com/api/invoices/pay.md) endpoint, or confirmed the invoice’s payment intent. If the invoice attempts to charge your customer, the `default_mandate` and `default_payment_method` parameters work together to pay the invoice off-session.

As long as the mandate remains active—and the charge falls within the mandate’s initial parameters in terms of the amount and frequency—the charge is successfully processed. It’s also possible to set the `default_mandate` and `default_payment_method` parameters on the invoice using the [Invoice Update](https://docs.stripe.com/api/invoices/update.md) endpoint.

## Use a mandate to charge an invoice 

If you don’t want to set the mandate on the invoice during creation (for example, you haven’t collected the mandate), you can provide it at two later points during the mandate life cycle. The route you take depends on how you set up your existing invoicing integration.

Alternatively, if you’re using the `Invoice Pay` endpoint, you can provide the mandate as a top-level `mandate` parameter. As with setting the default mandate, explicitly provide the payment method you want to use with the mandate:

```curl
curl https://api.stripe.com/v1/invoices/{{INVOICE_ID}}/pay \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "payment_method={{PAYMENT_METHOD_ID}}" \
  -d "mandate={{MANDATE_ID}}"
```

Similarly, you can use the mandate to confirm the payment intent associated with the invoice:

```bash
# Request to retrieve the invoice's PaymentIntent ID
curl -G https://api.stripe.com/v1/invoices/{{INVOICE_ID}} \
  -u sk_test_123: \
  -d "expand[]"=payments


# Response to GET /v1/invoices/in_aaa?expand[]=payments
{
  "id": "{{INVOICE_ID}}",
  "status": "open",
  "payments": {
    "object": "list",
    "data": [
      {
        "object": "invoice_payment",
        "payment": {
          "type": "payment_intent",
          "payment_intent": "{{PAYMENT_INTENT_ID}}"
        },
        # ... more fields
      }
    ],
    # ... more fields
  },
  # ... more fields
}

# Request to attempt invoice payment with a mandate by confirming the payment intent
curl https://api.stripe.com/v1/payment_intents/{{PAYMENT_INTENT_ID}}/confirm \
  -u sk_test_123: \
  -d mandate={{MANDATE_ID}}
```

## Notification and waiting period 

Before the charge finally goes through, customers receive a notification that informs them of the charge. Customers are also given the chance to modify or cancel the mandate. After 26 hours pass, the amount is charged to the customer’s card and the invoice is moved into a `paid` state.

## See also

- [India off-session payments](https://docs.stripe.com/india-recurring-payments.md)
- [Invoicing API](https://docs.stripe.com/api/invoices.md)
- [How Invoicing works](https://docs.stripe.com/invoicing/overview.md)
