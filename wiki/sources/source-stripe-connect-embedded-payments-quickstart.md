---
title: "November 2026 Connect embedded Payments quickstart"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/connect-embedded-components/quickstart"
raw_files:
  - "stripe-connect-connect-embedded-components-quickstart-2026-11-07.md"
tags: [stripe, connect, embedded-components, account-sessions, payments]
---

## November 2026 Connect embedded Payments quickstart

The November 7, 2026 [[stripe|Stripe]] quickstart demonstrates adding the Connect Payments component to a web application. It combines separate language and framework examples for server-side AccountSession creation and client-side rendering (raw lines 5–19 and 1133–1197).

### Server AccountSession and client rendering

Create an AccountSession on the server with the connected-account ID and the components and features to allow. The Payments examples enable refund management, dispute management, and capture. The server returns the AccountSession's `client_secret` to the client. Guide comments recommend a restricted API key scoped to Account Sessions. The connected-account ID is a fixture placeholder. Several sample handlers respond with HTTP 500 if Session creation fails. That status is the sample application's error handling (raw lines 21–106, 577–604 and 1133–1151).

Initialize Connect.js with a publishable key and a `fetchClientSecret` callback. The initializer returns a StripeConnectInstance. DOM examples create and append a `payments` component, which can be mounted or unmounted. React and Next.js examples render `ConnectPayments` inside `ConnectComponentsProvider`. The React snippet logs a non-OK session endpoint response and returns undefined. The guide also illustrates optional appearance configuration on initialization (raw lines 389–413, 535–625 and 1153–1197).

### SDK version evidence

The introduction lists the Stripe Node server SDK as `>=18.4.0`, and the Node installation directions specify `18.4.0`. Separate sample manifests use `17.6.0`, including the Node/Express, React/Express and Next.js fragments. Use the raw to locate the setup for a specific branch. The capture leaves compatibility between the prose and example pins, application-specific account authorization, and actual payment-feature eligibility unverified (raw lines 9–17, 432–466, 630–662 and 837–851).

## Related Pages

- [[source-stripe-api-account-sessions#Session lifecycle]] — AccountSession credential lifecycle and component scope.
- [[source-stripe-connect-build-full-embedded-integration#Account Sessions, components and onboarding]] — Full platform integration and its separately scoped component and onboarding decisions.
- [[stripe-index#Account Sessions]] — Operation references and Connect embedded component guides.

- [[raw/stripe-connect-supported-embedded-components-payments-2026-11-07]] — Connect embedded Payments Web, iOS, Android and React Native selector.

## Raw Sources

- [[raw/stripe-connect-connect-embedded-components-quickstart-2026-11-07|Connect embedded components quickstart, captured 2026-11-07]]
