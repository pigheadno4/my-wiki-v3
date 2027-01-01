---
title: "Stripe — Documents"
type: source
date_ingested: 2026-12-31
original_format: webpage
tags: [stripe, stripe-connect-embedded-components]
canonical_url: "https://docs.stripe.com/connect/supported-embedded-components/documents"
raw_files:
  - "stripe-connect-supported-embedded-components-documents-2026-12-29.md"
  - "stripe-connect-supported-embedded-components-documents-2026-11-07.md"
---

## December 29, 2026 · Documents

Stripe Connect Documents lists tax invoices available for download for a connected account. Platforms can enable `documents` through Account Sessions v1 or private-preview v2 and render the component with ConnectJS.

- Create an Account Session for the connected account with `components.documents.enabled` set to `true`. The v1 example uses `/v1/account_sessions`. The private-preview v2 example uses `/v2/core/account_sessions` and requires preview access. The linked v2 create reference specifies `2026-11-18.preview`, while the request example uses `2026-12-16.preview`.
- After creating the session, initialize ConnectJS, call `stripeConnectInstance.create('documents')` and append the component to the page.
- Downloading 1099 forms for pre-filing confirmation and e-delivery is an example. The demo differs from live usage and shows less functionality. Stripe gives Custom accounts without Stripe Dashboard access as a production example requiring no user authentication.

On November 7, 2026, the guide showed only the `/v1/account_sessions` request with `components[documents][enabled]=true` (lines 15–22). On December 29, 2026, it labels that request v1, revises the connected account ID placeholder and adds a private-preview v2 JSON request with the same enablement setting (lines 15–44). The v2 reference link specifies `2026-11-18.preview`, while the example header uses `2026-12-16.preview` (lines 30–35). The download purpose, production authentication example and ConnectJS rendering steps remain unchanged (November 7, lines 7–13 and 24–32, December 29, lines 7–13 and 46–54). The edit establishes neither a required migration nor general v2 availability.

Evidence — [[raw/stripe-connect-supported-embedded-components-documents-2026-12-29|Documents, December 29]] · Documents, lines 7–13. Account Sessions v1, lines 15–24. Account Sessions v2 [Private preview], lines 26–44. Frontend initialization and JavaScript, lines 46–54.

## Related

[[stripe]] · [[stripe-connect-embedded-components]]

## Raw Sources

- [[raw/stripe-connect-supported-embedded-components-documents-2026-12-29|December 29, 2026 · Documents]]

- [[raw/stripe-connect-supported-embedded-components-documents-2026-11-07|Previous November 7 capture for comparison]]

