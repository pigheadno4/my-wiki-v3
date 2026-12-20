---
title: "Stripe Financial Connections Relink"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/financial-connections/relink"
raw_files:
  - "stripe-financial-connections-relink-2026-11-07.md"
tags: [stripe, financial-connections, relink, preview]
---

## November 2026 Financial Connections relink route selection

User-authorized relink can restore access to an eligible inactive Account, request a new tokenized account number (TAN) when the prior one expires or is revoked, obtain consent to changed data permissions, or extend a still-active connection. After reactivation, you can request current balance, transaction or ownership information.

Both hosted routes in the table require an account associated with a Customer or Account object that is inactive, has a TAN due to expire in the next 30 days, or is expected to deactivate in the next 30 days. In both, the customer must link the same account.

| Route | Availability and delivery | Limits and choices |
| --- | --- | --- |
| Dashboard hosted | Public preview. No code. Stripe emails a link to its hosted page. | One request per account every 48 hours, resetting after the customer completes relink. Data permissions cannot be updated. |
| API hosted | Private preview. Server-side code creates a session. The response can return the hosted page URL or Stripe can email the customer. | One Stripe email per account every 48 hours, resetting after relink. The table gives no frequency limit for directly providing the URL. Data permissions can be updated. |
| Embedded API relink | Public preview. Server and client changes embed the flow for payment, payout or data use cases. | The table gives no request frequency limit. You choose whether to require a specific account. Data permissions can be updated. |

The capture says all three routes can refresh TANs. Its 30-day condition is a hosted account eligibility window. The guide routes implementation and session details to the hosted and API relink guides.

- [[source-stripe-api-financial-connections-sessions-create#November 2026 Financial Connections API relink outcomes]] — API relink client results and account-scoped session behavior.

- [[source-stripe-financial-connections-relink-hosted#November 2026 Financial Connections hosted relink]] — Dashboard-hosted relink workflow with dates and scope.

## Related Pages

- [[stripe]]
- [[source-stripe-api-financial-connections-sessions-create#January 2026 preview Financial Connections relinking]]
- [[source-stripe-api-financial-connections-sessions-create#March 2026 preview Financial Connections hosted relink]]
- [[source-stripe-api-financial-connections-accounts-object#June 2026 Dahlia upcoming Financial Connections deactivations]]
- [[source-stripe-financial-connections-inactive-accounts#November 2026 Financial Connections inactive accounts]]

## Raw Sources

- [[raw/stripe-financial-connections-relink-2026-11-07|November 2026 capture]]
