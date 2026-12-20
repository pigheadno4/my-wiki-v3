<!-- Source URL: https://docs.stripe.com/payments/advanced/dynamically-update-trials -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Dynamically update trial durations

Learn how to modify subscription trial periods during checkout.

> #### Private preview
> 
> Dynamic trial updates is in private preview. [Request access to dynamic trial updates.](https://docs.stripe.com/payments/advanced/dynamically-update-trials.md#checkout_beta_preview)

### Dynamic trial updates

Enter your email to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/payments/advanced/dynamically-update-trials" \
  -d '{"email": "EMAIL", "preview": "checkout_beta_preview"}'
```

Learn how to dynamically update trial durations on subscription [Checkout Sessions](https://docs.stripe.com/api/checkout/sessions/object.md).

### Use cases 

- **Dynamic trial management**: Add or remove trials based on promotional conditions or customer actions.
- **Extend trials for upsells**: Offer longer trial periods when customers upgrade to higher-tier plans (for example. 7 days for monthly gets extended to 14 days for yearly).

> #### Payment Intents API
> 
> If you use the Payment Intents API, you can use the [Subscriptions API](https://docs.stripe.com/api/subscriptions.md) to adjust trial settings.

## Set up the SDK [Server-side]

Use our official libraries to access the Stripe API from your application:

#### Ruby

```bash
gem install stripe -v 15.1.0-beta.2
```

## Update the server SDK [Server-side]

To use this beta, first update your SDK to use the private preview API version and the `checkout_server_update_beta=v1` beta version header.

#### Ruby

```ruby

# Don't put any keys in code. See https://docs.stripe.com/keys-best-practices.
# Find your keys at https://dashboard.stripe.com/apikeys.
client = Stripe::StripeClient.new(
  '<<YOUR_SECRET_KEY>>',
  stripe_version: '2025-03-31.preview; checkout_server_update_beta=v1;',
)
```

## Dynamically update trial durations [Server-side]

Create an endpoint on your server to update the trial duration for a yearly upsell on the Checkout Session. You call this from the front end in a later step.

> Client-side code runs in an environment that’s controlled by the user. A malicious user can bypass your client-side validation, intercept and modify requests, or create new requests to your server.

When creating an endpoint, we recommend the following:

- Create endpoints for specific customer interactions instead of making them generic. For example, “extend trial for yearly upgrade” instead of a general “update” action. Specific endpoints can help with writing and maintaining validation logic.
- Don’t pass [session data](https://docs.stripe.com/js/custom_checkout/session_object) directly from the client to your endpoint. Malicious clients can modify request data, making it an unreliable source for determining the Checkout Session state. Instead, pass the [session ID](https://docs.stripe.com/js/custom_checkout/session_object#custom_checkout_session_object-id) to your server and use it to securely retrieve the data from the Stripe API.

You can update trial durations using either:

- `trial_period_days`: An integer that represents the number of days for the trial period, or an empty string to remove the trial.
- `trial_end`: A Unix timestamp that represents when the trial should end, or an empty string to remove the trial.

Keep in mind the following:

- The `trial_period_days` and `trial_end` parameters are mutually exclusive. You can only specify one of them in a single update request.
- When removing a trial, use the same field that it was set with. You can only use `trial_period_days: ""` to remove a trial set with `trial_period_days`. You can only use `trial_end: ""` to remove a trial set with `trial_end`.

#### Ruby

```ruby
require 'sinatra'
require 'json'
require 'stripe'

set :port, 4242

# Don't put any keys in code. See https://docs.stripe.com/keys-best-practices.
# Find your keys at https://dashboard.stripe.com/apikeys.
client = Stripe::StripeClient.new(
  '<<YOUR_SECRET_KEY>>',
  stripe_version: '2025-03-31.preview; checkout_server_update_beta=v1;',
)

post '/extend-trial-for-yearly' do
  content_type :json
  request.body.rewind
  request_data = JSON.parse(request.body.read)

  checkout_session_id = request_data['checkout_session_id']

  if checkout_session_id.nil?
    status 400
    return {
      type: 'error',
      message: 'We could not process your request. Please try again later.'
    }.to_json
  end

  begin
    # 1. Retrieve the current session to validate it's a subscription
    session = client.v1.checkout.sessions.retrieve(checkout_session_id)

    unless session.mode == 'subscription'
      status 400
      return {
        type: 'error',
        message: 'Trial updates are only available for subscription sessions.'
      }.to_json
    end

    # 2. Update the Checkout Session with extended trial duration
    client.v1.checkout.sessions.update(checkout_session_id, {
      subscription_data: {
        trial_period_days: 14,
      }
    })

    # 3. Return success response
    { type: 'success' }.to_json
  rescue Stripe::StripeError
    # Handle Stripe errors with a generic error message
    status 400
    {
      type: 'error',
      message: 'We couldn't process your request. Please try again later.'
    }.to_json
  rescue StandardError
    # Handle unexpected errors
    status 500
    {
      type: 'error',
      message: 'Something went wrong on our end. Please try again later.'
    }.to_json
  end
end
```

## Update the client SDK [Client-side]

#### HTML + JS

Initialize Stripe.js.

```javascript
const stripe = Stripe('<<YOUR_PUBLISHABLE_KEY>>');
```

#### React

Initialize the `stripe` instance.

```javascript
import {loadStripe} from '@stripe/stripe-js';
const stripe = loadStripe("<<YOUR_PUBLISHABLE_KEY>>");
```

## Request server updates [Client-side]

#### HTML + JS

From your front end, send an update request to your server and wrap it in [runServerUpdate](https://docs.stripe.com/js/custom_checkout/run_server_update). A successful request updates the [Session](https://docs.stripe.com/js/custom_checkout/session_object) object with the new trial duration.

Wrap `runServerUpdate` calls in `try`/`catch` blocks to handle errors from your server and from `runServerUpdate` itself (for example, timeouts). `response.type === 'error'` covers failures in Stripe’s internal retrieval of the updated session. Errors returned by your own server (such as 4xx or 5xx responses) aren’t reflected in `response` because the [Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API) resolves for any completed HTTP response regardless of status code. Check `response.ok` inside your update function and throw on failure so that the `catch` block is reached.

```html
<button id="extend-trial-yearly">
  Upgrade to a yearly subscription and get an extended trial
</button>
```

```javascript
document.getElementById('extend-trial-yearly')
  .addEventListener("click", async (event) => {
    const updateCheckout = async () => {
      const response = await fetch("/extend-trial-for-yearly", {
        method: "POST",
        headers: {
          "Content-type": "application/json",
        },
        body: JSON.stringify({
          checkout_session_id: actions.getSession().id,
        })
      });
      if (!response.ok) {
        const body = await response.json();
        throw new Error(body.message);
      }
    };

    try {
      const response = await checkout.runServerUpdate(updateCheckout);
      if (response.type === 'error') {
        // Handle Stripe API errors (for example, session retrieval failure)
        return;
      }
    } catch (error) {
      // Handle promise rejection from your server (4xx/5xx errors) or
      // from runServerUpdate itself (for example, timeouts).
      // error.message contains the message thrown from your update function.
      return;
    }

    // Update UI to reflect the extended trial
    event.target.textContent = "Trial extended to 14 days!";
    event.target.disabled = true;
  });

```

#### React

Trigger the update from your frontend by making a request to your server, wrapping it in [runServerUpdate](https://docs.stripe.com/js/custom_checkout/run_server_update). If the request is successful, the [session](https://docs.stripe.com/js/custom_checkout/session_object) object is updated with the new trial duration.

Wrap `runServerUpdate` calls in `try`/`catch` blocks to handle errors from your server and from `runServerUpdate` itself (for example, timeouts). `response.type === 'error'` covers failures in Stripe’s internal retrieval of the updated session. Errors returned by your own server (such as 4xx or 5xx responses) aren’t reflected in `response` because the [Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API) resolves for any completed HTTP response regardless of status code. Check `response.ok` inside your update function and throw on failure so that the `catch` block is reached.

```jsx
import React from 'react';
import {useCheckoutElements} from '@stripe/react-stripe-js/checkout';

const ExtendTrialButton = () => {
  const [isExtended, setIsExtended] = React.useState(false);
  const checkoutState = useCheckoutElements();

  if (checkoutState.type === 'loading') {
    return (
      <div>Loading...</div>
    );
  } else if (checkoutState.type === 'error') {
    return (
      <div>Error: {checkoutState.error.message}</div>
    );
  }
  const {runServerUpdate, id} = checkoutState.checkout;

  const updateCheckout = async () => {
    const response = await fetch("/extend-trial-for-yearly", {
      method: "POST",
      headers: {
        'Content-type': 'application/json',
      },
      body: JSON.stringify({
        checkout_session_id: id,
      })
    });
    if (!response.ok) {
      const body = await response.json();
      throw new Error(body.message);
    }
  };

  const handleClick = async () => {
    try {
      const response = await runServerUpdate(updateCheckout);
      if (response.type === 'error') {
        // Handle Stripe API errors (for example, session retrieval failure)
        return;
      }
    } catch (error) {
      // Handle promise rejection from your server (4xx/5xx errors) or
      // from runServerUpdate itself (for example, timeouts).
      // error.message contains the message thrown from your update function.
      return;
    }

    // Update UI to reflect the extended trial
    setIsExtended(true);
  };

  return (
    <button onClick={handleClick} disabled={isExtended}>
      {isExtended
        ? "Trial extended to 14 days!"
        : "Upgrade to a yearly subscription and get an extended trial"}
    </button>
  );
};
```

## Test the integration

Test your integration to verify trial duration updates work correctly:

1. Create a subscription Checkout Session with an initial trial period.
2. Trigger your server endpoint by interacting with the UI element you created.
3. Verify the trial duration is updated correctly in the Checkout Session.
4. Complete the checkout to make sure the subscription is created with the correct trial settings.

> When testing, use a [sandbox](https://docs.stripe.com/sandboxes.md) to avoid creating live subscriptions. You can verify the trial duration changes by inspecting the Checkout Session object or the created subscription.

## Common testing scenarios

- **Trial extension**: Start with a 7-day trial, extend to 14 days, and verify the change is reflected in the UI and session object.
- **Remove existing trial**: Start with a 7-day trial, remove it, and verify the change is reflected in the UI and session object. Remove the trial using the same field that it was set with.
- **Error handling**: Test invalid requests to verify your error handling works correctly.
