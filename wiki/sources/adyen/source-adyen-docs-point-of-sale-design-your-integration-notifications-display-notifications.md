---
title: "Adyen Docs: Display notifications for POS apps"
type: source
date_ingested: 2026-10-13
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/design-your-integration/notifications/display-notifications"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/design-your-integration/notifications/display-notifications/2026-12-27.md"
  - "adyen/docs/point-of-sale/design-your-integration/notifications/display-notifications/2026-09-15.md"
tags: [adyen, point-of-sale, terminal-api, display-notifications, webhooks]
---

## Overview

The 2026-12-27 guide explains how a POS app receives terminal-generated DisplayRequest webhooks and uses ReferenceID to show staff the progress or outcome of a tender. TENDER_FINAL covers completion and abandonment. Its ReferenceID includes both event and Result, along with TimeStamp and TransactionID. The event name alone does not establish payment success (lines 21–23, 252–257, 263–288, 948).

## Key takeaways

Prepare a JSON endpoint. Test permits HTTP on 80, 8080 or 8888. Test and live support HTTPS on 443, 8443 or 8843 with TLSv1.2. Live requires HTTPS (2026-12-27, lines 29–37).

For local HTTPS, the terminal sends directly over the LAN and checks neither certificate chain nor hostname. Self-signed certificates are allowed in test and live. For public URLs, Adyen forwards notifications when the terminal has an active WebSocket connection to Adyen. Public HTTPS requires a publicly trusted CA certificate. Adyen checks chain and hostname (lines 39–45).

Configure Display URLs in Customer Area for a merchant account, store or terminal. Management API PATCH /terminalSettings also supports company accounts and requires the Management API - Terminal settings Advanced read and write role. Check inheritance before removing settings (lines 49–76, 80–106).

Store each notification, acknowledge receipt with a successful HTTP status, then apply business logic. Acknowledgement prevents repeated sends. Earlier logic errors can block important event notifications (lines 239–248).

> [!info] Documentation changes
> The 2026-09-15 guide repeated endpoint and port prerequisites under both setup methods and distinguished local and public URLs without explaining certificate validation or forwarding (lines 27–35, 52–56, 66–78, 87–103). The 2026-12-27 guide consolidates preparation and documents direct LAN delivery, self-signed HTTPS certificates in test and live without terminal chain or hostname checks, and public forwarding through Adyen when the terminal has an active WebSocket connection. Public HTTPS requires a publicly trusted CA certificate and Adyen validates chain and hostname. HTTP uses no certificate and remains test-only (lines 27–47). The captures do not establish when this behavior began.
>
> The 2026-10-13 wiki summary overstated configuration scope by listing company-level setup without distinguishing the two methods. Both captures list merchant account, store or terminal in Customer Area and additionally allow company-level Management API configuration (2026-09-15, lines 39–43, 68–70, 80–84 and 2026-12-27, lines 55–59, 84–86, 90–94). Both retain the same acknowledgement sequence and show event and Result together for TENDER_FINAL despite the introductory either/or wording (2026-09-15, lines 229–245, 267, 938 and 2026-12-27, lines 239–255, 277, 948).
>
> The wiki identifies an unchanged example discrepancy. Both parameter tables describe encrypted as Boolean, while the terminal-level PATCH example quotes true as a string (2026-09-15, lines 91, 100, 105–116 and 2026-12-27, lines 101, 110, 115–126). The example does not establish accepted runtime types. The timeouts entry in each full configuration response illustrates fromActiveToSleep only. It establishes neither a payment timeout nor an explicit Cancel action (2026-09-15, lines 127–129, 217–219 and 2026-12-27, lines 137–139, 227–229).

## Related

- [[adyen]] · [[adyen-terminal-api]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen Docs webpage describes terminal-generated **display notifications** during a transaction or tender. A configured endpoint receives a webhook containing a Terminal API `DisplayRequest`; its `ReferenceID` carries an `event` about terminal–shopper interaction or a `Result` associated with transaction outcome. The intended use here is to show staff a progress message in a POS app. Treat this as the display-notification surface, distinct from the linked event-notification and platform-generated webhook pages; a display message by itself is not documented here as a complete payment state machine. See [[adyen-terminal-api]] and [[adyen]].

### Key takeaways · 2026-09-15

- Configure a JSON-capable HTTP callback endpoint and a display URL through either Customer Area device settings or Management API `/terminalSettings`. The API path requires the **Management API - Terminal settings Advanced read and write** role; its `nexo.displayUrls` settings distinguish local and public URLs. Configuration can be at company, merchant, store, or terminal level. Check higher-level inheritance before removing settings. [Raw: Set up display notifications in the Customer Area; Set up display notifications using API calls]
- The snapshot lists test callback ports for HTTP (80, 8080, 8888) or HTTPS (443, 8443, 8843) with TLSv1.2, while live lists HTTPS (443, 8443, 8843) with TLSv1.2. Customer Area also offers optional basic-auth credentials and encryption; the Management API example is illustrative, not a general schema guarantee. [Raw: setup headings, endpoint requirements and examples]
- On receipt, store the display notification, return a successful HTTP status (202 is an example), then apply business logic. Adyen says acknowledgement prevents repeated sends and warns that logic errors before acknowledgement can prevent important event notifications from reaching the system. [Raw: Accept display notifications]
- `ReferenceID` uses `event` for terminal–customer interaction or `Result` for the transaction outcome. The type table includes tender start/final, card/PIN/signature, DCC, gratuity, gift-card load and balance-query progress. `TENDER_FINAL` covers a completed **or abandoned** tender and includes `Result`, timestamp, and transaction ID; do not equate the event name alone with payment success. [Raw: Display notification types]

### Detail locators · 2026-09-15

- Raw `Set up display notifications in the Customer Area` and `Set up display notifications using API calls` give the two configuration paths, callback prerequisites, scope, URL choices, and illustrative request/response.
- Raw `Accept display notifications` gives the acknowledgement sequence and the warning about applying business logic first.
- Raw `Display notification types` gives the `ReferenceID` distinction and event table; raw `Examples` gives JSON and Java illustrations, including `MessageCategory: Display` and `CashierDisplay`. Example values are historical samples, not independently verified current SDK or terminal requirements.

### Related · 2026-09-15

- [[adyen-terminal-api]] — existing Terminal API concept hub
- [[adyen]] — company and knowledge-status page

## Raw Sources

- [[raw/adyen/docs/point-of-sale/design-your-integration/notifications/display-notifications/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/design-your-integration/notifications/display-notifications/2026-09-15|Display notifications — Adyen Docs snapshot, 2026-09-15]]
