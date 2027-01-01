<!-- Source URL: https://docs.stripe.com/issuing/connect/inactive-accounts-management -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Inactive connected accounts offboarding

Learn how connected accounts can be affected because of inactivity.

Inactive issuing accounts can pose a risk to platforms because of an increased chance for lost or compromised cards, which could result in transaction fraud. To mitigate this risk, Stripe disables the issuing capability on inactive connected accounts globally. Stripe sends notices to connected accounts that have lost access to Issuing because of inactivity. See [the email template](https://docs.stripe.com/issuing/commercial-compliance/issuing-regulated-customer-notices.md?issuing-notices-sender=platform#account-closed-by-stripe-for-inactivity), along with the customization options.

> If you previously received communication from Stripe about deactivating access to Issuing for connected accounts without Issuing activity, review this guide to understand additional changes coming with this update.

## Inactivity criteria

Stripe disables Issuing on accounts that haven’t authorized any card transactions in the past 13 months (395 days). For accounts with additional capabilities, Stripe only disables Issuing if there have also been no payments or Treasury for platforms transactions in the prior 395 days, and the financial account balance is 9.99 or less in your currency.

## Identify disabled accounts

You can listen to a webhook event that we send 30 days (US) or 60 days (UK and Europe) before a connected account loses Issuing access because of inactivity. Listen to the `capability.updated` or `account.updated` webhooks with the `card_issuing.activity` parameter in the requirements hash. Use this event to display or send notifications to connected accounts about the impending inactivity closure. During this timeframe, users can prevent the inactivity closure by executing a transaction or performing any action that qualifies as issuing activity.

When we disable Issuing for inactivity, we mark the connected account’s `card_issuing` capability status as `inactive`.

## Effect of disabling Issuing for inactivity

When Issuing is disabled, all card authorizations from cards associated with this account are declined, but other capabilities such as payments and Treasury for platforms remain unaffected. To reactivate Issuing on an account, re-collect the account’s acceptance of the Issuing terms of service and pass the new acceptance date and IP address in the [settings.card_issuing.tos_acceptance](https://docs.stripe.com/api/accounts/update.md#update_account-settings-card_issuing-tos_acceptance) parameter of the Accounts API. Previously created cards in reactivated accounts become active again and can be used for transactions.

## Recommended updates

Consider these updates for your users:

- Notify users 30 days (US) or 60 days (UK and Europe) in advance that we’ll close their card because of inactivity, after receiving the `account.updated` webhook with the `card_issuing.activity` parameter in the requirements hash.
- Minimize inactive Issuing accounts by delaying Issuing capability requests until users show interest.

## Impact to inactive cards or cardholders

We only disable Issuing if all cardholders and cards within a connected account are inactive. We don’t have an inactivity process for individual inactive cards or cardholders.
