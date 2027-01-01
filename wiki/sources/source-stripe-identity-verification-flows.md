---
title: "November 2026 Stripe Identity verification flows"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/identity/verification-flows"
raw_files:
  - "stripe-identity-verification-flows-2026-11-07.md"
tags: [stripe, identity, verification, dashboard]
---

## November 2026 Stripe Identity verification flows

The November 7, 2026 guide describes flows as reusable Identity configurations for creating sessions through the API, the Dashboard or a flow's static link. In Dashboard, name and configure the flow and save it. The details page lets you edit it, view derived verifications and activate or deactivate its static link. Edits automatically apply to future verifications created with that flow (raw lines 5–37).

### Create a session with a flow ID

Pass the flow's ID as `verification_flow` when creating a VerificationSession. Supply user-specific `metadata` or `provided_details`, and use `client_reference_id` for an internal reference. The example passes an email and phone through `provided_details` (raw lines 39–66).

### Share a reusable static link

The same link can serve multiple users and stays active indefinitely until deactivated in Dashboard. The flow can still be used through the API while its static link is inactive. Each user supplies an email address and Stripe creates a new VerificationSession. The guide says results are visible in Dashboard and Stripe sends webhooks for Session updates (raw lines 68–76).

`client_reference_id` is saved on the Session and searchable in the Dashboard. `prefilled_email` prepopulates the email prompt, and [Dashboard search](https://docs.stripe.com/dashboard/search.md) can find sessions by the email provided or the client reference. URL-encode parameters containing special characters such as `+` (raw lines 78–87).

The static link belongs to the reusable flow. For the separate per-session URL and client secret, see the VerificationSession object. The captured configuration and session-creation steps leave the outcome of each verification open (raw lines 68–87).

## Related Pages

- [[stripe]] and [[stripe-index#api/identity|Identity API index]]
- [[source-stripe-api-identity-verification-sessions-create#Check configuration and user association|Session configuration and user association]]
- [[source-stripe-api-identity-verification-sessions-object#Client credentials|Per-session credentials]]
- [[source-stripe-identity-handle-verification-outcomes#Verification events and result handling|Verification outcomes]]

## Raw Sources

- [[raw/stripe-identity-verification-flows-2026-11-07|November 2026 reusable Identity verification flow guide]]
