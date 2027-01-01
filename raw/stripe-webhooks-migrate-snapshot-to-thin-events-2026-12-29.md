<!-- Source URL: https://docs.stripe.com/webhooks/migrate-snapshot-to-thin-events -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Migrate from snapshot events to thin events

Learn how to migrate to thin events without disrupting production.

[Thin events](https://docs.stripe.com/events/how-events-work.md#thin-events) provide a lightweight, version-stable alternative to snapshot events. Instead of receiving full resource objects in webhook payloads, you receive compact notifications and fetch the details you need. The thin event notification payload and destination configuration remain stable across API version upgrades, so you don’t need to update your event destinations when you upgrade. Resources and events that you fetch from the API still follow standard [API versioning behavior](https://docs.stripe.com/api/versioning.md).

Use this guide to migrate from snapshot events to thin events without disrupting production. The migration uses a dual-destination strategy where both handlers run in parallel during the transition. For a complete overview of thin events, including benefits and use cases, see [Thin events](https://docs.stripe.com/events/how-events-work.md#thin-events).

## Thin versions of snapshot events

To help with migration, Stripe creates thin event versions of your existing snapshot events. For example, `customer.created` has a thin version `v1.customer.created`. During migration, when a single action triggers both events, the complete thin event includes a `snapshot_event` property containing the original snapshot event ID. Use `snapshot_event` from the retrieved complete event as your idempotency key to prevent duplicate processing when running both handlers simultaneously.

Distinguish these objects when handling thin events:

| Object | How you get it | What it contains |
| --- | --- | --- |
| Thin event notification | Verify the signature and parse the webhook payload. | `id` identifies the event. `type` tells your application what happened. Doesn’t include `changes` or `snapshot_event`. |
| Complete event | Retrieve the event using the notification’s `id`. | `changes` when available. Includes `snapshot_event` only when there’s a corresponding snapshot event. |
| Related object | Retrieve the resource at `related_object.url`. | The resource’s latest state, not its state at event time. |

## Replace previous_attributes with changes 

If your snapshot handler reads `previous_attributes` to determine which properties changed, retrieve the complete thin `Event` and use its `changes` hash instead. Thin event notifications don’t include specific data changes.

For example, if a customer sets their currency and email for the first time, the `customer.updated` snapshot event reports the change through `previous_attributes`, which holds only the old values. To find the new values, read the corresponding properties from `data.object`:

```json
{
  "type": "customer.updated",
  "data": {
    "object": {
      "id": "cus_NffrFeUfNV2Hib",
      "object": "customer",
      "currency": "usd",
      "email": "jenny.rosen@example.com"
    },
    "previous_attributes": {
      "currency": null,
      "email": null
    }
  }
}
```

The `v1.customer.updated` thin event notification contains no `changes` hash. Retrieve the complete event with `fetchEvent()` or a `GET` request to `/v2/core/events/:id`, and read both the old and new values directly from `changes.before` and `changes.after`:

```json
{
  "id": "evt_test_65ULsK9tkzRUrPMCrTx16UEaOW6VSQWIeGsqOzetKFM168",
  "object": "v2.core.event",
  "type": "v1.customer.updated",
  "created": "2026-03-19T00:23:13.048Z",
  "changes": {
    "before": {
      "currency": null,
      "email": null
    },
    "after": {
      "currency": "usd",
      "email": "jenny.rosen@example.com"
    }
  },
  "context": null,
  "data": null,
  "livemode": false,
  "reason": {
    "type": "request",
    "request": {
      "id": "req_SkLH6ZYg6zJgMb",
      "idempotency_key": "b749d901-1a00-4eb5-b71a-055c949e2554"
    }
  },
  "related_object": {
    "id": "cus_NffrFeUfNV2Hib",
    "type": "customer",
    "url": "/v1/customers/cus_NffrFeUfNV2Hib"
  }
}
```

Map your existing handler logic as follows:

| Snapshot event | Thin event | Notes |
| --- | --- | --- |
| `data.previous_attributes` | `changes.before` | Contains only the properties that changed, with their prior values. |
| `data.object` | `changes.after` | On a thin event, this contains only the changed properties, not the complete resource. |
| `data.object` | Fetch the related object | To get the complete resource, call `fetchRelatedObject()` or request the `related_object.url`. This returns the latest state, not a point-in-time snapshot. |

The `changes` hash is null on events that have no changed values to report, such as for resource creation. Check for its presence before reading from it.

## Before you begin

Make sure you have:

- Access to your webhook endpoint code to add a new route
- Permission to create event destinations in your Stripe Dashboard or with the API. Use a [restricted API key](https://docs.stripe.com/keys.md#create-restricted-api-key) with `Write` access to event destinations and `Read` access to the relevant resources rather than your secret key.
- Access to a sandbox to validate the migration before touching production
- Monitoring and logging to compare behavior between handlers
- [Signature verification](https://docs.stripe.com/webhooks.md#verify-signature) configured for your new endpoint, and your server configured to only accept requests from Stripe’s [IP addresses](https://docs.stripe.com/ips.md)

> Complete this entire migration process in a sandbox before attempting it in live mode.

## Phased migration strategy

The migration consists of the following phases:

1. Add a new thin webhook route to your application.
2. Create a thin event destination that mirrors your existing subscriptions.
3. Run in shadow mode to validate behavior without making changes.
4. Cut over with idempotency to handle both destinations simultaneously.
5. Retire the snapshot destination after confirming stability.

This strategy ensures you don’t have any downtime and gives you multiple opportunities to validate and revert it if needed.

## Add a thin webhook route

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

## Create a thin event destination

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

## Run in shadow mode

Update your thin webhook handler to fetch event details and related objects, but don’t write to your database yet. Instead, log what actions you would take so you can monitor that your thin handler behaves the same as your snapshot handler.

Add these components to your [thin event handler](https://docs.stripe.com/webhooks/migrate-snapshot-to-thin-events.md#add-a-thin-webhook-route):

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

### What to look for in shadow mode

Run shadow mode for at least 24-48 hours and monitor:

- **Signature verification**: Confirm all thin events verify successfully.
- **Fetch latency**: Measure how long it takes to retrieve events and related objects.
- **Behavior consistency**: Compare shadow logs against your snapshot handler’s actual behavior.
- **Error rates**: Watch for any unexpected failures or missing data.

If your thin event handler’s shadow logs diverge from what the snapshot event handler actually does, investigate and fix the discrepancy now, while there’s no production impact.

When the retrieved complete event has a `snapshot_event` property, log it alongside `event.id` to correlate the snapshot and thin events during the transition.

## Cut over with idempotency

When shadow mode runs cleanly, enable real writes in your thin handler. Keep both destinations active during a brief overlap window to make sure you don’t miss any events.

### Implement idempotency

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

### Monitor the cutover

With both handlers writing to your database:

- **Watch duplicate detection**: Confirm that your idempotency logic catches overlapping events.
- **Compare write patterns**: Make sure thin and snapshot handlers produce identical database states.
- **Track error rates**: Alert on any increase in failures.
- **Monitor performance**: Measure the impact of additional API calls to fetch related objects.

If anything looks wrong, disable writes in the thin event handler and investigate. Your snapshot handler remains your point of reference until you’re confident in the thin path.

Keep the overlap window short (a few hours to a day at most). This limits the period during which you process events twice, and it simplifies troubleshooting if issues arise.

## Retire the snapshot destination

After the thin handler processes events reliably, disable the snapshot destination. Keep the snapshot handler code until the thin handler has succeeded for one full cycle of your slowest event. For a monthly Billing event, that means one billing cycle.

### Phase 1: Disable (keep code in place)

1. In the Stripe Dashboard, go to [Event destinations](https://dashboard.stripe.com/webhooks).
2. Find your snapshot event destination.
3. Click **Disable**.

This stops Stripe from sending events to your snapshot endpoint, but leaves your code in place as a safety measure. Monitor your thin-only flow to confirm stability.

### Phase 2: Delete the snapshot

If everything remains stable:

1. Delete the snapshot event destination from the Dashboard.
2. Remove the snapshot webhook handler code from your application.
3. Delete the `SNAPSHOT_WEBHOOK_SECRET` from your configuration.
4. Update any documentation or runbooks that reference snapshot events.

## Troubleshooting

### Thin handler receives no events

**Check your endpoint URL**: Verify the thin destination points to the correct URL (for example, `/webhook/thin`, not `/webhook`).

**Test locally**: Use a tunneling tool such as [ngrok](https://ngrok.com/) to expose your local endpoint, then create a thin event destination pointing to that URL.

### Signature verification fails

**Check webhook secret**: Make sure `THIN_WEBHOOK_SECRET` contains the signing secret from your thin event destination, not your snapshot destination.

**Inspect raw payload**: Signature verification requires the raw request body. Don’t parse the JSON before verifying:

#### Java

```java
String payload = new String(exchange.getRequestBody().readAllBytes(), StandardCharsets.UTF_8);
```

```java
// Incorrect: parses the request body before verification
String payload = new ObjectMapper().readTree(exchange.getRequestBody()).toString();
```

## Recommendations

### Migrate by event type

We recommend that you migrate event-by-event by subscribing to specific thin event types in your new destination. For example, start with `v1.customer.created` and `v1.customer.updated`, validate, then add more event types.

### Dual handlers

We recommend running dual handlers only as long as necessary. Running dual handlers increases operational complexity, costs (bandwidth and processing), the chance of hitting rate limits, and the risk of divergent behavior. Disable the snapshot destination after the thin handler is correctly processing events.

### API upgrades after migration

A key benefit of thin events is that the notification payload and destination configuration remain stable across API version upgrades. You fetch versioned resources and complete events when you need them using your current API version.

## See also

- [How events work](https://docs.stripe.com/events/how-events-work.md#thin-events)
- [Set up events](https://docs.stripe.com/events/set-up-events.md)
- [Manage webhook endpoints](https://docs.stripe.com/events/manage-webhook-endpoints.md)
- [API versioning](https://docs.stripe.com/api/versioning.md)
