---
title: "November 2026 Billing with Connect"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/integrate-billing-connect"
raw_files:
  - "stripe-connect-saas-quickstart-2026-12-29.md"
  - "stripe-connect-integrate-billing-connect-2026-12-29.md"
  - "stripe-connect-saas-quickstart-2026-11-07.md"
  - "stripe-connect-integrate-billing-connect-2026-11-07.md"
tags: [stripe, connect, billing, preview]
---

## December 29, 2026 · SaaS platform quickstart

The December 29, 2026 quickstart shows Connect SaaS platforms how to take a fixed application fee on one-time shopper payments or a percentage on shopper subscriptions through Stripe-hosted Checkout. Shopper payments go directly to connected accounts, which can separately subscribe to the platform and manage their SaaS fees through the billing portal.

- Use the platform’s API keys to create the connected account and an onboarding Account Link. The Node.js example configures Merchant and Customer and requests Merchant `card_payments`. The Next.js Account Create example omits Customer although its Account Link lists both configurations. A return redirect confirms entry and exit only. Generate a new link on refresh after expiration, prior use, loss of platform access or account rejection.
- Create storefront Products, Prices and shopper Checkout Sessions in connected-account context. The fee examples use `payment_intent_data.application_fee_amount` for one-time payments and `subscription_data.application_fee_percent` for subscriptions. The platform subscription instead uses a platform Price and the connected business’s v2 Account ID as `customer_account`. The portal example reuses that value from the platform Session.
- Obtain the webhook endpoint secret in Workbench. The Node.js example verifies signatures when a secret is set and returns HTTP 400 on verification failure. Its business handlers remain placeholders. The `/done` page is part of the test exercise.

> [!warning] Contradiction
> The quickstart still sends `use_case.account_onboarding.configurations` without an explicit Account Link request version. The earlier chapter records that the Endive Account Link change rejects this input from `2026-09-30.endive` onward. The December examples do not establish compatibility with that version.
>
> The December Go billing portal import names `stripe-go/v84`, while the installation command specifies `stripe-go/v87`. The capture does not resolve the mismatch.

On November 7, 2026, the fee instruction described an amount taken from the payment. Node.js, Ruby, Python, Go and PHP showed a fixed amount for shopper subscriptions, while Java and .NET already showed percentages (lines 2796–2802, 375–386, 640–649, 898–910, 1205–1216, 1476–1486, 1789–1808, 2157–2173). On December 29, 2026, the prose explicitly distinguishes fixed one-time fees from subscription percentages, and those five subscription examples now use 10%. Java retains 10% and .NET retains 5%. The one-time examples retain a fixed amount of 123 (lines 2809–2815, 436–447, 633–642, 891–903, 1199–1210, 1472–1482, 1786–1805, 2154–2170). These are sample values. The edit resolves the earlier discrepancy without establishing an API rollout or mandatory rate.

The Ruby thin webhook example changes `v2.account.created` to `v2.core.account.created`. Node.js now parses the raw body as JSON and supplies a placeholder secret, Go explicitly returns HTTP 400 on signature verification failure, and PHP uses `\Stripe\Webhook::constructEvent` (November 7 lines 403–427, 719–743, 1248–1260, 1517–1531 and December 29 lines 208–233, 712–736, 1242–1256, 1513–1528). The December shopper success page removes the billing management form while the platform subscription success display retains it (November 7 lines 13–34, 109–139 and December 29 lines 13–34, 109–132).

Evidence — [[raw/stripe-connect-saas-quickstart-2026-12-29|SaaS platform quickstart, December 29]] · December 29, 2026 lines 5–11, 13–34, 109–132, 208–275, 276–463, 712–737, 975, 1164–1256, 1511–1528, 1786–1805, 2154–2170, 2414–2474, 2691–2695 and 2741–2845.

Related — [[stripe]] · [[stripe-connect-payments]]

## December 29, 2026 · Charge SaaS fees to your connected accounts

A Connect SaaS platform uses Stripe Billing to charge recurring fees to a connected account represented by one Accounts v2 Account with Customer and Merchant configurations. The December guide covers all connected-account charge types and distinguishes first-invoice failures from renewal failures when collecting fees from Stripe balances.

- For indirect charges, add Recipient and request `stripe_balance.stripe_transfers`. Set `on_behalf_of` only when the connected account is the settlement merchant, subject to regional requirements. Connect cross-border payouts require its omission and supported regions.
- For direct balance collection, use a SetupIntent and explicitly select `stripe_balance` on the subscription. Merchant `card_payments` must be active and available funds must cover the full payment. Embedded Checkout cannot collect directly from Stripe balances.

On November 7, 2026, the preview allowed only direct and destination charges, required `on_behalf_of` for destination charges and excluded Connect cross-border payouts (lines 269–281, 627). On December 29, 2026, the guide also covers separate charges and transfers, makes settlement merchant selection conditional and documents eligible cross-border flows without `on_behalf_of` (lines 267–279, 632, 1058). The Dashboard event source changed from **Connected accounts** to **Your account** for thin v2 requirement updates (November lines 655–665, December lines 660–670). The balance-failure guidance now distinguishes first invoices from renewals and gives `requires_payment_method` in place of `requires_action` (November lines 1007–1019, December lines 1012–1024).

Evidence — [[raw/stripe-connect-integrate-billing-connect-2026-12-29|Charge SaaS fees to your connected accounts, December 29]] · Lines 13–40, 247–281, 368–413, 630–670, 686–716, 724–803, 932–941, 1010–1058.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

### November 2026 hosted Connect SaaS quickstart

