---
title: "November 2026 Stripe Identity verification outcomes"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/identity/handle-verification-outcomes"
raw_files:
  - "stripe-identity-handle-verification-outcomes-2026-11-07.md"
tags: [stripe, identity, webhooks, verification]
---

## Verification events and result handling

The November 7, 2026 guide assumes document collection is already integrated. Checks run asynchronously, and status changes generate events containing a VerificationSession. For the two outcome events in this guide, `identity.verification_session.verified` means all checks completed and passed, while `identity.verification_session.requires_input` means processing completed and at least one check failed (raw lines 5–17 and 94–109).

On success, the application can record the status, notify the user or retrieve and expand `verified_outputs` for comparison against an expected value. The event carries the VerificationSession, with some result data separately available through [[source-stripe-identity-access-verification-results#November 2026 accessing Stripe Identity verification results|the Identity results access guide]] (raw lines 94–105 and 154–175).

## Failure reasons and retry limits

For the requires-input event, branch on `last_error.code`; the guide says `last_error.reason` describes the failure and can be shown to the user. The code table covers session restrictions, document issues, selfies, ID numbers and invite-only address checks such as `address_mismatch`. The guide suggests considering manual review, user notification, an alternative verification method or retry based on the use case. It recommends limiting submissions and gives no numeric cap. It directs businesses with declined biometric consent to evaluate an alternative with counsel (raw lines 177–223 and 268–316).

## Signed webhooks and live setup

The endpoint must be reachable by Stripe and verify the event before processing. The Node/Express example passes the unparsed body, `stripe-signature` header and endpoint signing secret to the Stripe library. It returns HTTP 400 on event construction failure and acknowledges accepted events (raw lines 35–92 and 255–303).

After deploying the handler, register a live destination in Workbench with the API version, selected event types and endpoint URL. The alternative v1 Webhook Endpoint Create sample subscribes to both named outcome events through `enabled_events`. Other Session events and delivery testing have separate linked guides (raw lines 98–105 and 318–349).

## Related Pages

- [[stripe]] and [[stripe-index#api/identity|Identity API index]]
- [[source-stripe-api-identity-verification-sessions-object#Status and results|VerificationSession states and results]]
- [[stripe-webhook-endpoints#Subscriptions and versions|Webhook subscriptions and API versioning]]
- [Identity Session event list](https://docs.stripe.com/identity/verification-sessions.md#events) and [webhook endpoint testing](https://docs.stripe.com/webhooks.md#test-webhook)

## Raw Sources

- [[raw/stripe-identity-handle-verification-outcomes-2026-11-07|November 2026 Identity outcome handling guide]]
