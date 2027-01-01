<!-- Source URL: https://docs.stripe.com/webhooks/migrate-snapshot-to-thin-events -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Migrate from snapshot events to thin events

Learn how to migrate to thin events without disrupting production.

[Thin events](https://docs.stripe.com/events/how-events-work.md#thin-events) provide a lightweight, version-stable alternative to snapshot events. Instead of receiving full resource objects in webhook payloads, you receive compact notifications and fetch the details you need. The thin event notification payload and destination configuration remain stable across API version upgrades, so you don’t need to update your event destinations when you upgrade. Resources and events that you fetch from the API still follow standard [API versioning behavior](https://docs.stripe.com/api/versioning.md).

Use this guide to migrate from snapshot events to thin events without disrupting production. The migration uses a dual-destination strategy where both handlers run in parallel during the transition. For a complete overview of thin events, including benefits and use cases, see [Thin events](https://docs.stripe.com/events/how-events-work.md#thin-events).

## Thin versions of snapshot events

To help with migration, Stripe creates thin event versions of your existing snapshot events. For example, `customer.created` has a thin version `v1.customer.created`. During migration, when a single action triggers both events, the thin version includes a `snapshot_event` field containing the original snapshot event ID. Use this as your idempotency key to prevent duplicate processing when running both handlers simultaneously.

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

```javascript
const express = require('express');
const client = require('stripe')(process.env.STRIPE_SECRET_KEY, {
  apiVersion: '2026-09-30.endive',
});

const app = express();

// New thin event endpoint
app.post(
  '/webhook/thin',
  express.raw({type: 'application/json'}),
  async (req, res) => {
    const sig = req.headers['stripe-signature'];
    const thinWebhookSecret = process.env.THIN_WEBHOOK_SECRET;

    try {
      // Verify the signature and parse the thin event notification
      const thinNotification = client.parseEventNotification(
        req.body,
        sig,
        thinWebhookSecret,
      );

      console.log(`Verified thin event: ${thinNotification.id}`);

      // For now, just acknowledge receipt
      res.sendStatus(200);
    } catch (err) {
      console.log(`Webhook Error: ${err.message}`);
      res.status(400).send(`Webhook Error: ${err.message}`);
    }
  },
);

app.listen(3000, () => console.log('Running on port 3000'));
```

Deploy this change and verify that the endpoint is accessible.

## Create a thin event destination

In the Stripe Dashboard or API, create a new event destination configured for thin events.

#### Use the Dashboard

1. Go to **Developers** > **Webhooks**.
2. Click **Add destination**.
3. Under **Advanced settings**, toggle on **Use thin events**.
4. Subscribe to the same event types your snapshot destination uses, but with the `v1.` prefix:
   - `customer.created` → `v1.customer.created`
   - `payment_intent.succeeded` → `v1.payment_intent.succeeded`
   - `invoice.paid` → `v1.invoice.paid`
5. Enter your new endpoint URL (for example, `https://example.com/webhook/thin`)

#### Use the API

```curl
curl -X POST https://api.stripe.com/v2/core/event_destinations \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-09-30.endive" \
  --json '{
    "name": "Thin Events Destination",
    "type": "webhook_endpoint",
    "event_payload": "thin",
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

At this point, both destinations are active and delivering events to your application.

## Run in shadow mode

Update your thin webhook handler to fetch event details and related objects, but don’t write to your database yet. Instead, log what actions you would take so you can monitor that your thin handler behaves the same as your snapshot handler.

Add these components to your [thin event handler](https://docs.stripe.com/webhooks/migrate-snapshot-to-thin-events.md#add-a-thin-webhook-route):

1. Enable a shadow mode flag (add it at the top of your file):

   ```javascript
   // Enable shadow mode via environment variable
   const SHADOW_MODE = process.env.SHADOW_MODE !== 'false';
   ```

2. Fetch the complete event (add after signature verification):

   ```javascript
   // Fetch the complete event from the notification
   const event = await thinNotification.fetchEvent();
   
   console.log(`Processing ${event.type} (thin ID: ${event.id})`);
   
   // For the thin version of snapshot events, log the original snapshot event ID
   if (event.snapshot_event) {
     console.log(`Correlated snapshot event: ${event.snapshot_event}`);
   }
   ```

3. Fetch related object and shadow log (add event handling logic):

   ```javascript
   // Fetch the latest state of the related resource
   if (event.type === 'v1.customer.created') {
     const customer = await thinNotification.fetchRelatedObject();
   
     if (SHADOW_MODE) {
       // SHADOW MODE: Log what you would do, but don't do it yet
       console.log(`[SHADOW] Would create customer record: ${customer.id}`);
       // recordMetric('customer.created.thin', 1);
     } else {
       // Production mode: Actually write to database
       await createCustomerInDatabase(customer);
     }
   }
   ```

4. Complete the handler with shadow mode:

   ```javascript
   const SHADOW_MODE = process.env.SHADOW_MODE !== 'false'; // ← NEW
   
   app.post(
     '/webhook/thin',
     express.raw({type: 'application/json'}),
     async (req, res) => {
       const sig = req.headers['stripe-signature'];
       const thinWebhookSecret = process.env.THIN_WEBHOOK_SECRET;
   
       try {
         const thinNotification = client.parseEventNotification(
           req.body,
           sig,
           thinWebhookSecret,
         );
   
         // ← NEW: Fetch the complete event
         const event = await thinNotification.fetchEvent();
   
         console.log(`Processing ${event.type} (thin ID: ${event.id})`);
   
         // ← NEW: Log snapshot event ID for correlation
         if (event.snapshot_event) {
           console.log(`Correlated snapshot event: ${event.snapshot_event}`);
         }
   
         // ← NEW: Fetch the latest state of the related resource and handle in shadow mode
         if (event.type === 'v1.customer.created') {
           const customer = await thinNotification.fetchRelatedObject();
   
           if (SHADOW_MODE) {
             console.log(`[SHADOW] Would create customer record: ${customer.id}`);
           } else {
             await createCustomerInDatabase(customer);
           }
         }
   
         res.sendStatus(200);
       } catch (err) {
         console.log(`Webhook Error: ${err.message}`);
         res.status(400).send(`Webhook Error: ${err.message}`);
       }
     },
   );
   ```

### What to look for in shadow mode

Run shadow mode for at least 24-48 hours and monitor:

- **Signature verification**: Confirm all thin events verify successfully.
- **Fetch latency**: Measure how long it takes to retrieve events and related objects.
- **Behavior consistency**: Compare shadow logs against your snapshot handler’s actual behavior.
- **Error rates**: Watch for any unexpected failures or missing data.

If your thin event handler’s shadow logs diverge from what the snapshot event handler actually does, investigate and fix the discrepancy now, while there’s no production impact.

For the thin version of snapshot events, the `snapshot_event` field contains the original snapshot event ID. Log both the thin `event.id` and `event.snapshot_event` to correlate events across both handlers during the transition.

## Cut over with idempotency

When shadow mode runs cleanly, enable real writes in your thin handler. Keep both destinations active during a brief overlap window to make sure you don’t miss any events.

### Implement idempotency

During the overlap, you might receive the same logical event twice: once as a snapshot event and once as a thin event. Use idempotency keys to prevent duplicate processing.

The `snapshot_event` field in thin events contains the original snapshot event ID. By using this field as your idempotency key, both handlers can deduplicate against the same key.

Here’s how this implementation prevents duplicates:

1. When a customer’s created, Stripe generates both events:

   - Snapshot event: `evt_abc123`
   - Thin event: `evt_xyz789` with `snapshot_event: "evt_abc123"`

2. Both handlers receive events simultaneously:

   - Snapshot handler: `idempotencyKey = event.id` > `"evt_abc123"`
   - Thin handler: `idempotencyKey = event.snapshot_event || event.id` → `"evt_abc123"`

3. Both handlers try to insert the same key:

   - Snapshot handler: `INSERT INTO ... VALUES ('evt_abc123', ...)` > succeeds
   - Thin handler: `INSERT INTO ... VALUES ('evt_abc123', ...)` > **unique constraint violation**

4. Result: The customer is created once.

First, set up an idempotency database table:

```sql
CREATE TABLE event_idempotency (
  idempotency_key TEXT PRIMARY KEY,
  event_type TEXT NOT NULL,
  processed_at INTEGER NOT NULL
);
```

Next, implement the idempotency helper:

```javascript
// Try to insert idempotency key. Returns true if successfully inserted, false if duplicate.
function tryInsertIdempotencyKey(idempotencyKey, eventType) {
  try {
    db.prepare(
      `
      INSERT INTO event_idempotency (idempotency_key, event_type, processed_at)
      VALUES (?, ?, ?)
    `,
    ).run(idempotencyKey, eventType, Date.now());
    return true; // Insert succeeded - event is new
  } catch (err) {
    if (err.code === 'SQLITE_CONSTRAINT') {
      return false; // Duplicate - event already processed (use your database-specific error code for unique constraint violations)
    }
    throw err; // Re-throw unexpected errors
  }
}
```

Update both handlers to use this pattern. First, update the *snapshot handler*:

```javascript
const stripe = require('stripe')(process.env.STRIPE_SECRET_KEY);

app.post(
  '/webhook/snapshot',
  express.raw({type: 'application/json'}),
  (req, res) => {
    const sig = req.headers['stripe-signature'];
    const snapshotWebhookSecret = process.env.SNAPSHOT_WEBHOOK_SECRET;

    try {
      const event = stripe.webhooks.constructEvent(
        req.body,
        sig,
        snapshotWebhookSecret,
      );

      // For snapshot events, idempotency key is just the event ID
      const idempotencyKey = event.id;

      // Try to insert idempotency key. If fails (duplicate), skip processing.
      if (!tryInsertIdempotencyKey(idempotencyKey, event.type)) {
        console.log(`Already processed: ${idempotencyKey}`);
        return res.sendStatus(200);
      }

      // Process the event
      if (event.type === 'customer.created') {
        createCustomerInDatabase(event.data.object);
      }

      res.sendStatus(200);
    } catch (err) {
      console.log(`Webhook Error: ${err.message}`);
      res.status(400).send(`Webhook Error: ${err.message}`);
    }
  },
);
```

Next, update the *thin handler*:

```javascript
const SHADOW_MODE = process.env.SHADOW_MODE !== 'false';

app.post(
  '/webhook/thin',
  express.raw({type: 'application/json'}),
  async (req, res) => {
    const sig = req.headers['stripe-signature'];
    const thinWebhookSecret = process.env.THIN_WEBHOOK_SECRET;

    try {
      const thinNotification = client.parseEventNotification(
        req.body,
        sig,
        thinWebhookSecret,
      );
      const event = await thinNotification.fetchEvent();

      // For the thin version of snapshot events, use snapshot_event if present, otherwise event ID
      const idempotencyKey = event.snapshot_event || event.id;

      // Check idempotency first to avoid unnecessary work
      if (!SHADOW_MODE) {
        // Try to insert idempotency key. If fails (duplicate), skip processing.
        if (!tryInsertIdempotencyKey(idempotencyKey, event.type)) {
          console.log(`Already processed: ${idempotencyKey}`);
          return res.sendStatus(200);
        }
      }

      // Process the event
      if (event.type === 'v1.customer.created') {
        const customer = await thinNotification.fetchRelatedObject();

        if (!SHADOW_MODE) {
          // Process the event
          createCustomerInDatabase(customer);
        } else {
          console.log(`[SHADOW] Would create customer: ${customer.id}`);
          console.log(`[SHADOW] Idempotency key: ${idempotencyKey}`);
        }
      }

      res.sendStatus(200);
    } catch (err) {
      console.log(`Webhook Error: ${err.message}`);
      res.status(400).send(`Webhook Error: ${err.message}`);
    }
  },
);
```

### Monitor the cutover

With both handlers writing to your database:

- **Watch duplicate detection**: Confirm that your idempotency logic catches overlapping events.
- **Compare write patterns**: Make sure thin and snapshot handlers produce identical database states.
- **Track error rates**: Alert on any increase in failures.
- **Monitor performance**: Measure the impact of additional API calls to fetch related objects.

If anything looks wrong, disable writes in the thin event handler and investigate. Your snapshot handler remains your point of reference until you’re confident in the thin path.

Keep the overlap window short (a few hours to a day at most). This limits the period during which you process events twice, and it simplifies troubleshooting if issues arise.

## Retire the snapshot destination

After the thin event handler processes events reliably for a comfortable period of time, you can retire the snapshot destination.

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

```javascript
// Correct: use express.raw()
app.post('/webhook/thin', express.raw({type: 'application/json'}), handler);

// Incorrect: express.json() parses the body
app.post('/webhook/thin', express.json(), handler);
```

## Recommendations

### Migrate by event type

We recommend that you migrate event-by-event by subscribing to specific thin event types in your new destination. For example, start with `v1.customer.created` and `v1.customer.updated`, validate, then add more event types.

### Dual handlers

We don’t recommend running dual handlers or letting them run indefinitely. Running dual handlers increases operational complexity, costs (bandwidth and processing), and increases the risk of divergent behavior. Complete the migration within a few weeks.

### API upgrades after migration

A key benefit of thin events is that the notification payload and destination configuration remain stable across API version upgrades. You fetch versioned resources and complete events when you need them using your current API version.

## See also

- [How events work](https://docs.stripe.com/events/how-events-work.md#thin-events)
- [Set up events](https://docs.stripe.com/events/set-up-events.md)
- [Manage webhook endpoints](https://docs.stripe.com/events/manage-webhook-endpoints.md)
- [API versioning](https://docs.stripe.com/api/versioning.md)
