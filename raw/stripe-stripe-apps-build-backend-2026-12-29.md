<!-- Source URL: https://docs.stripe.com/stripe-apps/build-backend -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Add server-side logic

Validate and process user actions and data in your app using backend code.

> #### Use the Accounts v2 API to represent customers
> 
> The Accounts v2 API is generally available for Connect and Global Payouts, and in public preview for other Stripe users. If you’re part of the Accounts v2 preview, you need to specify a [preview version](https://docs.stripe.com/api-v2-overview.md#sdk-and-api-versioning) in your code.
> 
> To join the Accounts v2 preview, go to [Account previews and features](https://dashboard.stripe.com/settings/previews) in your Dashboard and enable **Reusable payment methods for Global Payouts**.
> 
> For most use cases, we recommend [modeling your customers as customer-configured Account objects](https://docs.stripe.com/accounts-v2/use-accounts-as-customers.md) instead of using [Customer](https://docs.stripe.com/api/customers.md) objects.

With Stripe Apps, you can add server-side logic with a self-hosted back end. With a self-hosted backend service, you can:

- Integrate securely with third-party systems that require a server-side integration.
- Subscribe to *webhook* (A configurable endpoint that executes when it receives certain event notifications from an event destination) events from Stripe and synchronize Stripe with other systems.
- Use long-lived app logic that executes when the user closes the browser.
- Build apps that provide cron-job-like functionality to schedule specific actions.
![App backend flowchart](https://b.stripecdn.com/docs-statics-srv/assets/app-backend.46a6d040d44872962a59728aaa65ee06.png)

How the self-hosted back end relates to the app

## Authenticate users from your UI to your app’s back end 

To authenticate a user from the Dashboard, the backend needs a signature with the shared secret and the account and user ID of the current, signed-in Dashboard user. If your user doesn’t have permission to call the API, Stripe returns a [Permission error](https://docs.stripe.com/error-handling.md?lang=node#permission-errors).

## Before you begin

1. Make sure your backend service can send and receive HTTP requests. If you haven’t built an API server before, consider trying the [interactive webhook endpoint builder](https://docs.stripe.com/webhooks/quickstart.md).

2. Create your shared secret by [uploading your app](https://docs.stripe.com/stripe-apps/upload-install-app.md):

   ```bash
   stripe apps upload
   ```

   Don’t worry if you haven’t finished developing the current version of your app, uploading won’t update your app in live mode.

3. Get your app’s secret to verify the signature in your back end:

   a. Go to your *Stripe app* (An app that you can build on top of Stripe to customize the functionality of the Stripe Dashboard UI, leverage Stripe user data, store data on Stripe, and more) details page by selecting your app from [Apps](https://dashboard.stripe.com/apps).

   b. Under the application ID, click the overflow menu (⋯), then click **Signing secret** to open the signing secret dialog.

   c. Click the clipboard :clipboard: to copy your app’s secret from the signing secret dialog.

> Run `stripe apps upload` at least once before using `fetchStripeSignature` during local development. This generates the signing secret that the function needs to work in preview mode.

### Send a signed request
![Sending a signed request](https://b.stripecdn.com/docs-statics-srv/assets/authenticate-ui-extension.9e45231756741ade2e1a73f56585864c.png)

To send a signed request to the app’s backend:

1. Get the current signature using the [fetchStripeSignature](https://docs.stripe.com/stripe-apps/reference/extensions-sdk-api.md#fetchStripeSignature) asynchronous function.
2. Add the signature to the `Stripe-Signature` header.
3. Include the `user_id` and `account_id` objects in the request.
4. On the app’s backend, verify that the request includes the signature, app secret, `user_id`, and `account_id`.

See an [example of sending a signed request with additional data](https://docs.stripe.com/stripe-apps/build-backend.md#send-a-signed-request-with-additional-data).

An example request from a Stripe app with the `Stripe-Signature` header:

```ts
import {fetchStripeSignature} from '@stripe/ui-extension-sdk/utils';

const App = ({ userContext, environment }: ExtensionContextValue) => {
  const makeRequestToMyBackend = async (endpoint, requestData) => {
    // By default the signature is signed with user id and account id.
    const signaturePayload = {
      user_id: userContext?.id,
      account_id: userContext?.account.id,
    };
    return fetch(`https://example.com/${endpoint}/`, {
      method: 'POST',
      headers: {
        'Stripe-Signature': await fetchStripeSignature(),
        'Content-Type': 'application/json',
      },
      // Include the account ID and user ID in the body to verify on backend.
      body: JSON.stringify({
        ...requestData,
        ...signaturePayload,
      }),
    });
  };
  ...
}
```

Sample backend verifying the request:

Please be aware that the order and naming of the payload fields matters when performing signature verification. The `user_id` precedes the `account_id` and the resulting object is as follows: `{ user_id, account_id }`

```js
// Set your secret key. Remember to switch to your live secret key in production.
// See your keys here: https://dashboard.stripe.com/apikeys
const stripe = require('stripe')(process.env.STRIPE_API_KEY);
const express = require('express');

// Find your app's secret in your app settings page in the Developers Dashboard.
const appSecret = 'absec_...';

// This example uses Express.
const app = require('express')();
app.use(express.json());

// Match the raw body to content type application/json.
app.post('/do_secret_stuff', (request, response) => {
  const sig = request.headers['stripe-signature'];
  // Retrieve user id and account id from the request body
  const payload = JSON.stringify({
    user_id: request.body['user_id'],
    account_id: request.body['account_id']
  });
  try {
    // Verify the payload and signature from the request with the app secret.
    stripe.webhooks.signature.verifyHeader(payload, sig, appSecret);
  } catch (error) {
    return response.status(400).send(error.message);
  }
  // Handle the request by returning a response
  // to acknowledge receipt of the event.
  response.json({ success: true });
});

app.listen(3000, () => console.log('Running on port 3000'));
```

### Send a signed request with additional data

You can authenticate a user by sending a signed request with a payload (additional data). When you call the `fetchStripeSignature` function with an additional payload request, you create a signature with `user_id`, `account_id` and the additional payload you passed into the function. By default, Stripe apps use `user_id` and `account_id` to generate the signature string. With an additional payload, the signed string is `JSON.stringify({...payload, user_id, account_id})`: your additional fields in the order you passed them, followed by `user_id` and `account_id`.

An example of generating a secret with additional payload:

```js
// A valid payload object has keys of type string
// and values of type string, number, or boolean.
const payload = {
  "transaction_id": 'ipi_1KRmFUFRwUQjTSJEjRnCCPyV',
  "amount": 100,
  "livemode": false,
};

(async () => {
  fetch(`https://example.com/do_more_secret_stuff/`, {
    method: 'POST',
    headers: {
      'Stripe-Signature': await fetchStripeSignature(payload),
      'Content-Type': 'application/json',
    },
    // Append the account ID and user ID in the body to verify on backend.
    body: JSON.stringify({
      ...payload,
      user_id: 'usr_K6yd2CbXLO9A5G',
      account_id: 'acct_1JSkf6FRwUQjTSJE',
    }),
  });
})();
```

Sample backend verifying the signature generated with additional payload:

```js
// Match the raw body to content type application/json.
app.post('/do_more_secret_stuff', (request, response) => {
  const sig = request.headers['stripe-signature'];
  // The request body contains the additional data followed by the user ID and
  // account ID, in the same order as the signed payload.
  const payload = JSON.stringify(request.body);
  try {
    // Verify the signature from the header and the request body that
    // contains the additional data, user ID, and account ID with the app secret.
    stripe.webhooks.signature.verifyHeader(payload, sig, appSecret);
  } catch (error) {
    return response.status(400).send(error.message);
  }
  // Handle the request by returning a response
  // to acknowledge receipt of the event.
  response.json({ success: true });
});
```

### Verify user roles (optional)

You can verify the user roles assigned to a given `user_id` by including the `stripe_roles` key in the payload. Provide this with `userContext?.roles`, which returns a list of [RoleDefinitions](https://docs.stripe.com/stripe-apps/reference/extensions-sdk-api.md#roledefinition). If any role in the payload isn’t assigned to the `user_id` provided, `fetchStripeSignature` returns an invalid request error (400).

```js
// Provide this special key in the same way you'd
// provide any other key to the additional payload.
const payload = {
  "stripe_roles": userContext?.roles,
};

fetch(`https://example.com/do_more_secret_stuff/`, {
  method: 'POST',
  headers: {
    'Stripe-Signature': await fetchStripeSignature(payload),
    'Content-Type': 'application/json',
  },
  // Append the account ID and user ID in the body to verify on backend.
  body: JSON.stringify({
    ...payload,
    user_id: 'usr_K6yd2CbXLO9A5G',
    account_id: 'acct_1JSkf6FRwUQjTSJE',
  }),
});
```

### Expire and create secrets

If your secret is compromised, you can expire your current app’s secret immediately for up to 24 hours to update the app’s secret on your back end. During this time, two secrets are active for the endpoint, the compromised secret and the newly generated secret. Stripe generates one signature per secret until expiration.

To expire and create an app secret:

1. Go to your *Stripe app* (An app that you can build on top of Stripe to customize the functionality of the Stripe Dashboard UI, leverage Stripe user data, store data on Stripe, and more) details page by selecting your app from [Apps](https://dashboard.stripe.com/apps).
2. On the page header, click the overflow menu (⋯), then click **Signing secret** to open the Signing secret dialog.
3. Click **Expire secret** from the signing secret dialog to open the Expire secret dialog.
4. Select an expiration duration for your current’s app secret.
5. Click **Expire secret**.

### Handle Cross-Origin Resource Sharing (CORS)

[Cross-Origin Resource Sharing (CORS)](https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS) is an important part of helping keep apps secure from [cross-site scripting attacks (XSS)](https://developer.mozilla.org/en-US/docs/Glossary/Cross-site_scripting). Because Stripe App UI extensions are, by necessity, cross-origin and [sandboxed iframe](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/iframe#sandbox), you must employ a specific approach to handling cross-origin request headers.

For your UI extension to retrieve data from your backend service, you must configure your backend service to do the following:

- Allow requests using the [Options method](https://developer.mozilla.org/en-US/docs/Web/HTTP/Methods/OPTIONS).
- To allow requests from `null` origins, set the `Access-Control-Allow-Origin` to `*`.

> UI extensions have a null origin because they run within a [secure sandboxed iframe](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/iframe#sandbox) for security purposes.

Many backend frameworks have libraries and guidance to help you handle CORS. Check the documentation for your framework for more specific guidance.

To authenticate that a request came from Stripe on behalf of a particular user or account, see [Authenticate users from your UI to your back end](https://docs.stripe.com/stripe-apps/build-backend.md#authenticate-ui-to-backend).

> Only configure authenticated endpoints and any endpoints the UI extension communicates with to use `Access-Control-Allow-Origin: *`. Unauthenticated endpoints are vulnerable to [CSRF](https://developer.mozilla.org/en-US/docs/Glossary/CSRF) attacks if no other measures are in place.

## Use Stripe APIs 

To interact with Stripe, you can use and authenticate your requests to the Stripe API.

### Authenticating requests 

To authenticate your requests, use your existing merchant account API key to interact with Stripe and specify the user’s `stripeAccountId`.

For server-side API calls, you can make requests as connected accounts using the special header `Stripe-Account` with the Stripe account identifier (it starts with the prefix `acct_`) of your platform user. Here’s an example that shows how to [Create a PaymentIntent](https://docs.stripe.com/api/payment_intents/create.md) with your platform’s [API secret key](https://docs.stripe.com/keys.md) and your user’s [Account](https://docs.stripe.com/api/accounts.md) identifier.

```curl
curl https://api.stripe.com/v1/payment_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Account: {{CONNECTED_ACCOUNT_ID}}" \
  -d amount=1000 \
  -d currency=usd \
  -d "automatic_payment_methods[enabled]=true"
```

The `Stripe-Account` header approach is implied in any API request that includes the Stripe account ID in the URL. Here’s an example that shows how to [Retrieve an account](https://docs.stripe.com/api/accounts/retrieve.md) with your user’s [Account](https://docs.stripe.com/api/accounts.md) identifier in the URL.

```curl
curl https://api.stripe.com/v1/accounts/{{CONNECTED_ACCOUNT_ID}} \
  -u "<<YOUR_SECRET_KEY>>:"
```

In addition, all of Stripe’s server-side libraries support this approach on a per-request basis, as shown in the following example:

#### Ruby

```ruby
client = Stripe::StripeClient.new("{{PLATFORM_SECRET_KEY}}")
client.v1.customers.create(
  {email: 'person@example.com'},
  {stripe_account: '{{CONNECTED_ACCOUNT_ID}}'}
)

# Fetching an account just needs the ID as a parameter
client.v1.accounts.retrieve('{{CONNECTED_ACCOUNT_ID}}')
```

### Call your self-hosted back end from your UI extension 

When you make requests from your UI extension to your back end, [send a signature with your request](https://docs.stripe.com/stripe-apps/build-backend.md#authenticate-ui-to-backend) to validate the legitimacy of the requests. From the UI extension, pass the `stripeAccountId` for the current user so that you can make backend requests on behalf of that user.

```javascript

// Don't put any keys in code. See https://docs.stripe.com/keys-best-practices.
// Find your keys at https://dashboard.stripe.com/apikeys.
const stripe = require('stripe')('<<YOUR_SECRET_KEY>>');
const express = require("express");
const app = express();

app.use(express.static("public"));
app.use(express.json());

app.post("/api/data", async (req, res) => {
  const { stripeAccountId } = req.body;

  const customer = await stripe.customers.create({
    description: 'My First Test Customer (created for API docs)',
  }, {
    stripeAccount: stripeAccountId,
  });

  res.send({
    data: []
  });
});

app.listen(3000, () => console.log("Node server listening on port 3000!"));
```

## Call other APIs 

From your self-hosted back end, you can call any API—your own API or one built by another developer or company.

For more information, learn how to [store secret credentials and tokens in your app](https://docs.stripe.com/stripe-apps/store-secrets.md).

If you need to pass user information from Stripe to another service, use the `stripeAccountId` passed from your UI extension.

```javascript
const express = require('express');
const fetch = require('isomorphic-fetch');
const app = express();

app.use(express.static('public'));
app.use(express.json());

app.get('/api/time', async (req, res) => {
  fetch('http://worldclockapi.com/api/json/est/now')
    .then((response) => response.json())
    .then((data) => {
      res.send({
        data: data,
      });
    });
});

app.listen(3000, () => console.log('Node server listening on port 3000!'));
```

You can also [call a third-party API from your UI extension](https://docs.stripe.com/stripe-apps/build-ui.md#use-third-party-apis).

## Receive event notifications about your app 

Listen for events (such as user installs or uninstalls) on your Stripe app using incoming *webhooks* (A configurable endpoint that executes when it receives certain event notifications from an event destination) so your integration can automatically trigger reactions in your back end such as:

- Creating user accounts
- Updating permissions
- Disabling a user’s account and removing data

### Receive events 

You can receive events from Stripe for an app that’s private to your account only or an app that’s listed on the *App Marketplace* (A marketplace to browse, search, and install Stripe apps):

#### Public listing on App Marketplace

To receive events for an app that’s listed publicly on the *App Marketplace* (A marketplace to browse, search, and install Stripe apps):

1. [Handle webhook events in your app’s back end](https://docs.stripe.com/webhooks.md#webhook-endpoint-def).
2. [Register a webhook endpoint](https://docs.stripe.com/webhooks.md) in the Stripe Dashboard, and select **Listen to events on Connected accounts** when registering your webhook endpoint.
3. Add the `event_read` permission to your app:
   ```bash
   stripe apps grant permission "event_read" "Allows reading event data from users who have installed the app"
   ```
4. For each event that your webhook endpoint is listening to, add the corresponding permission:
   ```bash
   stripe apps grant permission "PERMISSION_NAME" "EXPLANATION"
   ```
Replace:
   - `PERMISSION_NAME` with the [permission name for an event](https://docs.stripe.com/stripe-apps/reference/permissions.md).
   - `EXPLANATION` with an explanation for enabling access. Users see this explanation when they install your app. For example: “Allows reading event data from users who have installed the app.”

#### Private to your account

To receive events for an app that’s private to users on your account only:

1. Handle [webhook events](https://docs.stripe.com/webhooks.md#webhook-endpoint-def) in your app’s back end.
2. [Register a webhook endpoint](https://docs.stripe.com/webhooks.md) in the Stripe Dashboard.

When a business triggers an event, Stripe provides the following [Event](https://docs.stripe.com/api/events/object.md) object. This event includes the `account` property specifying the account ID of the business who triggers the event:

```json
{
  "id": "evt_orWziM4j7CiRL8",
  "livemode": true,
  "object": "event",
  "type": "apps.install.created",
  "account": "acct_orWziM4j7CiRL8",
  "pending_webhooks": 2,
  "created": 1349654313,
  "data": {...}
}
```

Using the `account` attribute, you can do the following:

- Monitor how many businesses install and uninstall your app.
- [Make API calls on behalf of users with Stripe Connect](https://docs.stripe.com/connect/authentication.md).

### Events for Stripe Apps 

In addition to the [types of events Stripe supports](https://docs.stripe.com/api/events/types.md), Stripe Apps also supports the following events:

| Merchant action | Resulting webhook event sent to the app’s backend |
| --- | --- |
| Install your app | [apps.install.created](https://docs.stripe.com/api/events/types.md#event_types-apps.install.created) |
| Update or reauthorize your app | [apps.install.updated](https://docs.stripe.com/api/events/types.md#event_types-apps.install.updated) |
| Uninstall your app | [apps.install.deleted](https://docs.stripe.com/api/events/types.md#event_types-apps.install.deleted) |

On API versions before 2026-09-30, these events are named `app.install.created`, `app.install.updated`, and `app.install.deleted`. Stripe also sends [account.application.authorized](https://docs.stripe.com/api/events/types.md#event_types-account.application.authorized) when an account connects or installs your app, and [account.application.deauthorized](https://docs.stripe.com/api/events/types.md#event_types-account.application.deauthorized) when an account disconnects or uninstalls it.

To learn more about listening for install events for your app and what data is returned, see [Listen to events](https://docs.stripe.com/stripe-apps/events.md).

## Event behavior depends on install mode

Your users can install apps in live mode, the test mode sandbox, or a general sandbox. Set webhooks according to the following guidelines:

- If a private app is installed in a general sandbox, that app instance only sends events to webhook endpoints in the same sandbox.
- If a public app is installed in a general sandbox, that app instance sends events to webhook endpoints in the app developer’s managed sandbox.
- If the app is installed in live mode, that app instance only sends events to live mode webhook endpoints.
- If the app is installed in the test mode sandbox but not in live mode, that app instance only sends events to webhook endpoints in the test mode sandbox.
- If a public app is installed in both live mode and the test mode sandbox, the test mode sandbox app instance sends events to webhook endpoints in both the test mode sandbox and live mode. However, the live mode app instance only sends events to live mode webhook endpoints. For a private app, events are sent only to webhook endpoints in the same environment.

`livemode=false` identifies a non-live event. It doesn’t distinguish a general sandbox from the test mode sandbox.

Configure the Connect `/webhook` for live mode and the test mode sandbox, then use the following snippet for both environments. See the [webhooks doc](https://docs.stripe.com/webhooks.md#example-endpoint) for a full endpoint example.

#### Ruby

```ruby
require 'sinatra'
require 'json'

post '/webhook' do
  event = JSON.parse(request.body.read)

  if event['livemode']
    puts "Handling live event: #{event}"
    # Handle live events
    handle_live_event(event)
  else
    puts "Handling test event: #{event}"
    # Handle test events
    handle_test_event(event)
  end

  status 200
  body 'Event received'
end
```

### Troubleshooting

If you don’t receive expected events, review your configuration for the following common oversights:

- Make sure live mode webhooks use live mode keys and test mode sandbox webhooks use test mode keys.
- For live mode events, make sure the installing account is activated.
- Make sure that your app can handle both live mode and test mode sandbox events.
- Triggering test events doesn’t replicate live event behavior unless explicitly set up in the app configuration.

### Test webhooks locally

You can test webhooks locally for:

- An app that’s only available to all users on your account and listens to events on your own account
- An app that’s available on the Stripe App Marketplace and listens to events on accounts that have installed your app

To test webhooks locally:

1. [Install the Stripe CLI](https://docs.stripe.com/cli.md).

2. Authenticate your account:

   ```bash
   stripe login
   ```

3. Open two terminal windows:

   - In one terminal window, [Set up event forwarding](https://docs.stripe.com/webhooks.md#local-listener):

     #### Private to your account only

     ```bash
       stripe listen --all-snapshot --forward-to localhost:{{PORT}}/webhook
     ```

     #### Public listing on App Marketplace

     ```bash
     stripe listen --all-snapshot --forward-connect-to localhost:{{PORT}}/webhook
     ```

   - In the other terminal window, [Trigger events to test your webhooks integration](https://docs.stripe.com/webhooks.md#trigger-test-events):

     #### Private to your account only

     ```bash
       stripe trigger {{EVENT_NAME}}
     ```

     #### Public listing on App Marketplace

     ```bash
     stripe trigger {{EVENT_NAME}} --stripe-account {{CONNECTED_ACCOUNT_ID}}
     ```

For more information, see our docs on [testing a webhook endpoint](https://docs.stripe.com/webhooks.md#local-listener).

## See also

- [Build a UI](https://docs.stripe.com/stripe-apps/build-ui.md)
- [Upload and install your app](https://docs.stripe.com/stripe-apps/upload-install-app.md)
- [Publish your app](https://docs.stripe.com/stripe-apps/publish-app.md)
