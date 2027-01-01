---
title: "Adyen POS event notifications"
type: source
date_ingested: 2026-10-13
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/design-your-integration/notifications/event-notifications"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/design-your-integration/notifications/event-notifications/2026-12-27.md"
  - "adyen/docs/point-of-sale/design-your-integration/notifications/event-notifications/2026-09-15.md"
tags: [adyen, point-of-sale, terminal-api, event-notifications, asynchronous-responses]
---

## Overview

Adyen’s 2026-12-27 POS guide explains how terminal-generated EventNotification callbacks inform staff of terminal state. Merchants using asynchronous cloud Terminal API requests must configure event notifications so Adyen can deliver SaleToPOIResponse to their endpoint. A terminal event or HTTP acknowledgement alone does not establish payment success (lines 19–25, 259–274, 529–547, 590–593).

## Key takeaways

Prepare a JSON receiver. Test permits HTTP on 80, 8080 or 8888. HTTPS uses TLSv1.2 on 443, 8443 or 8843 and is mandatory for live. For direct LAN event callbacks, the terminal accepts self-signed certificates in both environments without checking chain or hostname. Adyen forwards events to public callback endpoints when the terminal has an active WebSocket connection to Adyen. For public HTTPS, Adyen requires a publicly trusted CA certificate and validates chain and hostname (lines 27–47).

Enable Terminal API and add Event URLs in Customer Area, or PATCH /terminalSettings with the Management API—Terminal Advanced settings read and write role. Check inheritance before removing settings (lines 49–76, 78–113, 118–134).

Store a new notification, acknowledge with HTTP success, then apply business logic. Acknowledge an already stored duplicate without storing or processing it again, even during original processing. This includes asynchronous responses. Failure at one of several URLs triggers resending to all configured URLs (lines 64, 113, 239–257).

> [!warning] Contradiction
> Conflict between the uniqueness wording and the examples appears in both captures. The wiki finds that distinct NetworkConnected and NetworkDisconnected examples reuse DeviceID 1517998565 despite the description of DeviceID as unique. DeviceID alone is therefore unsafe as a duplicate test (2026-09-15 lines 236, 387–397, 412–422 and 2026-12-27 lines 261, 412–422, 437–447).
>
> The 2026-10-13 wiki summary overstated the 2026-09-15 guidance by saying acknowledgement prevents repeated sends without qualification. September described retry prevention after receipt without guaranteeing exactly-once delivery (2026-09-15 lines 223–232). December retains that wording and the original processing order but explicitly requires acknowledging stored duplicates without repeating storage or business logic, including for asynchronous responses and while original processing continues. Failure at one of several URLs causes resends to all of them (2026-12-27 lines 64, 113, 239–257).
>
> December retains the environment-specific ports, asynchronous cloud setup requirement and event URL configuration. It adds LAN and public certificate rules, identifies an active terminal-to-Adyen WebSocket connection as a prerequisite for Adyen to forward events to the merchant’s public HTTP or HTTPS callback endpoint, and explains optional message encryption. It also corrects September’s references to display notifications in the event URL setup instructions (2026-09-15 lines 19–33, 48–56, 60–90, 504–508 and 2026-12-27 lines 21–47, 68–76, 80–104, 529–533). The unchanged fromActiveToSleep example concerns terminal sleep. Neither capture describes a payment timeout or an explicit Cancel action there (2026-09-15 lines 211–213 and 2026-12-27 lines 227–229).

## Related

- [[adyen]] · [[adyen-terminal-api]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This unversioned Adyen website guide, captured on 2026-09-15, explains how a merchant POS app receives **terminal-generated `EventNotification`** messages about terminal state and availability. It belongs to [[adyen-terminal-api]]. The same configured event endpoint also receives asynchronous Terminal API `SaleToPOIResponse` messages when the integration uses the asynchronous cloud endpoint. A terminal state event is distinct from a payment response, a transaction-progress `DisplayRequest`, and a platform-generated payment webhook; the event alone is not proof of payment outcome.

### Key takeaways · 2026-09-15

- The merchant configures a JSON-capable HTTP callback endpoint under Terminal API **Event URLs** in Customer Area, or `nexo.eventUrls` through Management API `/terminalSettings`. Customer Area distinguishes public from local URLs and offers optional basic authentication and message encryption. The Management API route requires the **Management API—Terminal Advanced settings read and write** role and uses `eventPublicUrls` or `eventLocalUrls` at company, merchant, store, or terminal level. Inspect higher-level inheritance before removing a setting.
- The snapshot specifies test receiver ports 80/8080/8888 for HTTP or 443/8443/8843 for HTTPS with TLSv1.2; live uses HTTPS ports 443/8443/8843 with TLSv1.2. The receiver must accept JSON. These documented ports and setup choices are snapshot evidence, not proof that a particular account or endpoint is configured.
- Store the notification, return a successful HTTP status (202 is an example), **then** apply business logic. Adyen says acknowledgement prevents repeated sends and warns that business-logic failure before acknowledgement can block later important notifications. Do not treat receipt or acknowledgement as payment success.
- `EventToNotify` identifies terminal events such as shutdown, maintenance, network connection/disconnection, out-of-order state, `Reject`, `SaleWakeUp`, and `UseAnotherCardForPreauth`; the page's table gives their meanings. Its examples wrap `EventNotification` in `SaleToPOIRequest` with a `MessageHeader` containing `MessageClass: Event`, `MessageCategory: Event`, `MessageType: Notification`, terminal `POIID`, and `DeviceID`.
- For **asynchronous cloud communications**, event notifications must be set up: Adyen sends the Terminal API request's `SaleToPOIResponse` to this endpoint. The guide says that response is the same as for local or synchronous cloud communication; the payment-response example has `MessageCategory: Payment`, `MessageClass: Service`, and `MessageType: Response`. It must be interpreted as a payment response, not as an `EventToNotify` terminal-state event.

### Detail locators · 2026-09-15

- Purpose and asynchronous-cloud requirement: raw lines 15-23.
- Customer Area endpoint, environment ports, URL/public-local/auth/encryption configuration: raw `## Set up event notifications in the Customer Area`, lines 25-56.
- Management API role, setting scope, inheritance, `nexo.eventUrls` local/public arrays, and illustrative request/response: raw `## Set up event notifications using API calls`, lines 58-220. The opening sentence of this section calls them “display notifications,” but the section's role, `eventUrls` fields and following examples address event URLs.
- Persist → acknowledge → business logic and retry-avoidance warning: raw `## Accept event notifications`, lines 223-232.
- Event table and JSON examples including `Reject`, `SaleWakeUp` and `UseAnotherCardForPreauth`: raw `## Event notification types`, lines 234-249, and `## Event notification examples`, lines 251-502.
- Asynchronous `SaleToPOIResponse` endpoint delivery and payment response example: raw `## Asynchronous Terminal API responses`, lines 504-578.

### Related · 2026-09-15

- Company: [[adyen]]
- Main concept: [[adyen-terminal-api]]
- Transaction progress: [[source-adyen-docs-point-of-sale-design-your-integration-notifications-display-notifications]]
- Platform-generated webhooks: `## Next steps` in the raw links to the separate standard-notifications guide; this source does not establish its payload or delivery rules.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/design-your-integration/notifications/event-notifications/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/design-your-integration/notifications/event-notifications/2026-09-15|Adyen POS event notifications]] — full captured event and asynchronous-response guide
