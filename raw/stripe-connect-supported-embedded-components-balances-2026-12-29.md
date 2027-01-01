<!-- Source URL: https://docs.stripe.com/connect/supported-embedded-components/balances -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Balances

Show balance information and allow your connected accounts to perform payouts.

Balances renders the balance summary for the connected account, and information about any upcoming payouts. If you enable the balances component, connected accounts can also perform instant or manual payouts, or edit their payout schedule and [external bank accounts](https://docs.stripe.com/api/external_accounts.md). If Stripe is liable for a connected account’s negative balances, connected accounts can also proactively add money to their balance to avoid a negative balance and prevent business disruptions.

Your eligible connected accounts can also [manage settlement currencies and convert existing balances](https://docs.stripe.com/connect/supported-embedded-components/balances.md#currency-management).

> This component renders a subset of the UI included in the [payouts component](https://docs.stripe.com/connect/supported-embedded-components/payouts.md).

Note: The following is a preview/demo component that behaves differently than live mode usage with real connected accounts. The actual component has more functionality than what might appear in this demo component. For example, for connected accounts without Stripe dashboard access (custom accounts), no user authentication is required in production.

#### Account Sessions v1

When [creating an Account Session](https://docs.stripe.com/api/account_sessions/create.md), enable balances by specifying `balances` in the `components` parameter. You can enable or disable individual features of the balances component by specifying the `features` parameter under `balances`:

```curl
curl https://api.stripe.com/v1/account_sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "account={{CONNECTED_ACCOUNT_ID}}" \
  -d "components[balances][enabled]=true" \
  -d "components[balances][features][instant_payouts]=true" \
  -d "components[balances][features][standard_payouts]=true" \
  -d "components[balances][features][edit_payout_schedule]=true" \
  -d "components[balances][features][external_account_collection]=true"
```

#### Account Sessions v2 [Private preview]

Account Sessions v2 is in private preview. [Request access](https://docs.stripe.com/connect/using-v2-account-sessions.md).

When [creating an Account Session](https://docs.stripe.com/api/v2/core/account-sessions/create.md?api-version=2026-11-18.preview), enable balances by specifying `balances` in the `components` parameter.

Use the top-level `scopes` parameter to control capabilities across the session.

Account Sessions v2 doesn’t support adding money to balances through this component. Use Account Sessions v1 if your integration needs this functionality.

```curl
curl -X POST https://api.stripe.com/v2/core/account_sessions \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "account": "{{CONNECTED_ACCOUNT_ID}}",
    "components": {
        "balances": {
            "enabled": true
        }
    },
    "scopes": {
        "create_instant_payouts": "enabled",
        "create_standard_payouts": "enabled",
        "create_payout_schedule": "enabled",
        "manage_payout_methods": "enabled"
    }
  }'
```

After creating the account session and [initializing ConnectJS](https://docs.stripe.com/connect/get-started-connect-embedded-components.md#account-sessions), you can render the balances component in the front end:

#### JavaScript

```js
// Include this element in your HTML
const balances = stripeConnectInstance.create('balances');
container.appendChild(balances);
```

#### Account Sessions v1

In addition to the `instant_payouts` feature, enabling Instant Payouts might require additional steps:

#### Account Sessions v2 [Private preview]

In addition to setting the top-level `create_instant_payouts` scope to `enabled` or `use_dashboard_rules`, enabling Instant Payouts might require additional steps:

- If your platform collects fees for a connected account, you must set up Instant Payout monetization in the [Dashboard](https://dashboard.stripe.com/settings/connect/payouts/instant-payouts).
- If your platform is liable for a connected account’s negative balances, your platform and connected account must in a supported country for Instant Payouts and the accounts must meet the [eligibility criteria](https://docs.stripe.com/connect/instant-payouts.md#eligible-connected-accounts).
- If Stripe is liable for a connected account’s negative balances, [Stripe controls eligibility](https://docs.stripe.com/payouts/instant-payouts.md#eligibility-and-daily-volume-limits) for the account.

#### Account Sessions v1

> To use standard manual payouts, the connected account needs to have their [payout schedule](https://docs.stripe.com/connect/manage-payout-schedule.md) set to `manual`. You can enable payout schedule editing in the payouts component by setting the `edit_payout_schedule` feature to `true`.

#### Account Sessions v2 [Private preview]

> To use standard manual payouts, the connected account needs to have their [payout schedule](https://docs.stripe.com/connect/manage-payout-schedule.md) set to `manual`. You can enable payout schedule editing in the payouts component by setting the top-level `create_payout_schedule` scope to `enabled`.

## Payout details

Within **See details**, connected accounts can open [Payout details](https://docs.stripe.com/connect/supported-embedded-components/payout-details.md) by selecting their next payout’s expected arrival date.

## Manage currencies and convert balances  (Private preview)

Let your connected accounts manage settlement currencies and convert existing funds in the balances embedded component or [Express Dashboard](https://docs.stripe.com/connect/express-dashboard.md). [Request access](https://docs.stripe.com/connect/supported-embedded-components/balances.md#request-currency-management-access).

To allow your connected accounts to manage their settlement currencies, [enable multi-currency settlement](https://docs.stripe.com/connect/multi-currency-settlement.md) by turning on **Enable accounts to settle funds and receive payouts in multiple currencies** in your [Connect payout settings](https://dashboard.stripe.com/settings/connect/payouts/multicurrency-settlement).

After enablement, your connected accounts can perform the following actions within the balances embedded component:

- Select **Manage currencies** to choose which supported currencies to hold balances in. Managing settlement currencies changes your connected account’s currency configuration without converting existing funds.
- Select **Convert** to [convert eligible funds](https://docs.stripe.com/treasury/convert-funds.md) between currencies they’ve enabled for conversion. Currency conversion and multi-currency settlement have different eligibility requirements. Access to currency management doesn’t override them.

See [settlement pricing and minimum payout amounts](https://docs.stripe.com/payouts/multi-currency-settlement.md#multicurrency-settlement-fees) for supported settlement currencies and fees. If your platform pays Stripe fees, you can use cost passthrough to charge your connected accounts for each currency conversion or settlement in a non-primary currency. [Request access](https://docs.stripe.com/connect/cost-passthrough.md#request-access) to cost passthrough.

### See also

- [Fee payer behaviors](https://docs.stripe.com/connect/direct-charges-fee-payer-behavior.md#fee-payer-behaviors) for instant currency conversion
- [Connect settlement pricing](https://docs.stripe.com/connect/multi-currency-settlement.md#pricing) for multi-currency settlement. Stripe charges the multi-currency settlement fee when funds settle in a non-primary currency, not when your connected accounts manage their settlement currencies.

### Request access to currency management 

Use the form to request access to currency management features for your Connect platform. Submitting a request doesn’t immediately enable either capability. Stripe reviews your platform’s eligibility before granting access and emails you after enabling access. Before requesting access, review fees and cost passthrough.

### Request access to currency management

Sign in to the Stripe account you use for your Connect platform, then enter your work email to request access. We include your signed-in account with your request.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/connect/supported-embedded-components/balances" \
  -d '{"email": "EMAIL", "preview": "embedded_currency_management"}'
```
