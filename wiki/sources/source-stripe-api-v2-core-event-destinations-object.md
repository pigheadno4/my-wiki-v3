---
title: "November 2026 Core Event Destination Object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/event-destinations/object"
raw_files:
  - "stripe-changelog-dahlia-2026-03-25-adds-support-for-azure-event-grid-as-an-event-destination-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-03-25-updates-eventsfrom-parameter-on-event-destinations-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-04-22-azure-event-grid-event-destination-2026-11-07.md"
  - "stripe-api-v2-core-event-destinations-object-2026-11-07.md"
tags: [stripe, api-v2, event-destinations, webhooks, api-reference]
---

## Event selection, origin, and payload

A `v2.core.event_destination` selects event types through `enabled_events`. Its nullable `events_from` selects source accounts: `@self` for the destination owner, `@accounts` for other managed v1 and v2 accounts, `@organization_members` for direct organization members, and `@organization_members/@accounts` for accounts connected to a platform account in the organization. Metadata does not affect event matching or delivery. (Raw lines 37–76.)

A snapshot contains full resource objects rendered using the destination's `snapshot_api_version`. That version cannot be changed after creation. A thin notification has an unversioned payload and identifies the related resource for retrieval of the complete event or the resource's current state. (Raw lines 60–67 and 81–82.)

### March 2026 Dahlia event-source migration

The March 25, 2026 Dahlia changelog changes Event Destination `events_from` from a nullable enum array to a nullable string array. It names four selectors: `@self` for the destination owner, `@accounts` for connected accounts of the platform, `@organization_members` for accounts in the organization, and `@organization_members/@accounts` for connected accounts of the organization's platforms.

The [[source-stripe-api-v2-core-event-destinations-create#Choose transport, payload, and event scope|Create]] request still accepts `self` and `other_accounts`. Stripe converts those inputs to `@self` and `@accounts`. Update response comparisons to expect the new strings and replace assumptions tied to the old two-value union. The REST row lists the Create input and returned object. SDK tables distinguish their binding coverage: Python and Node.js list both, PHP and Go list the object only, Java lists Create only, and Ruby and .NET are marked unaffected in Changes.

The direct REST upgrade uses `Stripe-Version: 2026-03-25.dahlia`. The capture leaves allowed selector combinations, omitted behavior, Update support, and normalization of previously stored destinations unspecified. See [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

## Transport and delivery status

The transport is fixed at creation and can be Amazon EventBridge, Azure Event Grid, or a webhook endpoint. Live-mode webhooks require HTTPS, while sandboxes also support HTTP. Stripe attempts delivery to an enabled destination when the provider configuration is active. Disabled destinations receive no delivery attempts, and nullable `status_details` supplies lifecycle context when available. (Raw lines 84–112.)

The example shows an enabled test-mode webhook for `v1.billing.meter.error_report_triggered` with the thin payload style and null snapshot version and signing secret. Those fields establish neither delivery nor general secret visibility. (Raw lines 9–35.)

### March 2026 preview Azure Event Grid destinations

The March 25, 2026 preview changelog adds Azure Event Grid as a direct delivery transport for Stripe events. Create accepts `type=azure_event_grid` and an `azure_event_grid` configuration input. The REST table also adds the configuration to the Event Destination object and lists `no_azure_partner_topic_exists` as a disabled-state reason under its `status_details.disabled` enum. That reason belongs to the returned object status. The [[source-stripe-api-v2-core-event-destinations-create#Choose transport, payload, and event scope|Create transport and configuration reference]] covers request inputs and their separate scope.

The direct REST upgrade uses `Stripe-Version: 2026-03-25.preview`. The release leaves the nested Azure configuration schema, recovery steps, and delivery guarantees unspecified. See [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

- [[source-stripe-event-destinations-eventgrid#November 2026 Stripe Azure Event Grid destination]] — Event Grid subscription, partner topic setup and destination scope.

### April 2026 Dahlia Azure Event Grid destinations

The April 22, 2026 Dahlia release documents direct Stripe event delivery to Azure Event Grid. In [[source-stripe-api-v2-core-event-destinations-create#Choose transport, payload, and event scope|Event Destination Create]], use `type=azure_event_grid`. If supplying Azure Event Grid configuration, pass it in `azure_event_grid`. The REST table also adds the configuration to the returned object. It lists `no_azure_partner_topic_exists` as a returned disabled-state reason under `status_details.disabled`, distinct from Create request failures.

The direct upgrade uses `Stripe-Version: 2026-04-22.dahlia`. See the separately versioned [[#March 2026 preview Azure Event Grid destinations|March Azure Event Grid preview]] and [[stripe-index#Stripe API changelog navigation|API changelog navigation]]. The April note leaves nested configuration, partner topic provisioning, recovery, and delivery guarantees unspecified.

- [[source-stripe-event-destinations-eventgrid#November 2026 Stripe Azure Event Grid destination]] — Event Grid subscription, partner topic setup and destination scope.

## Related Pages

- [[stripe|Stripe]]
- [[stripe-event-destinations#Destinations and delivery|Event Destination delivery]]
- [[source-stripe-api-v2-core-event-destinations|Core Event Destinations API]]
- [[source-stripe-api-v2-core-event-destinations-create#Request the signing secret at creation|Signing-secret access at creation]]
- [[source-stripe-api-v2-core-event-destinations-list|List Core Event Destinations]]
- [[stripe-thin-events#Payload and retrieval|Stripe Thin Events]]

- [[raw/stripe-api-v2-core-event-destinations-delete-2026-11-07]] — Event Destinations Delete reference.

- [[raw/stripe-api-v2-core-event-destinations-disable-2026-11-07]] — Event Destinations Disable reference.

- [[raw/stripe-api-v2-core-event-destinations-enable-2026-11-07]] — Event Destinations Enable reference.

- [[raw/stripe-api-v2-core-event-destinations-retrieve-2026-11-07]] — Event Destinations Retrieve reference.

## Raw Sources

- [[raw/stripe-changelog-dahlia-2026-03-25-adds-support-for-azure-event-grid-as-an-event-destination-2026-11-07|March 2026 preview Azure Event Grid changelog]]
- [[raw/stripe-changelog-dahlia-2026-03-25-updates-eventsfrom-parameter-on-event-destinations-2026-11-07|March 2026 Dahlia Event Destination event-source migration changelog]]
- [[raw/stripe-changelog-dahlia-2026-04-22-azure-event-grid-event-destination-2026-11-07|April 2026 Dahlia Azure Event Grid changelog]]
- [[raw/stripe-api-v2-core-event-destinations-object-2026-11-07|November 2026 Core Event Destination object reference]]
