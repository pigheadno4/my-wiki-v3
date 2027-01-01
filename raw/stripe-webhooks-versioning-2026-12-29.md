<!-- Source URL: https://docs.stripe.com/webhooks/versioning -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Handle webhook versioning

Learn how to upgrade the API version of your webhook endpoint.

Each webhook endpoint has a specific API version. Stripe uses that version to structure the event payloads it sends to the endpoint. When you upgrade your integration to a new API version, you also need to upgrade your webhook endpoints.

To avoid webhook versioning, use [thin events](https://docs.stripe.com/api/v2/core/events/event-types.md). Both API v1 and API v2 resources generate thin events, and thin event notification payloads are unversioned. You can upgrade your API version or SDK without changing your event destination configuration. To move your existing webhook endpoints, see [Migrate from snapshot events to thin events](https://docs.stripe.com/webhooks/migrate-snapshot-to-thin-events.md).

If you use snapshot events, use this guide to safely upgrade your webhook endpoints to a new API version, including versions with breaking changes.

> #### Static language SDKs
> 
> If you use the .NET, Java, or Go SDK, your webhook endpoint’s API version must match your SDK’s API version so the SDK can deserialize events.

## Check the new API version for breaking changes

Every API version prior to [2024-09-30.acacia](https://docs.stripe.com/changelog/acacia.md#2024-09-30.acacia) has breaking changes.

Starting with the 2024-09-30.acacia release, Stripe follows a [new API release process](https://stripe.com/blog/introducing-stripes-new-api-release-process) where we release new API versions monthly with no breaking changes. Twice a year, we issue a new major release (for example, [Basil](https://docs.stripe.com/changelog/basil.md)) that starts with an API version containing breaking changes. You can safely upgrade to any monthly release without updating your code. Upgrading to a new major release can require changes to your existing integration.

You can safely upgrade your webhook endpoints to any API version in the same major release without making changes to your integration.

## Create a new disabled webhook endpoint

Create a new webhook endpoint with the following parameters:

- `url`: the same URL as your original webhook endpoint, but add a query parameter to distinguish between events sent to the two different endpoints. For example `https://example.com/webhooks?version=2024-04-10`.
- `enabled_events`: the same events as your original webhook endpoint.
- `api_version`: the API version you want to upgrade to. If you’re upgrading to the latest API version, you can use the Dashboard or the API to create the endpoint. For other versions, use the API to set a specific version.

After you create the new webhook endpoint, disable it. You’ll enable it in the next step. If you use the Dashboard, you can create it disabled by deselecting **Activate destination**.
![Two endpoints, but only the old one is sending events](https://b.stripecdn.com/docs-statics-srv/assets/diagram-1.ac21ab637180179813f503649b543e99.png)

## Update your webhook code to ignore events sent to the new endpoint

Update your event processing code:

- If the query parameter is for the older API version, process it as usual.
- If the query parameter is for the newer API version, ignore the event and return a 200 response to prevent delivery retries.

Next, enable the new webhook endpoint that you created in the previous step. At this point every event is sent twice: once with the old API version and once with the new one.
![Two endpoints sending events, but only processing the old one](https://b.stripecdn.com/docs-statics-srv/assets/diagram-2.f6b4d3cc0c78971b721fe173f19d5e28.png)

## Update your webhook code to process events for the new endpoint

Update the version of the Stripe library you’re using to match the version of your new webhook endpoint. Make sure to read the changelog and handle any breaking changes.

Update your event processing code:

- If the query parameter is for the older version, ignore the event. We recommend returning a 400 status to let Stripe automatically retry the event. This ensures that if you need to revert, events are re-sent to the older webhook endpoint.
- If the query parameter is for the new version, process it.
![Two endpoints sending events, but only processing the new one](https://b.stripecdn.com/docs-statics-srv/assets/diagram-3.8a8b9da70ed66eca60434d406c82f476.png)

## Monitor your new webhook endpoint

If events aren’t being correctly handled by your new code, try the following:

1. Revert to the earlier version of your code.
2. Temporarily disable the new webhook endpoint.
3. Process the failed events (if you returned a 400 status as described in the previous step, Stripe automatically resends all the events).
4. Investigate and fix the issue.
5. Enable the new webhook endpoint and resume monitoring.

## Disable the old webhook endpoint

After the upgrade is successful, disable the old webhook endpoint to stop your server from returning `400` status. If you don’t disable it, this might cause issues with integrations that rely on a `200` response.

After you disable the old webhook endpoint, Stripe won’t re-deliver events that returned a `400`.
![Two endpoints, but only the new one is sending events](https://b.stripecdn.com/docs-statics-srv/assets/diagram-4.907bbd1016f9fbe79283e8c35be7f3cd.png)
