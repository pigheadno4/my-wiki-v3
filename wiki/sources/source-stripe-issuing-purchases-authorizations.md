---
title: "Stripe Issuing — Issuing authorizations"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/purchases/authorizations"
raw_files:
  - "stripe-issuing-purchases-authorizations-2026-12-29.md"
  - "stripe-issuing-purchases-authorizations-2026-11-07.md"
tags: [stripe, issuing, authorizations, webhooks, capture]
---

## December 29, 2026 · Issuing authorizations

Stripe caps ordinary partial approvals at `pending_request.amount` even if you submit more. For fuel dispensers, distinguish a controllable status check, which permits a higher approval, from an estimated request, which caps approval at the estimate.

- When `is_amount_controllable=true`, set `amount` in the webhook response. A partial cashback approval must cover the full `cashback_amount`. At MCC `5542`, a 1 USD status check carries a default 100 USD hold. Approving a higher amount can cost you some dispute rights. If partial authorization is unavailable, approve the network default or decline in full. Stripe ignores any amount you specify on approval.
- On expiry without capture, Stripe releases the hold and sends `issuing_authorization.updated` with `expired` from `2025-03-31.basil` onward and `reversed` on earlier versions. The remaining `amount` can still be captured late.

On November 7, 2026, the expiry prose included `2025-03-31.basil` in both status ranges, although the table assigned `expired` to Stripe expiry on Basil and newer. December 29, 2026 confines `reversed` to earlier versions for uncaptured expiry (both captures, lines 56–69). December adds the partial approval ceiling and the result of exceeding it, and narrows the fuel guidance on higher approvals to controllable status checks. November described controllable fuel requests together. Both retain the cashback minimum and the default-or-decline rule without partial authorization (both captures, lines 95–97 and 226–228). Changes to test-helper ID placeholders are example edits only (both captures, lines 119, 193 and 209).

Evidence — [[raw/stripe-issuing-purchases-authorizations-2026-12-29|Issuing authorizations, December 29]] · Lines 11–21, 35–42, 50–77, 89–97 and 224–230

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Request gate, decision, and event delivery

