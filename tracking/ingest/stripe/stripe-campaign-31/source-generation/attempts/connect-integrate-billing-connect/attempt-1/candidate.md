---
title: "November 2026 Billing with Connect"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/integrate-billing-connect"
raw_files:
  - "stripe-connect-integrate-billing-connect-2026-11-07.md"
tags: [stripe, connect, billing, preview]
---

## November 2026 Billing with Connect

This [[stripe|Stripe]] preview guide combines Connect onboarding with Billing subscriptions that charge connected accounts SaaS fees. The trial uses a sandbox other than the test mode sandbox. The guide requires recreating v1 connected accounts as v2 Accounts and removing the old accounts if they are to participate in this route.

### Account roles and charge scope

- Create one v2 Account with Customer for paying the platform and Merchant for accepting payments. Request the Merchant `card_payments` capability and choose Dashboard access and fee and loss responsibility. Use `include` for Account fields whose response values depend on it. When adding Merchant, setting `losses_collector=application` requires `fees_collector=application`. The guide recommends both for destination charges.
- The preview supports direct and destination charges. Destination charges require `on_behalf_of` and Recipient with `stripe_balance.stripe_transfers`. Requesting that capability also requests Recipient payouts. Merchant automatically requests its own payouts capability. The guide excludes separate charges and transfers and Connect cross-border payouts.
- This guide uses v2 for Accounts, Account Links, Events, EventDestinations and Persons. It uses v1 elsewhere, including Account Sessions, external accounts, Balance Settings and Billing. The fixture headers differ by operation: v2 Account Create and the Recipient update show `2026-10-28.preview`; custom onboarding Account retrieval, identity update and Person Create show `2026-01-28.clover`; several v1 Billing and external account requests show `2025-04-30.preview`; the shown Balance Settings request uses `2025-08-27.preview`.
- The guide still calls for Accounts v1 for connected-account OAuth, the recipient service agreement, Treasury, `card_issuing_*`, deprecated capabilities and methods, and some preview payment methods. The v2 Recipient configuration used in this integration and the recipient service agreement have distinct scopes.

### Onboard and track capabilities

Onboard before the connected account can accept payments. The hosted guidance calls for a connected-account thin event destination for `v2.core.account[requirements].updated` and the `capability_status_updated` event for each configuration in use, replacing the hosted guide's v1 `account.updated` instruction. In the embedded branch, `onExit` signals exit. Its generic checklist cites v1 `details_submitted`, `charges_enabled` and `payouts_enabled`, even though the Billing integration uses the v2 Account model. The guide separately calls for the relevant capability state before continuing.

### Collect recurring fees

Create a recurring price and use `customer_account` to identify the connected Account for the subscription. Stripe Balance payments require both Merchant and Customer, active Merchant `card_payments` and sufficient available funds for the full payment. The custom path attaches a `stripe_balance` PaymentMethod through a SetupIntent and selects that type for the Subscription. The guide calls for a separate Price in each currency used for balance payments.

Embedded Checkout is a separate subscription purchase path with `mode=subscription` and `ui_mode=embedded_page`. It cannot collect directly from Stripe Balance in this guide. Its return page is reached regardless of payment success. The capture's return example maps the Checkout Session's `complete` status to a success display and `open` to retry. Keep that presentation logic scoped to the example and consult the separate Checkout fulfillment guidance for payment outcomes.

### Recover from insufficient Stripe Balance

Listen for `invoice.payment_failed`. In this workflow, the PaymentIntent moves to `requires_action`, the Subscription remains `incomplete` for the current invoice, and later invoices remain `draft`. If automatic retries are enabled, the guide schedules the first at least 24 hours after failure and the second, if needed, on the next Sunday after the first retry.

For a manual retry, switch payouts to `manual`, watch incoming payments, and retry the unpaid invoice with `stripe_balance` once the available balance can cover it. Restore the normal payout schedule after successful payment. The guide also offers selecting another payment method on the invoice and describes minimum balances or payout schedule adjustments to reduce future shortfalls.

## Related Pages

- [[stripe-accounts-v2#Accounts and configurations]]
- [[stripe-accounts-v2#Requirements and events]]
- [[source-stripe-balance-pay#Key Details]]
- [[source-stripe-checkout-fulfillment#Delayed vs Immediate Payment Methods]]
- [[source-stripe-connect-charges#Direct and indirect charges]]

## Raw Sources

- [[raw/stripe-connect-integrate-billing-connect-2026-11-07|Charge SaaS fees to your connected accounts]]
