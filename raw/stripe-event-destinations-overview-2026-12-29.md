<!-- Source URL: https://docs.stripe.com/event-destinations/overview -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Events

Set up your application to receive and act on events from Stripe using webhook endpoints and cloud services.

Use thin events for new integrations. Thin events are lightweight, unversioned, and let you fetch the most up-to-date resource state. Use snapshot events if a third-party integration requires the full event payload, or if you need to access changed attributes on a resource without making an additional API call.

When activity occurs in your Stripe account (such as a successful payment, a new subscription, or a dispute) Stripe generates an event. You configure *event destinations* (An object that receives events and forwards them to your application via webhook or directly to your cloud infrastructure) listen for specific events and direct them in real time to [your application](https://docs.stripe.com/webhooks.md), [Amazon EventBridge](https://docs.stripe.com/event-destinations/eventbridge.md), or [Azure Event Grid](https://docs.stripe.com/event-destinations/eventgrid.md). Handler functions can then respond immediately.

You can direct events to [webhook endpoints](https://docs.stripe.com/webhooks.md), [Amazon EventBridge](https://docs.stripe.com/event-destinations/eventbridge.md), or [Azure Event Grid](https://docs.stripe.com/event-destinations/eventgrid.md). For new integrations, we recommend *thin events* (An event delivered as a lightweight notification containing the event type and the IDs of the Event object and the related resource. Retrieve the complete event or the latest resource state from the API when you need more data. Thin event notifications aren't tied to an API version), which are lightweight, unversioned, and fully typed in the Stripe SDKs.

[How events work](https://docs.stripe.com/events/how-events-work.md): Understand event formats, delivery behaviors, retries, ordering, and versioning.

[Set up events](https://docs.stripe.com/events/set-up-events.md): Create an event handler, test locally with the Stripe CLI, verify signatures, and deploy to production.

[Set up webhook endpoints](https://docs.stripe.com/webhooks.md): Configure Stripe to deliver events directly to your application.

[Send events to Amazon EventBridge](https://docs.stripe.com/event-destinations/eventbridge.md): Configure Stripe to deliver events directly to your AWS infrastructure.

[Send events to Azure Event Grid](https://docs.stripe.com/event-destinations/eventgrid.md): Configure Stripe to deliver events directly to your Azure infrastructure.

[Set up and deploy a webhook](https://docs.stripe.com/webhooks/quickstart.md): Use the interactive webhook builder to quickly scaffold a working event destination and handler function.

[Migrate to thin events](https://docs.stripe.com/webhooks/migrate-snapshot-to-thin-events.md): Move from snapshot events to thin events without disrupting production.
