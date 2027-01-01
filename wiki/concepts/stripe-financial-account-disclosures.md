---
title: "Stripe Financial Account Disclosures"
type: concept
category: technology
tags: [stripe, financial-accounts, treasury, react, disclosures]
---

## Scope

Financial Accounts disclosure rendering is distinct from checkout or payment confirmation. The retained `@stripe/react-stripe-js@6.12.0` evidence adds `TreasuryDisclosure` alongside the existing `FinancialAccountDisclosure`; it does not establish that one replaces the other or that an account is eligible.

- [[source-stripe-api-treasury-financial-accounts-object]] — Server-side Treasury Financial Account object and balances. Disclosure rendering has its own integration and evidence.

## React Wrapper

Import `TreasuryDisclosure` from the root `@stripe/react-stripe-js` entrypoint. It accepts its own Stripe object/promise (or null for initial server rendering), optional `businessName` and `learnMoreLink`, and `onLoad`/`onError` callbacks. The wrapper calls the hosted runtime's `createTreasuryDisclosure` through an `any` cast and inserts the returned HTML element. No Elements provider is required by this implementation. See [[source-github-react-stripe-js]].

## React Stripe.js 8.0.0 Migration

`@stripe/react-stripe-js@8.0.0` removes the old `FinancialAccountDisclosure` root export and implementation. Use the root-package `TreasuryDisclosure` component instead. It already existed in v7.1.0 and its source is unchanged in v8. The reviewed `stripe`, `options.businessName`, `options.learnMoreLink`, `onLoad` and `onError` props have the same shape. Update integration mocks from `createFinancialAccountDisclosure` to `createTreasuryDisclosure`, and verify actual rendering and error handling in the target environment. See [[source-github-react-stripe-js]] and [[changelog-github-react-stripe-js]].

## Version 6.12.0 Limits

- `onError` receives returned error objects, not uncaught promise rejections or thrown failures.
- Disclosure creation has no post-await unmount guard or stale-request cancellation. Late completion can access a null container or overwrite newer content.
- Changing callback identities can rerun creation because callbacks are effect dependencies.
- The export does not verify hosted method availability, eligibility, disclosure wording, or compliance. These are static-code observations; upstream tests and live rendering were not executed.

## Sources

- [[source-stripe-treasury-connect-disclosure-component]] — Website integration guide for Treasury disclosure enablement, Stripe-managed content updates, HTML and JavaScript mounting, and React loading callbacks.

- [[source-github-react-stripe-js]] - exact implementation and version-qualified caveats.
- [[changelog-github-react-stripe-js]] - release history.
- [[stripe]] - company context.
