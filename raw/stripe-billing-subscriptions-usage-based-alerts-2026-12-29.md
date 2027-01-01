<!-- Source URL: https://docs.stripe.com/billing/subscriptions/usage-based/alerts -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Set up usage-based alerts

Set up an alert for when a customer exceeds a usage threshold.

The new Usage Analytics API lets you build analytics dashboards for your end users. [Request to join the preview.](https://docs.stripe.com/billing/subscriptions/usage-based/alerts.md#meter_event_filtering_beta_preview)

### Interested in getting early access to spend and credit balance alerts

Enter your email to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/billing/subscriptions/usage-based/alerts" \
  -d '{"email": "EMAIL", "preview": "meter_event_filtering_beta_preview"}'
```

Set up alerts to get notified when customers exceed meter usage thresholds, or to trigger an invoice when customers reach a specific billing threshold. You can create alerts that apply to either specific customers or all customers.

## Before you begin

You must [create a meter](https://docs.stripe.com/billing/subscriptions/usage-based/implementation-guide.md#create-meter) before you create an alert.

## Create usage alerts 

You can configure [alerts](https://docs.stripe.com/api/billing/alert/create.md) using the Stripe Dashboard or API.

For example, you can create a one-time alert for customers that triggers when they reach 100 API calls. When a customer reaches 100 API calls, you receive a webhook notifying you that the customer has exceeded the threshold.

Stripe provides a usage alert type called `One-time per-customer usage alert`. This alert triggers when a customer exceeds the specified usage level for the first time, and only triggers one time per customer, regardless of future usage.

#### Dashboard

1. On the [Billing Alerts](https://dashboard.stripe.com/settings/billing/alerts) page, click **Create alert**.

2. On the **New alert** page, do the following:

   - For **Name**, enter the name for your alert. This isn’t visible to customers.
   - Under **Alert type**, select the meter that you want to set up alerts for.
   - For **Unit threshold**, set the usage amount to reach for an alert to trigger.
   - (Optional) Under **Application**, select **Specific customer** and the customer name, if you want the alert to apply only to that customer. Otherwise, leave the default of **Any customer** to configure the alert for all customers.
   - Click **Create alert**.

#### API

```curl
curl https://api.stripe.com/v1/billing/alerts \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "title=Sample alert" \
  -d alert_type=usage_threshold \
  -d "usage_threshold[filters][0][type]=customer" \
  -d "usage_threshold[filters][0][customer]={{CUSTOMER_ID}}" \
  -d "usage_threshold[meter]={{METER_ID}}" \
  -d "usage_threshold[gte]=100" \
  -d "usage_threshold[recurrence]=one_time"
```

## Listen for webhooks 

After you configure an alert and start sending usage for that meter, you can listen for *webhooks* (A configurable endpoint that executes when it receives certain event notifications from an event destination). These events trigger when there’s a status change in Stripe, such as creating a new subscription or invoice.

In your application, set up an HTTP handler to accept a POST request containing the webhook event, and verify the signature of the event.

| Event | Handle the alert |
| --- | --- |
| `billing.alert.triggered` | Read the customer and alert from `event.data.object`. Stripe triggers the alert only when it matches at least one Stripe customer. When the customer’s usage reaches the configured threshold, notify the customer or update their access to your service. |

```ruby

require 'json'
require 'sinatra'
require 'stripe'

# Don't put any keys in code. See https://docs.stripe.com/keys-best-practices.
# Find your keys at https://dashboard.stripe.com/apikeys.
client = Stripe::StripeClient.new('$$TEST_KEY_REPLACE_ME$$')

# If you are testing your webhook locally with the Stripe CLI, you can find the
# endpoint's secret by running `stripe listen`. Otherwise, find your
# endpoint's secret in your webhook settings in the Developer Dashboard
endpoint_secret = 'whsec_...'

set :port, 4242

post '/webhook' do
  payload = request.body.read
  event = nil

  # Verify webhook signature and extract the event
  # See https://stripe.com/docs/webhooks#verify-events for more information.
  sig_header = request.env['HTTP_STRIPE_SIGNATURE']
  begin
    event = Stripe::Webhook.construct_event(
      payload, sig_header, endpoint_secret
    )
  rescue JSON::ParserError => e
    # Invalid payload
    status 400
    return
  rescue Stripe::SignatureVerificationError => e
    # Invalid signature
    status 400
    return
  end

  # Handle the event
  case event.type
  when 'billing.alert.triggered'
    # TODO: define and call a function to handle the event billing.alert.triggered
  else
    puts "Unhandled event type: #{event.type}"
  end

  status 200
end
```

During development, use the Stripe CLI to [monitor webhooks and forward them to your application](https://docs.stripe.com/webhooks.md#test-webhook). Run the following in a new terminal while your development app is running:

Requires [Stripe CLI](https://docs.stripe.com/cli/update) v1.51.0 or later.

#### curl

```bash
stripe listen --all-snapshot --forward-to localhost:4242/webhook
```

For production, set up a webhook endpoint URL in the Dashboard, or use [Webhook Endpoints](https://docs.stripe.com/api/webhook_endpoints.md).

## Limitations 

Consider the following limitations for usage alerts:

- We evaluate alerts when you report usage data after you create the alert. However, the evaluation includes usage data that you reported before you created the alert.
- You can create a maximum of 25 alerts for each combination of a specific meter and customer. However, you can create an alert for a specific meter for each of your customers.
- Alerts don’t work with test clocks.

## See also

- [Usage-based billing overview](https://docs.stripe.com/billing/subscriptions/usage-based.md)
- [How to record usage](https://docs.stripe.com/billing/subscriptions/usage-based/recording-usage.md)
