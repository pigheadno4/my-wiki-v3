---
title: "Dynamically Update Trial Durations"
type: source
date_ingested: 2026-04-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/advanced/dynamically-update-trials"
raw_files:
  - "stripe-payments-advanced-dynamically-update-trials-2026-11-07.md"
  - "stripe-checkout-dynamic-trials-2025.md"
tags: [stripe, checkout-sessions, subscriptions, trials, dynamic-updates, runServerUpdate, private-preview]
date_updated: 2026-12-20
---

## November 2026 · payments/advanced/dynamically-update-trials

The November 7, 2026 private-preview guide explains how to add, extend or remove a trial on a subscription Checkout Session during checkout. The server updates the trial using either a duration in days or an end timestamp. The HTML + JS and React clients use `runServerUpdate` to refresh the Session after a successful update.

- **Private preview / Dynamic trial updates** — The guide provides an email-based access request for the private preview.
- **Set up the SDK [Server-side] / Update the server SDK [Server-side]** — The beta requires the private-preview API version and `checkout_server_update_beta=v1` header. The Ruby example uses `stripe` version `15.1.0-beta.2` with API version `2025-03-31.preview`.
- **Dynamically update trial durations [Server-side]** — Stripe recommends an endpoint specific to the customer action. Pass the Session ID from the client and retrieve the Session from Stripe on the server because clients can alter submitted data. The Ruby example checks that `session.mode` is `subscription` before updating the trial.
- **Dynamically update trial durations [Server-side]** — Under `subscription_data`, specify only one of `trial_period_days` (integer days) or `trial_end` (Unix timestamp) per update. To remove a trial, send an empty string through the same field originally used to set it.
- **Request server updates [Client-side] → HTML + JS / React** — Wrap the server request in `runServerUpdate`. On success, the Session object reflects the new trial duration. Check the Fetch response’s `ok` property and throw on HTTP failure because Fetch can resolve on 4xx and 5xx responses. Use `try`/`catch` for rejected requests and timeouts. Handle `response.type === 'error'` separately for Stripe’s failure to retrieve the updated Session.
- **Test the integration / Common testing scenarios** — Use a sandbox to avoid creating live subscriptions. Test extension, removal and invalid requests. Verify successful changes in the UI and Session, then complete checkout and inspect the resulting subscription’s trial settings.
- **Payment Intents API** — The guide directs Payment Intents integrations to the Subscriptions API for trial adjustments.

See [[stripe-checkout]].

- **Client examples, L160–169 and L233–237.** November’s JavaScript and React examples initialize Stripe without the April 21 example’s `custom_checkout_server_updates_1` flag. The React example now calls `useCheckoutElements()` where April used `useCheckout()`. The private preview and server header still apply (L9–11 and L48–58). These examples do not establish removal of the older hook or a ban on the client flag.

> [!info] Earlier evidence
> The sections below retain the 2026-04-21 guide and its original scope. The November update above comes from [a separate URL](https://docs.stripe.com/payments/advanced/dynamically-update-trials).

## Summary

Private preview feature for dynamically updating trial durations on subscription Checkout Sessions from the server, triggered by client-side actions. Uses the same `runServerUpdate` pattern as dynamic shipping and line items. **Subscription mode only.**

## Key Constraints

- **Private preview** — requires SDK `stripe -v 15.1.0-beta.2` and API version `2025-03-31.preview; checkout_server_update_beta=v1;`
- **Subscription mode only**
- Same `betas: ['custom_checkout_server_updates_1']` client beta flag
- Payment Intents: use the Subscriptions API directly to adjust trial settings

## API Version Setup

```js
const stripe = require('stripe')('SK', {
  apiVersion: '2025-03-31.preview; checkout_server_update_beta=v1;',
});
```

## Server Endpoint Pattern

```js
// Update trial to 14 days for yearly upsell
await stripe.checkout.sessions.update(checkout_session_id, {
  subscription_data: {
    trial_period_days: 14,  // or trial_end: unixTimestamp
  },
});
```

## Trial Update Rules

| Parameter | Type | Remove trial |
| --- | --- | --- |
| `trial_period_days` | integer (days) | `trial_period_days: ""` |
| `trial_end` | Unix timestamp | `trial_end: ""` |

**Critical rules:**
- `trial_period_days` and `trial_end` are **mutually exclusive** — only one per request
- Must use the **same field** to remove that was used to set (can't use `trial_period_days: ""` to remove a trial set with `trial_end`)

## Client Pattern

Same as dynamic shipping/line items:

```js
// HTML+JS
const response = await checkout.runServerUpdate(() => fetch('/extend-trial-for-yearly', {
  method: 'POST', headers: { 'Content-type': 'application/json' },
  body: JSON.stringify({ checkout_session_id: actions.getSession().id })
}));

// React: runServerUpdate from useCheckout() / checkoutState.checkout.runServerUpdate(...)
```

## Use Cases

| Use case | Example |
| --- | --- |
| Dynamic trial management | Add/remove trials based on promotions |
| Extend trial for upsell | Monthly (7 days) → yearly (14 days) |

## Security Guidelines (Same as dynamic line items)

- Specific endpoints per action, not generic "update"
- Pass only `session.id` from client; retrieve session data server-side

## Related Pages

- [[source-stripe-checkout-dynamic-line-items]] — companion feature (line item updates)
- [[source-stripe-checkout-dynamic-shipping]] — companion feature (shipping updates)
- [[stripe-subscriptions]] — concept page

## Related

- [[stripe]]

## Raw Sources
- [[raw/stripe-payments-advanced-dynamically-update-trials-2026-11-07|payments/advanced/dynamically-update-trials · 2026-11-07]]

- [[stripe-checkout-dynamic-trials-2025]] — verbatim dynamic trial durations guide
