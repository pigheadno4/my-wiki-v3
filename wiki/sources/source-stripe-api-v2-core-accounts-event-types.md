---
title: "November 2026 Accounts v2 Thin Event Types"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/accounts/event-types"
raw_files:
  - "stripe-api-v2-core-accounts-event-types-2026-12-29.md"
  - "stripe-api-v2-core-accounts-event-types-2026-11-07.md"
tags: [stripe, accounts-v2, thin-events, connect, api-reference]
---

## December 29, 2026 · Account event types

Stripe’s Accounts v2 public thin event catalog distinguishes an existing Account connecting to your platform or app from Account creation, and disconnection from closure.

- Use `v2.core.account.connected` for an existing Account connecting to your platform or app and `v2.core.account.disconnected` for an Account disconnecting from it.
- Thin event payloads are unversioned. During processing, fetch the versioned event from the API or retrieve the resource’s current state.

The 2026-11-07 catalog listed creation, update and closure without separate connection events (lines 11–23). The 2026-12-29 catalog adds `v2.core.account.connected` and `v2.core.account.disconnected` (lines 11–15). Both captures retain the same retrieval requirement (line 7). The additions do not establish a rollout date.

Evidence — [[raw/stripe-api-v2-core-accounts-event-types-2026-12-29|Account event types, December 29]] · Line 7 and API event types, lines 11–25, especially lines 12 and 14.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Account events and follow-up retrieval

The November catalog lists public thin events for Account changes. The names and triggers are dated. A thin notification has an unversioned payload. During processing, Stripe says to fetch the versioned event from the API or fetch the resource's current state. These lookups answer different questions: what the event recorded and what the resource looks like now. (Raw line 7.)

| Event names | Documented trigger |
| --- | --- |
| `v2.core.account.created`, `v2.core.account.updated`, `v2.core.account.closed` | Account creation, update, or closure. |
| `v2.core.account[configuration.customer].updated`, `v2.core.account[configuration.merchant].updated`, `v2.core.account[configuration.recipient].updated` | Changes to the named configuration. |
| `v2.core.account[configuration.customer].capability_status_updated`, `v2.core.account[configuration.merchant].capability_status_updated`, `v2.core.account[configuration.recipient].capability_status_updated` | Changes to a capability's status for the named configuration. |
| `v2.core.account[defaults].updated` | Account defaults created or updated. |
| `v2.core.account[identity].updated` | Identity update. |
| `v2.core.account[requirements].updated`, `v2.core.account[future_requirements].updated` | Active and future requirement updates, respectively. |

The catalog describes triggers without defining event delivery, ordering, or eligibility. (Raw lines 11–23.)

- [[raw/stripe-changelog-basil-2025-04-30-new-accounts-v2-events-2026-11-07]] — 2025-04-30.preview reference. Four Accounts v2 event additions, including v2.core.account[defaults].updated for defaults-hash integration changes.

- [[source-stripe-api-v2-core-accounts-object#September 2026 Endive Accounts v2 rejected capability status]] — 2026-09-30.endive reference. Dated stable Accounts v2 capability status, rejection details and listed events.

- [[source-stripe-api-v2-core-accounts-object#September 2026 preview Accounts v2 rejected capability status]] — 2026-09-30.preview reference. Dated preview Accounts v2 capability status, rejection details and listed events.

- [[source-stripe-satispay#September 2026 Endive Satispay Accounts v2 capability]] — September Endive documents the Merchant capability-status event with updated_capability=satispay_payments, separately from the rejected-status release.

- [[source-stripe-connect-webhooks#November 2026 Connect webhooks]] — Connect endpoint event scope, account identity and test-mode delivery.

- [[source-stripe-issuing-connect-v2]] — November 2026 Stripe guide — Set up an Issuing and Connect integration.

## Related Pages

- [[stripe|Stripe]]
- [[stripe-accounts-v2#Requirements and events|Accounts v2 requirements and events]]
- [[source-stripe-api-v2-core-events-event-types|Public thin event type catalog]]
- [[source-stripe-api-events-types|Public v1 snapshot event types]]
- [[source-stripe-accounts-v2-use-accounts-as-customers#Interoperability and events|Accounts v2 customer events]]
- [[stripe-node-sdk#Thin Notification Handlers in 22.6.0|Stripe Node SDK thin notification handlers]]

## Raw Sources

- [[raw/stripe-api-v2-core-accounts-event-types-2026-12-29|December 29, 2026 · Account event types]]

- [[raw/stripe-api-v2-core-accounts-event-types-2026-11-07|November 2026 Accounts v2 public thin event types reference]]