The November 7, 2026 SaaS quickstart shows Stripe-hosted Checkout for direct shopper payments to connected accounts. In the representative server fixture, the platform uses its API keys to create an Accounts v2 Account with Merchant and Customer and requests Merchant `card_payments`. It chooses the full Stripe Dashboard with Stripe as both fee and loss collector. The hosted v2 Account Link fixture requests onboarding for both Merchant and Customer. The Next.js Account Create fragment omits Customer although its Link fragment still requests both. These are sample branches, with no Account Create or onboarding outcome established by the discrepancy. [Quickstart raw lines 5–11](../../raw/stripe-connect-saas-quickstart-2026-11-07.md#L5-L11), [252–305](../../raw/stripe-connect-saas-quickstart-2026-11-07.md#L252-L305) and [2417–2477.](../../raw/stripe-connect-saas-quickstart-2026-11-07.md#L2417-L2477)

> [!warning] Versioned Account Link input
> The quickstart sends `use_case.account_onboarding.configurations` with `merchant` and `customer` and shows no request API version pin for the cited Account Link snippets. The separate September [[source-stripe-api-v2-core-account-links-create#September 2026 Endive Account Link configurations removal|Endive Account Link Create change]] says requests including that input fail from `2026-09-30.endive` onward. The dated quickstart supplies no evidence of successful execution on Endive. The Account Create fixture’s `configuration` is a different input. [Quickstart raw lines 286–300](../../raw/stripe-connect-saas-quickstart-2026-11-07.md#L286-L300), [2453–2467](../../raw/stripe-connect-saas-quickstart-2026-11-07.md#L2453-L2467) and [Endive changelog raw lines 7–17.](../../raw/stripe-changelog-endive-2026-09-30-removes-configurations-parameter-from-v2-core-account-links-api-2026-11-07.md#L7-L17)

Regenerate the Account Link at the refresh URL on expiration, prior visit, loss of platform access or account rejection. A return URL redirect signals that the connected account entered and exited the hosted flow. Outstanding requirements or capability readiness are still separate. [Quickstart raw lines 2728–2774.](../../raw/stripe-connect-saas-quickstart-2026-11-07.md#L2728-L2774)

- **Connected-account storefront.** Create Products and Prices and list the storefront catalog in connected-account context. Use the connected account for the shopper’s hosted Checkout Session. In the shopper fixtures that specify application fees, the one-time branch sets `payment_intent_data.application_fee_amount`. Some recurring shopper branches, including Node.js, use `subscription_data.application_fee_amount`; Java and .NET use the SDK equivalents of `subscription_data.application_fee_percent`. The differing recurring fee shapes are quickstart fixtures and do not confirm that both fields are accepted. [Quickstart raw lines 215–250](../../raw/stripe-connect-saas-quickstart-2026-11-07.md#L215-L250), [306–341](../../raw/stripe-connect-saas-quickstart-2026-11-07.md#L306-L341), [363–386](../../raw/stripe-connect-saas-quickstart-2026-11-07.md#L363-L386), [1775–1808](../../raw/stripe-connect-saas-quickstart-2026-11-07.md#L1775-L1808) and [2157–2173.](../../raw/stripe-connect-saas-quickstart-2026-11-07.md#L2157-L2173)
- **Platform SaaS subscription.** Create hosted Checkout in platform context with a platform recurring Price and the connected business’s v2 Account ID as `customer_account`. This fixture does not send an application fee. It retrieves the platform Checkout Session and passes its `customer_account` to Billing Portal so the business can manage the subscription. The shopper and platform Sessions use separate account contexts and Price IDs. [Quickstart raw lines 342–362](../../raw/stripe-connect-saas-quickstart-2026-11-07.md#L342-L362), [387–402](../../raw/stripe-connect-saas-quickstart-2026-11-07.md#L387-L402) and [2804–2814.](../../raw/stripe-connect-saas-quickstart-2026-11-07.md#L2804-L2814)

The guide calls for obtaining a webhook endpoint secret. The Node sample checks signatures when the secret is configured and omits signature verification when no secret is defined. The Java sample explicitly describes its unsigned parsing branch as testing without a real signature. It branches on completed and asynchronously failed Checkout Sessions, trial ending and subscription deletion, with placeholder business handlers. The test exercise covers success, 3DS and decline. The return-page display, handler stubs and test fixtures provide no production fulfillment result. See [[source-stripe-checkout-fulfillment#Delayed vs Immediate Payment Methods|Checkout fulfillment]] for the event-specific guidance. [Quickstart raw lines 403–470](../../raw/stripe-connect-saas-quickstart-2026-11-07.md#L403-L470), [1832–1855](../../raw/stripe-connect-saas-quickstart-2026-11-07.md#L1832-L1855) and [2816–2832.](../../raw/stripe-connect-saas-quickstart-2026-11-07.md#L2816-L2832)

## Related Pages

- [[stripe-accounts-v2#Accounts and configurations]]
- [[stripe-accounts-v2#Requirements and events]]
- [[source-stripe-balance-pay#Key Details]]
- [[source-stripe-checkout-fulfillment#Delayed vs Immediate Payment Methods]]
- [[source-stripe-connect-charges#Direct and indirect charges]]

## Raw Sources

- [[raw/stripe-connect-saas-quickstart-2026-12-29|December 29, 2026 · SaaS platform quickstart]]

- [[raw/stripe-connect-integrate-billing-connect-2026-12-29|December 29, 2026 · Charge SaaS fees to your connected accounts]]

- [[raw/stripe-connect-integrate-billing-connect-2026-11-07|Charge SaaS fees to your connected accounts]]
- [[raw/stripe-connect-saas-quickstart-2026-11-07|November 7, 2026 hosted Checkout quickstart for Connect SaaS platforms]]
