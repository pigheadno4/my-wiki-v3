---
title: "Stripe — Send events to Azure Event Grid"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/event-destinations/eventgrid"
raw_files:
  - "stripe-event-destinations-eventgrid-2026-12-29.md"
  - "stripe-event-destinations-eventgrid-2026-11-07.md"
tags: [stripe, events, event-grid, azure, workbench]
---

## December 29, 2026 · Send events to Azure Event Grid

Route selected Stripe events through an Azure Event Grid partner topic to an Azure event subscription and handler. Register `Microsoft.EventGrid` in the Azure subscription and authorize Stripe to create topics in the chosen resource group.

- Stripe recommends 90 days for partner authorization in most implementations. Expiry affects new topic creation only. Activate each topic within 7 days of creating the Stripe destination or Azure deletes the topic, Stripe disables the destination and you must create a new one. Without an Azure event subscription and handler, Event Grid retains arrivals for 24 hours without forwarding them.
- Use a webhook endpoint for real-time `issuing_authorization.request` decisions or to influence Checkout redirects. Event Grid cannot subscribe to the former and can receive `checkout.session.completed` without affecting redirects.

On 2026-11-07, the Azure region link pointed to AWS, the API section described a billing validation example without showing the request, and the Checkout identifier appeared as `checkout_sessions.completed` (lines 74, 79–85, 226). On 2026-12-29, the link points to Microsoft’s Azure regions list, a new `2026-12-16.preview` curl example creates a thin Azure Event Grid destination, and the guide uses `checkout.session.completed` (lines 74, 79–103, 246). The 7-day activation deadline and Checkout redirect limitation remain unchanged (2026-11-07 lines 87, 226 and 2026-12-29 lines 107, 246).

Evidence — [[raw/stripe-event-destinations-eventgrid-2026-12-29|Send events to Azure Event Grid, December 29]] · 2026-12-29 lines 15–47, 49–103, 105–120, 202–207 and 239–246

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Stripe Azure Event Grid destination

The November 7 [[stripe]] guide routes Stripe events to an Azure partner topic and uses an Azure event subscription to forward them to a handler. Register `Microsoft.EventGrid` in the Azure subscription and authorize Stripe to create partner topics in the selected resource group. The guide recommends 90 days for authorization in most implementations. Expiry affects new topics, while existing topics and delivery continue (raw lines 5–47).

### Destination setup and Azure activation

Create a live or sandbox destination in Workbench or use the Event Destinations API. Provide the Azure subscription ID, resource group, region and event selection. The guide's **Azure region** hyperlink leads to AWS region documentation. The API discussion describes selectors `@accounts` for connected accounts, `@organization_members` for members of an organization and `@organization_members/@accounts` for connected accounts across the organization (raw lines 49–83).

Activate the partner topic within seven days of the Stripe event destination’s creation. For an active destination, Stripe sends events to Event Grid after the Azure topic is activated. After expiry, Azure deletes the pending topic, Stripe disables the destination and a new destination is required. Live topic names match the destination ID and sandbox topic names remove the `test_` prefix. Configure an Azure event subscription and handler after activation. Without those components, the guide says Event Grid persists arrivals for 24 hours without forwarding them to a handler (raw lines 85–116 and 182–187).

### Delivery and payloads

- Stripe-to-Event Grid retries use exponential backoff for up to three days in live mode and three retries over a few hours in sandbox. If disabled or deleted at retry time, further attempts for that event stop. Re-enabling before the attempt can preserve them. The guide describes Dashboard **Resend** for up to 15 days after event creation (raw lines 155–165).
- Event order is not guaranteed. Track Stripe event IDs for duplicates. CloudEvents v1.0 wraps the original Stripe event in `data`. Thin notifications include references for a subsequent full event or resource fetch; the resource fetch obtains current state (raw lines 151–153, 167–176 and 189–217).
- The guide attributes the Event's original structure to the account API version when it occurs, regardless of per-request overrides. Later account upgrades or newer-version v1 retrieval do not change the existing Event. It separately describes a default/latest choice for test destinations and rendering for the specified destination version (raw lines 178–180).

Event Grid cannot subscribe to `issuing_authorization.request` for real-time authorization. It can receive Checkout completion notifications without affecting Checkout redirect behavior. The integration guide prints `checkout_sessions.completed`; see the separate snapshot catalog below for Checkout event names (raw lines 219–226).

## Related Pages

- [[stripe-event-destinations#Destinations and delivery|Event Destinations delivery]]
- [[source-stripe-api-v2-core-event-destinations-object#April 2026 Dahlia Azure Event Grid destinations|April 2026 Dahlia Azure transport and status]]
- [[source-stripe-api-v2-core-event-destinations-create#Choose transport, payload, and event scope|Core Event Destination Create]]
- [[source-stripe-api-events-types#Trigger distinctions|Checkout snapshot event names]]

## Raw Sources

- [[raw/stripe-event-destinations-eventgrid-2026-12-29|December 29, 2026 · Send events to Azure Event Grid]]

- [[raw/stripe-event-destinations-eventgrid-2026-11-07|November 2026 capture]]
