---
title: "Stripe — Apps webhook events and local testing"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/events"
raw_files:
  - "stripe-stripe-apps-events-2026-11-07.md"
tags: [stripe, apps]
---

## Overview

The November 7, 2026 Stripe Apps guide described how public and private apps could receive webhook events from installing accounts, track installation changes and test delivery locally. It distinguished endpoint routing by environment, recipient and API version.

## Key takeaways and detail locators

- For events on installing accounts, the guide directed developers to handle webhooks in the backend and select **Listen to events on Connected accounts** in the Dashboard. For private apps listening only on their own account, it described backend handling and Dashboard endpoint registration separately. (L13–14, L66–71)
- Stripe recommended registering endpoints for every installation environment. Public apps installed in a general sandbox used the app’s managed sandbox for endpoint configuration. For public live and test mode sandbox installations, the guide referred to separate routing rules. Private apps registered endpoints in the installation environment. On installation events, `livemode=false` identified a sandbox but left its type undetermined. (L15, L26)
- Apps needed `event_read` and the permissions associated with each event they handled. Developers added each permission with `stripe apps grant permission` and supplied an explanation visible to users at installation. The example commands and manifest covered PaymentIntent and SetupIntent success events. (L16–64)
- Installation, update or reauthorization, and uninstallation corresponded to `apps.install.created`, `apps.install.updated` and `apps.install.deleted`, respectively. API versions before `2026-09-30` used `app.install.created`, `app.install.updated` and `app.install.deleted`. Each endpoint needed to subscribe to its version’s names or all events. A version mismatch prevented delivery of install events. The guide also listed `account.application.authorized` for connection or installation and `account.application.deauthorized` for disconnection or uninstallation. (L83–93)
- Each install event went to the developer, the installing account and any embedding platform that created the install. For installation on another account, the developer’s Connect endpoint received the installing account ID in `account`. The developer’s own account endpoints received a separate event without `account`. The embedding platform received the event on its own account endpoints. (L91)
- Creation and update events returned an App Install resource. Deletion returned only `id`, `object` and `deleted`. The guide advised matching a deletion by install ID or by the event’s `account` on the Connect endpoint. Resource fields and an example appear at L97–133. (L95)
- Local testing used the Stripe CLI, `stripe login` and two terminals for forwarding and triggering events. Marketplace apps used `stripe listen --forward-connect-to`, while private apps listening on their own account used `stripe listen --forward-to`. The public trigger example showed `--stripe-account` followed only by an event name, leaving the account identifier unspecified. The private example used `stripe trigger` with an event name. (L135–182)

## Related

- [[stripe]]
- [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-events-2026-11-07|stripe-apps/events · 2026-11-07]]
