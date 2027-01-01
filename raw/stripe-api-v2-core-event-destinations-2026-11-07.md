<!-- Source URL: https://docs.stripe.com/api/v2/core/event-destinations -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Event Destinations

## Endpoints

### Create an Event Destination

- [POST /v2/core/event_destinations](https://docs.stripe.com/api/v2/core/event-destinations/create.md)

### Update an Event Destination

- [POST /v2/core/event_destinations/:id](https://docs.stripe.com/api/v2/core/event-destinations/update.md)

### Retrieve an Event Destination

- [GET /v2/core/event_destinations/:id](https://docs.stripe.com/api/v2/core/event-destinations/retrieve.md)

### List Event Destinations

- [GET /v2/core/event_destinations](https://docs.stripe.com/api/v2/core/event-destinations/list.md)

### Delete an Event Destination

- [DELETE /v2/core/event_destinations/:id](https://docs.stripe.com/api/v2/core/event-destinations/delete.md)

### Disable an Event Destination

- [POST /v2/core/event_destinations/:id/disable](https://docs.stripe.com/api/v2/core/event-destinations/disable.md)

### Enable an Event Destination

- [POST /v2/core/event_destinations/:id/enable](https://docs.stripe.com/api/v2/core/event-destinations/enable.md)

Set up an event destination to receive events from Stripe across multiple destination types, including [webhook endpoints](https://docs.stripe.com/webhooks.md), [Amazon EventBridge](https://docs.stripe.com/event-destinations/eventbridge.md), and [Azure Event Grid](https://docs.stripe.com/event-destinations/eventgrid.md). Event destinations support receiving [thin events](https://docs.stripe.com/api/v2/events.md) and [snapshot events](https://docs.stripe.com/api/events.md).
