<!-- Source URL: https://docs.stripe.com/api/v2/core/event-destinations/event-types -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Event Destination event types

This is a list of all public [thin events](https://docs.stripe.com/event-destinations.md#thin-events) we currently send for updates to Event Destination, which are continually evolving and expanding. The payload of thin events is unversioned. During processing, you must fetch the versioned event from the API or fetch the resource’s current state.

## API event types

- [`v2.core.event_destination.ping`](https://docs.stripe.com/api/v2/core/event-destinations/event-types.md?query=v2.core.event_destination.ping): A ping event used to test the connection to an EventDestination.
