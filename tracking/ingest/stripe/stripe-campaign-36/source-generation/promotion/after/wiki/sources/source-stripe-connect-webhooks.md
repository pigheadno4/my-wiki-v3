---
title: "Connect Webhooks"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/webhooks"
raw_files:
  - "stripe-connect-webhooks-2026-11-07.md"
tags: [stripe, connect, webhooks]
---

## November 2026 Connect webhooks

The November 7 [[stripe|Stripe]] Connect guide assigns webhook scope according to which resource produced the event and, for certain Account objects, the event generation. Select **Events from** in Workbench or set `connect=false` for **Your account** and `connect=true` for **Connected accounts** when creating a webhook endpoint. [Capture, lines 11–29](../../raw/stripe-connect-webhooks-2026-11-07.md#L11-L29)

- **Your account** covers most resources in your account, including the listed v2 Account and Customer events, direct charges on your account, and indirect charges on your account for connected accounts.
- **Connected accounts** includes resources in connected accounts and some resources in your own account. The listed examples include direct charges for customers of your connected accounts, `v2.core.account.*` for v2 Accounts representing customers and recipients of your connected accounts, and v1 `account.updated` for either v1 or v2 Accounts in that customer or recipient role.
- The guide separately describes **v2 Account objects representing connected accounts themselves**. Their v2 Events use **Your account** and their v1 Events use **Connected accounts**, including when both events come from the same v2 Account object.

### Environment and follow-up API requests

Development webhook URLs receive test events only. Production URLs can receive both live and test events, so the guide recommends checking `livemode`. Sandbox accounts need separate endpoints to receive their events. For an event belonging to a connected account, its top-level `account` identifies the connected account that owns the triggering object. Make follow-up API requests for that object as that connected account. [Capture, lines 31–48](../../raw/stripe-connect-webhooks-2026-11-07.md#L31-L48)

- [[source-stripe-issuing-consumer-issuing-webhooks]] — November 2026 Stripe guide — Consumer Credit Issuing webhook events.

### Event and testing examples

| Event | Availability or action described in the guide |
| --- | --- |
| `account.application.deauthorized` | Available for connected accounts with Stripe Dashboard access, including Standard. Can trigger cleanup when an account disconnects. |
| `account.external_account.updated`, `person.updated` | Available for connected accounts the platform controls, including Custom, Express, and Standard with platform controls enabled. |
| `account.updated` | Available for all connected accounts and useful for monitoring requirements and status. |
| `payment_intent.succeeded` | Available for all payments, including destination and direct charges. Separate Ruby examples pass connected-account context for the direct charge. |
| `payout.failed` | A failure disables the external account involved. The guide says automatic and manual payouts cannot be processed until that external account is updated. |

The Ruby examples verify the webhook signature, return HTTP 400 for invalid JSON or signature, and dispatch placeholder handlers. The local simulation pairs `stripe listen --forward-connect-to` with `stripe trigger --stripe-account` for connected accounts, and `stripe listen --forward-to` with the unscoped trigger example for your account. These are documented examples of delivery and handler routing. [Event matrix and handlers](../../raw/stripe-connect-webhooks-2026-11-07.md#L50-L526) · [Local testing example](../../raw/stripe-connect-webhooks-2026-11-07.md#L528-L544)

## Related Pages

- [[source-stripe-api-webhook-endpoints-create#Configure delivery and event selection]]
- [[source-stripe-api-v2-core-accounts-event-types#Account events and follow-up retrieval]]
- [[source-stripe-cli-webhooks#Listen and forward]]

## Raw Sources

- [[raw/stripe-connect-webhooks-2026-11-07|Connect webhooks guide]]
