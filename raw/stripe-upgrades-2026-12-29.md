<!-- Source URL: https://docs.stripe.com/upgrades -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Upgrade your integration

Upgrade your integration to the latest API version.

Check the [Developer Changelog](https://docs.stripe.com/changelog.md) for the complete record of changes to Stripe’s API.

To upgrade your integration, complete the following steps. Search the [Changelog](https://docs.stripe.com/changelog.md?api_usage=true) for information specific to your integration.

## Define the target version for your upgrade

Make sure that you specify the API version that you’re integrating against in your code instead of relying on your account’s default API version. To test a newer version for API calls, set the `Stripe-Version` header (in live mode or a [sandbox](https://docs.stripe.com/sandboxes.md)). Learn how to [set an API version in our server-side SDKs](https://docs.stripe.com/upgrades.md#specify-sdk-api-version).

View which API versions your integration uses in the [Overview tab](https://dashboard.stripe.com/workbench/overview) of [Workbench](https://docs.stripe.com/workbench/overview.md).

Review the [Changelog](https://docs.stripe.com/changelog.md) to find the target version for your upgrade.

## Specify the API version in your SDK

Your account has a *default API version* (If an API request doesn't specify a version, Stripe uses your account's default API version, which you can set in the Stripe Dashboard. We recommend specifying the version for each request (either with the Stripe-Version HTTP header or by using a pinned SDK) so your code determines the API version instead of your Dashboard settings) that defines how you call the API, what functionality you have access to, and the structure of API responses. When you use a [server-side SDK](https://docs.stripe.com/sdks.md#server-side-libraries), your API calls to Stripe use the API version that was current when the SDK was released. You can’t target a different API version when using a strongly typed language, such as Java, Go, or .NET.

#### Ruby

The [stripe-ruby](https://github.com/stripe/stripe-ruby) library allows you to set the API version for a client or on a per-request basis.

If you don’t set an API version, recent versions of stripe-ruby use the API version that was latest at the time your version of stripe-ruby was released. Versions of stripe-ruby before [v9](https://github.com/stripe/stripe-ruby/blob/master/CHANGELOG.md#900---2023-08-16) use your account’s default API version.

To set the API version for all requests made by a `StripeClient`, provide the `stripe_version` option when you create the client:

```ruby
require 'stripe'
# Don't put any keys in code. See /keys-best-practices.
client = Stripe::StripeClient.new('<<YOUR_SECRET_KEY>>', stripe_version: '2026-12-16.endive')
```

Or set the version per-request:

```ruby
require 'stripe'
# Don't put any keys in code. See /keys-best-practices.
client = Stripe::StripeClient.new('<<YOUR_SECRET_KEY>>')
intent = client.v1.payment_intents.retrieve(
  '{{PAYMENT_INTENT_ID}}',
  {},
  {stripe_version: '2026-12-16.endive'},
)
intent.capture
```

> When you override the version for a client or per-request, the API response objects are also returned in that version.

#### Python

The [stripe-python](https://github.com/stripe/stripe-python) library allows you to set the API version globally or on a per-request basis.

If you don’t set an API version, recent versions of stripe-python use the API version that was latest at the time your version of stripe-python was released. Versions of stripe-python before [v6](https://github.com/stripe/stripe-python/blob/master/CHANGELOG.md#600---2023-08-16) use your account’s default API version.

To set the API version **globally** with the SDK, assign the version to the `stripe.api_version` property:

```python
import stripe
# Don't put any keys in code. See /keys-best-practices.
stripe.api_key = "<<YOUR_SECRET_KEY>>"
stripe.api_version = '2026-12-16.endive'
```

Or set the version per-request:

```python
import stripe
intent = stripe.PaymentIntent.retrieve(
  "{{PAYMENT_INTENT_ID}}",
  stripe_version="2026-12-16.endive",
)
intent.capture()
```

> When you override the version globally or per-request, the API response objects are also returned in that version.

#### PHP

The [stripe-php](https://github.com/stripe/stripe-php) library allows you to set the API version globally or on a per-request basis.

If you don’t set an API version, recent versions of stripe-php use the API version that was latest at the time your version of stripe-php was released. Versions of stripe-php before [v11](https://github.com/stripe/stripe-php/blob/master/CHANGELOG.md#1100---2023-08-16) use your account’s default API version.

To set the API version **globally** with the SDK, pass the `stripe_version` option when you create the `\Stripe\StripeClient`:

```php
$stripe = new \Stripe\StripeClient([
  // Don't put any keys in code. See /keys-best-practices.
  "api_key" => "<<YOUR_SECRET_KEY>>",
  "stripe_version" => "2026-12-16.endive"
]);
```

Or set the version per-request:

```php
$intent = $stripe->paymentIntents->capture(
  '{{PAYMENT_INTENT_ID}}',
  [],
  ['stripe_version' => '2026-12-16.endive']
);
```

> When you override the version globally or per-request, the API response objects are also returned in that version.

#### Java

Because Java is a strongly-typed programming language, the API version used in the SDK is *fixed* and is the latest API version at the time of the SDK release.

We don’t recommend setting a different API version for strongly-typed programming languages, because the response objects might not match the strong types in the SDK and result in request failures. For example, if the API version you’re targeting requires parameters that aren’t present in the SDK types, the request fails.

#### Node

The [stripe-node](https://github.com/stripe/stripe-node) library allows you to set the API version globally or on a per-request basis.

If you don’t set an API version, recent versions of stripe-node will use the API version that was latest at the time your version of stripe-node was released. Versions of stripe-node before [v12](https://github.com/stripe/stripe-node/blob/master/CHANGELOG.md#1200---2023-04-06) use your account’s default API version.

To set the API version **globally** with the SDK, provide the `apiVersion` option:

```javascript
// Don't put any keys in code. See /keys-best-practices.
const stripe = require('stripe')('<<YOUR_SECRET_KEY>>', {
  apiVersion: '2026-12-16.endive',
});
```

Or set the version per-request:

```javascript
const intent = await stripe.paymentIntents.retrieve('{{PAYMENT_INTENT_ID}}', {
  apiVersion: '2026-12-16.endive',
});
```

#### Typescript usage

The TypeScript types reflect the latest API version at the time of release. This version is encoded in the [API_VERSION file](https://github.com/stripe/stripe-node/blob/master/API_VERSION).

Import Stripe as a default import and instantiate it as `new Stripe()` with the latest API version. Load your secret key from the `STRIPE_SECRET_KEY` environment variable.

```javascript
import Stripe from 'stripe';
const stripe = new Stripe(process.env.STRIPE_SECRET_KEY!, {
  apiVersion: '2026-12-16.endive'
});
```

#### Go

Because Go is a strongly-typed programming language, the API version used in the SDK is *fixed* and is the latest API version at the time of the SDK release.

We don’t recommend setting a different API version for strongly-typed programming languages, because the response objects might not match the strong types in the SDK and result in request failures. For example, if the API version you’re targeting requires parameters that aren’t present in the SDK types, the request fails.

#### .NET

Because C# is a strongly-typed programming language, the API version used in the .NET SDK is *fixed* and is the latest API version at the time of the SDK release.

We don’t recommend setting a different API version for strongly-typed programming languages, because the response objects might not match the strong types in the SDK and result in request failures. For example, if the API version you’re targeting requires parameters that aren’t present in the SDK types, the request fails.

#### cURL

```sh
curl https://api.stripe.com/v1/charges \
  -u <<YOUR_SECRET_KEY>>: \
  -H "Stripe-Version: 2026-12-16.endive"
```

#### Stripe CLI

```sh
stripe charges create --stripe-version 2026-12-16.endive
```

## Update your code to handle API changes

Review your most important requests and update your code to handle changes to the response. For each request, review the [relevant breaking changes in the changelog](https://docs.stripe.com/changelog.md?api_usage=true) to understand the changes required to adopt your target version.

View your API requests in the [Overview tab](https://dashboard.stripe.com/workbench/overview) of [Workbench](https://docs.stripe.com/workbench/overview.md).

## Update your event destinations

We recommend using thin events instead of snapshot events for your event destinations. Thin event payloads don’t change across API versions. If you’re already using thin events, you don’t need to update your event destinations for this or future upgrades. If you’re not using thin events, migrate during this upgrade. Only keep snapshot events if your integration needs a point-in-time view of the object or needs to see which fields changed without making another API call.

- **If you don’t have any event destinations**: Create thin event destinations instead of snapshot webhook endpoints. Follow [Set up events](https://docs.stripe.com/events/set-up-events.md). You don’t need to follow the migration steps.

- **If you have event destinations that receive snapshot events**: Migrate from snapshot events to thin events. Follow the steps in the **Thin events** tab as part of your upgrade process, and see the [migration guide](https://docs.stripe.com/webhooks/migrate-snapshot-to-thin-events.md) for additional details and troubleshooting. You create a thin event destination and run it in parallel with your existing destination. Test your thin event handler in shadow mode (logging actions without changing data) so you can switch without disrupting production.

Before you switch, confirm that each event type your handler uses has a [thin event equivalent of a snapshot event](https://docs.stripe.com/webhooks/migrate-snapshot-to-thin-events.md#thin-versions-of-snapshot-events). For each thin event, your handler makes an API call to fetch the related object. The object reflects its latest state, not its state when the event occurred. The API call uses the API version that your SDK sets, so the object matches the rest of your integration.

#### Thin events

[Thin events](https://docs.stripe.com/events/how-events-work.md#thin-events) provide a lightweight, version-stable alternative to snapshot events. Instead of receiving full resource objects in webhook payloads, you receive compact notifications and fetch the details you need. The thin event notification payload and destination configuration remain stable across API version upgrades, so you don’t need to update your event destinations when you upgrade. Resources and events that you fetch from the API still follow standard [API versioning behavior](https://docs.stripe.com/api/versioning.md).

### Before you begin

Make sure you have:

- Access to your webhook endpoint code to add a new route
- Permission to create event destinations in your Stripe Dashboard or with the API. Use a [restricted API key](https://docs.stripe.com/keys.md#create-restricted-api-key) with `Write` access to event destinations and `Read` access to the relevant resources rather than your secret key.
- Access to a sandbox to validate the migration before touching production
- Monitoring and logging to compare behavior between handlers
- [Signature verification](https://docs.stripe.com/webhooks.md#verify-signature) configured for your new endpoint, and your server configured to only accept requests from Stripe’s [IP addresses](https://docs.stripe.com/ips.md)

> Complete this entire migration process in a sandbox before attempting it in live mode.

### Add a thin webhook route

Create a new endpoint in your application specifically for thin events. Start with a minimal implementation that only verifies signatures and returns a 200 status code.

#### Java

```java
import com.stripe.StripeClient;
import com.stripe.events.V1CustomerCreatedEvent;
import com.stripe.events.V1CustomerCreatedEventNotification;
import com.stripe.model.Customer;
import com.stripe.model.v2.core.EventNotification;
import com.sun.net.httpserver.HttpExchange;
import com.sun.net.httpserver.HttpHandler;
import com.sun.net.httpserver.HttpServer;
import java.io.IOException;
import java.net.InetSocketAddress;
import java.nio.charset.StandardCharsets;

public class ThinWebhookHandler {
  private static final int MAX_BODY_BYTES = 65536;
  private static final StripeClient client =
      new StripeClient(System.getenv("STRIPE_SECRET_KEY"));
  private static final String webhookSecret = System.getenv("THIN_WEBHOOK_SECRET");

  public static void main(String[] args) throws IOException {
    HttpServer server = HttpServer.create(new InetSocketAddress(3000), 0);
    server.createContext("/webhook/thin", new WebhookHandler());
    server.start();
  }

  static class WebhookHandler implements HttpHandler {
    @Override
    public void handle(HttpExchange exchange) throws IOException {
      if (!"POST".equals(exchange.getRequestMethod())) {
        exchange.sendResponseHeaders(405, -1);
        exchange.close();
        return;
      }

      // Set this limit to match expected payload sizes; read one extra byte to detect oversized bodies.
      byte[] payloadBytes = exchange.getRequestBody().readNBytes(MAX_BODY_BYTES + 1);
      if (payloadBytes.length > MAX_BODY_BYTES) {
        exchange.sendResponseHeaders(413, -1);
        exchange.close();
        return;
      }
      String payload = new String(payloadBytes, StandardCharsets.UTF_8);
      String sigHeader = exchange.getRequestHeaders().getFirst("Stripe-Signature");

      EventNotification notification;
      try {
        notification = client.parseEventNotification(payload, sigHeader, webhookSecret);
      } catch (Exception e) {
        System.err.println("Webhook Error: " + e.getMessage());
        exchange.sendResponseHeaders(400, -1);
        exchange.close();
        return;
      }
      exchange.sendResponseHeaders(200, -1);
      exchange.close();
    }
  }
}
```

Deploy this change and verify that the endpoint is accessible.

### Create a thin event destination

In the Stripe Dashboard or API, create a new disabled event destination configured for thin events.

#### Use the Dashboard

1. Go to **Developers** > **Webhooks**.
2. Click **Add destination**.
3. Under **Payload style**, select **Thin**.
4. Subscribe to the same event types your snapshot destination uses, but with the `v1.` prefix:
   - `customer.created` → `v1.customer.created`
   - `payment_intent.succeeded` → `v1.payment_intent.succeeded`
   - `invoice.paid` → `v1.invoice.paid`
5. Enter your new endpoint URL (for example, `https://example.com/webhook/thin`)
6. Deselect **Activate destination**.

#### Use the API

```curl
curl -X POST https://api.stripe.com/v2/core/event_destinations \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.endive" \
  --json '{
    "name": "Thin Events Destination",
    "type": "webhook_endpoint",
    "event_payload": "thin",
    "status": "disabled",
    "webhook_endpoint": {
        "url": "https://yourdomain.com/webhook/thin"
    },
    "enabled_events": [
        "v1.customer.created",
        "v1.payment_intent.succeeded",
        "v1.invoice.paid"
    ],
    "include": [
        "webhook_endpoint.signing_secret"
    ]
  }'
```

Store the new webhook signing secret separately from your snapshot webhook secret. Label them clearly (for example, `SNAPSHOT_WEBHOOK_SECRET` and `THIN_WEBHOOK_SECRET`) to avoid mixing them up.

After you deploy your thin webhook route with the new signing secret, enable the thin event destination. Your route starts receiving thin events but doesn’t process them yet.

#### Use the Dashboard

1. In the Stripe Dashboard, go to [Event destinations](https://dashboard.stripe.com/webhooks).
2. Find your thin event destination.
3. Click **Enable**.

#### Use the API

```curl
curl -X POST https://api.stripe.com/v2/core/event_destinations/ed_123/enable \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.endive"
```

At this point, both destinations are active and delivering events to your application.

### Run in shadow mode

Update your thin webhook handler to fetch event details and related objects, but don’t write to your database yet. Instead, log what actions you would take so you can monitor that your thin handler behaves the same as your snapshot handler.

Add these components to your [thin event handler](https://docs.stripe.com/upgrades.md#add-a-thin-webhook-route):

1. Enable a shadow mode flag (add it at the top of your file):

   #### Java

   ```java
   private static final boolean SHADOW_MODE = !"false".equals(System.getenv("SHADOW_MODE"));
   ```

2. Fetch the complete event (add after signature verification):

   #### Java

   ```java
   if (notification instanceof V1CustomerCreatedEventNotification) {
     V1CustomerCreatedEventNotification customerNotification =
         (V1CustomerCreatedEventNotification) notification;
     V1CustomerCreatedEvent event = customerNotification.fetchEvent();
     System.out.println("Processing " + event.getType() + " (thin event ID: " + event.getId() + ")");
     if (event.getSnapshotEvent() != null) {
       System.out.println("Correlated snapshot event: " + event.getSnapshotEvent());
     }
   }
   ```

3. Fetch related object and shadow log (add event handling logic):

   #### Java

   ```java
   if (notification instanceof V1CustomerCreatedEventNotification) {
     V1CustomerCreatedEventNotification customerNotification =
         (V1CustomerCreatedEventNotification) notification;
     Customer customer = customerNotification.fetchRelatedObject();
     if (SHADOW_MODE) {
       System.out.println("[SHADOW] Would create customer record: " + customer.getId());
     } else {
       createCustomerInDatabase(customer);
     }
   }
   ```

4. Complete the handler with shadow mode:

   #### Java

   ```java
   private static final boolean SHADOW_MODE = !"false".equals(System.getenv("SHADOW_MODE"));
   
   public void handle(HttpExchange exchange) throws IOException {
     final int maxBodyBytes = 65536;
     // Read one extra byte so this limit also works when Content-Length is absent.
     byte[] payloadBytes;
     try {
       payloadBytes = exchange.getRequestBody().readNBytes(maxBodyBytes + 1);
     } catch (IOException e) {
       System.err.println("Could not read webhook request body");
       byte[] responseBody = "Invalid webhook".getBytes(StandardCharsets.UTF_8);
       exchange.sendResponseHeaders(400, responseBody.length);
       exchange.getResponseBody().write(responseBody);
       exchange.close();
       return;
     }
     if (payloadBytes.length > maxBodyBytes) {
       exchange.sendResponseHeaders(413, -1);
       exchange.close();
       return;
     }
     String payload = new String(payloadBytes, StandardCharsets.UTF_8);
     String signature = exchange.getRequestHeaders().getFirst("Stripe-Signature");
     String webhookSecret = System.getenv("THIN_WEBHOOK_SECRET");
     EventNotification notification;
   
     try {
       notification = client.parseEventNotification(payload, signature, webhookSecret);
     } catch (Exception e) {
       System.err.println("Invalid webhook request");
       byte[] responseBody = "Invalid webhook".getBytes(StandardCharsets.UTF_8);
       exchange.sendResponseHeaders(400, responseBody.length);
       exchange.getResponseBody().write(responseBody);
       exchange.close();
       return;
     }
   
     try {
       if (notification instanceof V1CustomerCreatedEventNotification) {
         V1CustomerCreatedEventNotification customerNotification =
             (V1CustomerCreatedEventNotification) notification;
         V1CustomerCreatedEvent event = customerNotification.fetchEvent();
         System.out.println("Processing " + event.getType() + " (thin event ID: " + event.getId() + ")");
         if (event.getSnapshotEvent() != null) {
           System.out.println("Correlated snapshot event: " + event.getSnapshotEvent());
         }
   
         Customer customer = customerNotification.fetchRelatedObject();
         if (SHADOW_MODE) {
           System.out.println("[SHADOW] Would create customer record: " + customer.getId());
         } else {
           createCustomerInDatabase(customer);
         }
       }
       exchange.sendResponseHeaders(200, -1);
       exchange.close();
     } catch (Exception e) {
       System.err.println("Webhook processing failed");
       byte[] responseBody = "Webhook processing failed".getBytes(StandardCharsets.UTF_8);
       exchange.sendResponseHeaders(500, responseBody.length);
       exchange.getResponseBody().write(responseBody);
       exchange.close();
     }
   }
   ```

#### What to look for in shadow mode

Run shadow mode for at least 24-48 hours and monitor:

- **Signature verification**: Confirm all thin events verify successfully.
- **Fetch latency**: Measure how long it takes to retrieve events and related objects.
- **Behavior consistency**: Compare shadow logs against your snapshot handler’s actual behavior.
- **Error rates**: Watch for any unexpected failures or missing data.

If your thin event handler’s shadow logs diverge from what the snapshot event handler actually does, investigate and fix the discrepancy now, while there’s no production impact.

When the retrieved complete event has a `snapshot_event` property, log it alongside `event.id` to correlate the snapshot and thin events during the transition.

### Cut over with idempotency

When shadow mode runs cleanly, enable real writes in your thin handler. Keep both destinations active during a brief overlap window to make sure you don’t miss any events.

#### Implement idempotency

During the overlap, you might receive the same logical event twice: once as a snapshot event and once as a thin event. Use idempotency keys to prevent duplicate processing.

For thin events with a corresponding snapshot event, the retrieved complete event’s `snapshot_event` property contains the original snapshot event ID. Use this property as your idempotency key so both handlers can deduplicate against the same key.

Here’s how this implementation prevents duplicates:

1. When a customer’s created, Stripe generates both events:

   - Snapshot event: `evt_abc123`
   - Complete thin event: `evt_xyz789` with `snapshot_event: "evt_abc123"`

2. Both handlers receive events simultaneously:

   - Snapshot handler: `idempotencyKey = event.id` > `"evt_abc123"`
   - Thin handler: `idempotencyKey = event.snapshot_event || event.id` → `"evt_abc123"`

3. Both handlers save the same key in your processed-event store:

   - The first handler saves `evt_abc123` and creates the customer.
   - The second handler finds `evt_abc123` and skips the event.

4. Result: The customer is created once.

#### Java

```java
// Snapshot handler
String snapshotIdempotencyKey = snapshotEvent.getId();

// Thin handler. snapshot_event is the snapshot event ID when Stripe sent both.
String thinIdempotencyKey = thinEvent.getSnapshotEvent() != null
    ? thinEvent.getSnapshotEvent()
    : thinEvent.getId();
```

Save that key before you process the event. If processing fails, delete the key before you return an error. Otherwise, when Stripe retries the delivery, your handler finds the key and skips the event.

If you already store processed events, save this key there. For a complete handler, including one example table, see [Handle duplicate snapshot and thin events](https://docs.stripe.com/webhooks/thin-event-idempotency.md).

#### Monitor the cutover

With both handlers writing to your database:

- **Watch duplicate detection**: Confirm that your idempotency logic catches overlapping events.
- **Compare write patterns**: Make sure thin and snapshot handlers produce identical database states.
- **Track error rates**: Alert on any increase in failures.
- **Monitor performance**: Measure the impact of additional API calls to fetch related objects.

If anything looks wrong, disable writes in the thin event handler and investigate. Your snapshot handler remains your point of reference until you’re confident in the thin path.

Keep the overlap window short (a few hours to a day at most). This limits the period during which you process events twice, and it simplifies troubleshooting if issues arise.

### Retire the snapshot destination

After the thin handler processes events reliably, disable the snapshot destination. Keep the snapshot handler code until the thin handler has succeeded for one full cycle of your slowest event. For a monthly Billing event, that means one billing cycle.

#### Phase 1: Disable (keep code in place)

1. In the Stripe Dashboard, go to [Event destinations](https://dashboard.stripe.com/webhooks).
2. Find your snapshot event destination.
3. Click **Disable**.

This stops Stripe from sending events to your snapshot endpoint, but leaves your code in place as a safety measure. Monitor your thin-only flow to confirm stability.

#### Phase 2: Delete the snapshot

If everything remains stable:

1. Delete the snapshot event destination from the Dashboard.
2. Remove the snapshot webhook handler code from your application.
3. Delete the `SNAPSHOT_WEBHOOK_SECRET` from your configuration.
4. Update any documentation or runbooks that reference snapshot events.

#### Snapshot events

If you keep any snapshot event destinations, setting them to the same API version you use for API requests makes your integration easier to maintain.

Review each event destination that receives snapshot events, including webhook endpoints and cloud destinations for Amazon EventBridge and Azure Event Grid. For snapshot events, the destination’s [snapshot_api_version](https://docs.stripe.com/api/v2/core/event-destinations/object.md#v2_event_destination_object-snapshot_api_version) property controls the API version used to render the event payload. This setting is independent of the API version used by your server-side SDK. Thin event payloads are unversioned.

You can set `snapshot_api_version` only when you create an event destination. To use a different API version, create and test a destination configured with that version before deleting the existing destination. If both destinations are active during the migration, your event handler must be idempotent because Stripe delivers subscribed events to both destinations.

To upgrade your webhook endpoints, make sure you [verify incoming webhook signatures](https://docs.stripe.com/webhooks.md#verify-events) and allow traffic from Stripe [public IP addresses](https://docs.stripe.com/ips.md). Then create new endpoints, redirect traffic to them, and disable the old endpoints.

### Create new disabled webhook endpoints

Create a new webhook endpoint with the following parameters:

- `url`: the same URL as your original webhook endpoint, but add a query parameter to distinguish between events sent to the two different endpoints. For example `https://example.com/webhooks?version=2024-04-10`.
- `enabled_events`: the same events as your original webhook endpoint.
- `api_version`: the API version you want to upgrade to. If you’re upgrading to the latest API version, you can use the Dashboard or the API to create the endpoint. For other versions, use the API to set a specific version.

After you create the new webhook endpoint, disable it. You’ll enable it in the next step. If you use the Dashboard, you can create it disabled by deselecting **Activate destination**.
![Two endpoints, but only the old one is sending events](https://b.stripecdn.com/docs-statics-srv/assets/diagram-1.ac21ab637180179813f503649b543e99.png)

### Update your webhook code to ignore events sent to the new endpoint

Update your event processing code:

- If the query parameter is for the older API version, process it as usual.
- If the query parameter is for the newer API version, ignore the event and return a 200 response to prevent delivery retries.

Next, enable the new webhook endpoint that you created in the previous step. At this point every event is sent twice: once with the old API version and once with the new one.
![Two endpoints sending events, but only processing the old one](https://b.stripecdn.com/docs-statics-srv/assets/diagram-2.f6b4d3cc0c78971b721fe173f19d5e28.png)

### Update your webhook code to process events for the new endpoints

Update your event processing code:

- If the query parameter is for the older version, ignore the event. We recommend returning a 400 status to let Stripe automatically retry the event. This ensures that if you need to revert, events are re-sent to the older webhook endpoint.
- If the query parameter is for the new version, process it.
![Two endpoints sending events, but only processing the new one](https://b.stripecdn.com/docs-statics-srv/assets/diagram-3.8a8b9da70ed66eca60434d406c82f476.png)

### Monitor your webhook endpoints

Monitor traffic to the new webhook endpoints to confirm that they process events correctly.

If events aren’t being correctly handled by your new code, try the following:

1. Revert to the earlier version of your code.
2. Temporarily disable the new webhook endpoint.
3. Process the failed events (if you returned a 400 status as described in the previous step, Stripe automatically resends all the events).
4. Investigate and fix the issue.
5. Enable the new webhook endpoint and resume monitoring.

### Disable the old webhook endpoint

After the upgrade is successful, disable the old webhook endpoint to stop your server from returning `400` status. If you don’t disable it, this might cause issues with integrations that rely on a `200` response.

After you disable the old webhook endpoint, Stripe won’t re-deliver events that returned a `400`.
![Two endpoints, but only the new one is sending events](https://b.stripecdn.com/docs-statics-srv/assets/diagram-4.907bbd1016f9fbe79283e8c35be7f3cd.png)

## Test and monitor your integration

[Test your integration](https://docs.stripe.com/testing.md) in a [sandbox](https://docs.stripe.com/sandboxes.md) to confirm that it handles the new version as expected.

In addition to the general testing guidance, follow the guidelines for the products and resources that your integration uses:

- [Billing](https://docs.stripe.com/billing/testing.md): Use [test clocks](https://docs.stripe.com/billing/testing.md#test-clocks) to [simulate subscriptions](https://docs.stripe.com/billing/testing.md#simulate-subscriptions).
- [Invoicing](https://docs.stripe.com/invoicing/integration/testing.md): Test webhook notifications, payment failures, and other scenarios.
- [Connect](https://docs.stripe.com/connect/testing.md): Create [test accounts](https://docs.stripe.com/connect/testing.md?accounts-namespace=v2#creating-accounts) and use them for [verification testing](https://docs.stripe.com/connect/testing-verification.md).
- [Terminal](https://docs.stripe.com/terminal/references/testing.md): Test [simulated reader updates](https://docs.stripe.com/terminal/references/testing.md?terminal-card-present-integration=terminal#simulated-reader-updates).
- [Payment Intents](https://docs.stripe.com/payments/accept-a-payment-intent-first.md#test-the-integration): Create PaymentIntents and use test card numbers to simulate payments.
