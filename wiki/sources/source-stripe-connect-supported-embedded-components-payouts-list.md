---
title: "Stripe — Payouts list"
type: source
date_ingested: 2026-12-31
original_format: webpage
tags: [stripe, stripe-connect-embedded-components]
canonical_url: "https://docs.stripe.com/connect/supported-embedded-components/payouts-list"
raw_files:
  - "stripe-connect-supported-embedded-components-payouts-list-2026-12-29.md"
  - "stripe-connect-supported-embedded-components-payouts-list-2026-11-07.md"
---

## December 29, 2026 · Payouts list

Connected accounts can filter their payouts and select a row to open Payout details. Payouts list displays a subset of the full Payouts component’s interface.

- The platform creates an Account Session for the connected account with `components.payouts_list.enabled` set to `true` using v1 or private-preview v2. Stripe directs platforms to request v2 access. The v2 example sends `Stripe-Version: 2026-12-16.preview`, while the linked creation reference specifies `2026-11-18.preview`.
- After creating the session and initializing ConnectJS, the platform creates `payouts-list` and appends it to the frontend container.
- The demo differs from production and can show less functionality. Stripe gives Custom accounts without Stripe Dashboard access as a production example requiring no user authentication.

On November 7, 2026, the guide showed only `/v1/account_sessions` and ended with the ConnectJS rendering example (lines 15–32). On December 29, 2026, it labels that setup v1, adds a private-preview v2 request for `/v2/core/account_sessions` and explicitly explains that selecting a row opens Payout details (lines 15–44 and 56–58). The v1 enablement setting and frontend rendering steps remain the same (November 7, lines 15–32 and December 29, lines 15–24 and 46–54). The additions do not establish a required migration or when row selection became available.

Evidence — [[raw/stripe-connect-supported-embedded-components-payouts-list-2026-12-29|Payouts list, December 29]] · Payouts list, lines 5–13. Account Sessions v1, lines 15–24. Account Sessions v2 [Private preview], lines 26–44. ConnectJS setup and JavaScript, lines 46–54. Payout details, lines 56–58.

## Related

[[stripe]] · [[stripe-connect-embedded-components]]

## Raw Sources

- [[raw/stripe-connect-supported-embedded-components-payouts-list-2026-12-29|December 29, 2026 · Payouts list]]

- [[raw/stripe-connect-supported-embedded-components-payouts-list-2026-11-07|Previous November 7 capture for comparison]]