The November 7, 2026 [[stripe|Stripe]] guide describes [[stripe-issuing#Authorizations and transactions|Issuing purchase authorizations]]. Stripe first checks funds, active Card status and spending controls. An eligible request can reach the synchronous `issuing_authorization.request` webhook. Respond directly to approve or decline within two seconds. If no response arrives in time, Stripe applies the configured timeout settings. For a request that reaches Stripe, the guide describes decisions without a real-time request when the prechecks require a decline or when no webhook is configured and there is no reason to decline. In those cases Stripe still sends `issuing_authorization.created`, subject to the guide’s separate verification-event visibility. Some refund authorization requests also use Stripe default processing, and a refund transaction appears if the merchant sends the refund (raw lines 9–46). See [[source-stripe-issuing-controls-real-time-authorizations|real-time authorization configuration]].

## Holds, capture, void, and expiry

Approval deducts the authorized amount from the Issuing balance and reserves it through capture, void or uncaptured expiry. A decline closes the Authorization without a hold. Full capture creates a Transaction and generally closes it. A full void returns funds and sends `issuing_authorization.updated` with `status=reversed` and `amount=0`. For expiry without capture, the hold is released and the remaining authorized amount can still be recorded for a possible late capture (raw lines 48–56).

The guide’s expiry prose uses `2025-03-31.basil` or later for `expired` and `2025-03-31.basil` or earlier for `reversed`, overlapping at Basil. Its Basil-and-newer table uses `expired` for Stripe expiry. The separate [[source-stripe-api-issuing-authorizations-object#March 2025 Basil Issuing authorization expiry status|March 31 Basil release evidence]] identifies `expired` as the change in that release and preserves merchant reversal as a separate status (raw lines 56–77).

In the guide’s Basil-and-newer matrix, awaiting a decision, approved and awaiting capture, partial capture, and partial reversal can remain `pending`. Partial capture followed by full reversal of the remainder or expiry is `closed`. Partial reversal followed by capture of the remainder is `closed`, and partial reversal followed by expiry is `expired`. The late full or partial capture rows after expiry retain `expired`, as does partial reversal after expiry. Full reversal after expiry is `reversed`. Read approval separately from [[source-stripe-api-issuing-authorizations-object#Approval and lifecycle status|lifecycle status]] (raw lines 58–77).

- [[source-stripe-issuing-purchases-transactions]] — November 2026 Stripe guide — Issuing transactions.

- [[source-stripe-issuing-stablecoin-cards-authorizations]] — November 2026 Stripe guide — Authorizations and webhooks for stablecoin-backed cards.

## Amounts, increments, and partial reversals

The guide describes network daily rate conversion into the card currency when holding funds. `merchant_amount` is the local purchase amount, and `amount` represents the expected amount in the card currency before capture. Partial approvals rely on `is_amount_controllable=true` and a response amount. A partial approval with cashback must cover the full `cashback_amount`. The guide also links the separate [[source-stripe-api-issuing-authorizations-approve|deprecated Approve endpoint]] and a test authorization Create example (raw lines 79–123).

For incremental authorization, a new request event uses the original Authorization ID. In the guide’s example, `pending_request.amount` is the requested increment while the top-level `amount` is the existing approved total. Approval adds the increment to the total, holds the added funds and extends expiry. Declining the increment leaves the original approval and amount intact. `request_history` records the earlier requests. A partial reversal lowers the original `amount` and `merchant_amount`, releases surplus held funds immediately and sends `issuing_authorization.updated`. The testing instructions describe separate Increment and Reverse helpers, with a full reversal when the Reverse fixture omits `reverse_amount` (raw lines 125–212). See [[source-stripe-api-issuing-authorizations-object#Pending request and verification history|Authorization request history]].

## Verification, fuel, recurring spend, and Treasury

A card verification is a zero-amount validity check. By default, the guide says Stripe approves all card verifications that pass basic security checks. It directs users to support for enabling visibility. The [[source-stripe-api-events-types#Selection and preview scope|v1 event catalog]] separately marks verification authorizations for the created and updated events as private preview (raw lines 42 and 214–222).

For fuel dispenser MCC `5542`, the guide describes a USD 1 status check request, a USD 100 default hold and a later updated event reflecting the purchase amount. When the amount is controllable, a lower or higher amount can be approved, with possible loss of some dispute rights for a higher amount. Without control, approve the network default or decline the entire authorization. Some Commercial Fleet `fleet` and `fuel` fields arrive only after dispensing in the update webhook. See the [[source-stripe-issuing-integration-guides-fleet|Fleet integration guide]] for the separate sandbox flow (raw lines 224–230).

Stripe permits recurring authorizations on expired cards in the guide. It names Card cancellation or Cardholder deactivation to decline future recurring authorizations and separately says captures of prior approvals can proceed. Financial Account-backed authorizations use the `treasury` field for related Transaction, ReceivedCredit and ReceivedDebit references (raw lines 232–238).

- [[source-stripe-api-issuing-authorizations-object#November 2026 enriched merchant data]] — November 2026 Stripe guide — Enriched merchant data.

## Outcomes and declines without a record

The Dashboard and `request_history.reason` expose the decision reason. The guide distinguishes `network_fallback` when Stripe has a timeout or error responding to the network from `webhook_timeout` when the integrator’s decision does not arrive in time. For a dedicated BIN with Stripe Autopilot configured, the guide says the network makes its fallback decision using STIP. When the network approves despite a Stripe decline, the guide says to treat the authorization as approved. It says Stripe does not hold funds for that outcome, although the funds might still be captured (raw lines 240–265). See the separately dated [[source-stripe-api-issuing-authorizations-object#December 2024 Acacia Issuing network fallback authorizations|Acacia fallback reference]].

Some declined purchases produce neither a webhook nor an Authorization record for the platform or connected account. In some of those cases the request was declined before any related information reached Stripe, and the guide directs the cardholder to the merchant. For other missing-record cases it directs integrators to support with the time, Cardholder, Card, merchant and surrounding circumstances (raw lines 267–283).

## Raw Sources

- [[raw/stripe-issuing-purchases-authorizations-2026-12-29|December 29, 2026 · Issuing authorizations]]

- [[raw/stripe-issuing-purchases-authorizations-2026-11-07|November 7, 2026 capture]]
