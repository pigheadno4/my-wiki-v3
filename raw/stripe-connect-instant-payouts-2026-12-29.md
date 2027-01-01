<!-- Source URL: https://docs.stripe.com/connect/instant-payouts -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Instant Payouts for Connect

Offer connected accounts immediate access to their funds with instant payouts.

If you want to enable Instant Payouts and you’re a Stripe Dashboard user, see [Instant Payouts for Stripe Dashboard users](https://docs.stripe.com/payouts/instant-payouts.md).

With Instant Payouts, Connect platforms and marketplaces can allow their connected accounts to access their balances immediately following a successful charge. Instant Payouts are available at any day or time, including weekends and holidays, and funds typically settle in the associated debit card or bank account within 30 minutes.

You can use Instant Payouts to:

- Attract and retain new connected accounts
- Realize additional revenue by [assessing a fee](https://docs.stripe.com/connect/instant-payouts.md#monetization-and-fees)

Funds acquired from card payments are available for Instant Payouts as soon as the charge is complete. Funds from bank debit payment methods, such as ACH, are only available for Instant Payouts after the payment has settled.

## Eligible connected accounts 

Instant Payouts requires your platform to have an active Instant Payouts daily volume limit (see [Daily volume limits](https://docs.stripe.com/connect/instant-payouts.md#eligibility-and-daily-volume-limits)).

Instant Payouts can also be made to connected accounts that are in different regions from the platform.

Instant Payouts are available for connected accounts when:

- The connected account is onboarded using full [terms of service](https://docs.stripe.com/connect/service-agreement-types.md).
- The connected account is using the local currency for payout.
- Both the platform and connected account are in supported countries. Instant Payouts are available to platforms and their connected accounts in the following countries.

### Availability 

- AE
- AU
- CA
- DK
- EU
- GB
- HK
- MY
- NO
- NZ
- SE
- SG
- US

### External Account Eligibility

> We recommend using the [External Bank Accounts](https://docs.stripe.com/api/external_account_bank_accounts/object.md) API and [External Account Cards](https://docs.stripe.com/api/external_account_cards/object.md) API to manage payout accounts for both Accounts v1 and Accounts v2. If your integration uses the Accounts v1 API to manage the [external_account](https://docs.stripe.com/api/accounts/object.md#account_object-external_accounts) property, you don’t need to update it.

To receive Instant Payouts, a connected account must have an eligible external account. An external account in the context of Stripe Connect refers to a bank account or debit card associated with a connected account, and eligibility varies by country.

If you’re responsible for [connected accounts that might not be able to refund negative balances](https://docs.stripe.com/connect/risk-management.md#identify-negative-balance-responsibility), enable Stripe-hosted onboarding and dashboard interfaces to collect debit card details. To enable this, go to your [External Account settings](https://dashboard.stripe.com/settings/connect/payouts/external_accounts), and under **Allow debit cards?**, select **Yes**.

| Country | Eligible External Account Type |
| --- | --- |
| US, GB, European Union (Euro Area), SE, DK, SG, AU | Debit card or bank accounts that support Instant Payouts ([check supported banks](https://docs.stripe.com/payouts/instant-payouts-banks.md)) |
| CA,CZ,HU,NO,PL,RO,NZ,MY,AE | Debit card ([check supported banks](https://docs.stripe.com/payouts/instant-payouts-banks.md)) |
| HK | Bank accounts that support Instant Payouts ([check supported banks](https://docs.stripe.com/payouts/instant-payouts-banks.md)) |

> #### Prepaid debit cards
> 
> Prepaid debit cards are not supported for Instant Payouts in the United States.

Verify that the connected account can receive Instant Payouts and has an eligible external account.

Confirm that the connected account has an external account that can receive Instant Payouts by calling the [External Accounts API](https://docs.stripe.com/api/external_account_bank_accounts/list.md) with the connected account’s `Account` ID.

External accounts that include `instant` in the `available_payout_methods` array can receive Instant Payouts. The response returns the account’s 10 most recently active external accounts, and you can paginate through the results if you need to review more than the default display of 10.

```curl
curl https://api.stripe.com/v1/accounts/{{CONNECTED_ACCOUNT_ID}}/external_accounts \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Account: {{CONNECTED_ACCOUNT_ID}}"
```

```json
{
  "object": "list",
  "data": [
    {
      "object": "bank_account",
      "available_payout_methods": [
        "standard",
        "instant"
      ],
      ...
    }
  ]
}

```

### Invite connected accounts to add eligible accounts

If a connected account doesn’t have an external account that’s eligible for Instant Payouts, you can prompt them to provide one and add it using the [External Accounts API](https://docs.stripe.com/api/external_account_bank_accounts/create.md).

```curl
curl https://api.stripe.com/v1/accounts/{{CONNECTED_ACCOUNT_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Account: {{CONNECTED_ACCOUNT_ID}}" \
  -d "external_account={{BANK_ACCOUNT_TOKEN_ID}}"
```

> For information on how to manage which of your connected accounts are eligible for Instant Payouts, see the section on [Managing Risk and Eligibility](https://docs.stripe.com/connect/instant-payouts.md#manage-risk-and-eligibility) below.

## Monetization and fees

Some marketplaces and platforms choose to monetize Instant Payouts, offering the convenience for a fee. If you monetize Instant Payouts, Stripe supports two methods of fee collection: Application Fees and account debits.

### Application fees

With [Application Fees](https://docs.stripe.com/api/application_fees.md), Stripe collects the fee you determine and initiates the Instant Payout synchronously. Stripe recommends applying an application fee because it’s a single, seamless transaction:

- Users can’t pay out more than their available balance
- Fees can be refunded through the API or the Dashboard
- Monetization options include fixed or variable fees with minimums and maximums
- Fees are paired to your Instant Payouts revenue with the [Payout Object](https://docs.stripe.com/api/payouts/object.md), helping with reporting and reconciliation. You can view your collected fees in the [Payments tab](https://dashboard.stripe.com/connect/application_fees) in the Dashboard

You can control application fee pricing for Instant Payouts using the [Platform Pricing Tool](https://dashboard.stripe.com/test/settings/connect/platform_pricing/instant_payouts) in your Dashboard.

> When using application fees, always use the `Balance` object’s [instant_available.net_available](https://docs.stripe.com/api/balance/balance_object.md#balance_object-instant_available-net_available) property to determine the maximum payout amount. Use the `amount` field on the relevant `net_available` entry, which reflects the balance after your application fee has been deducted. Using the gross `instant_available.amount` instead can cause payout failures because the connected account would attempt to pay out more than what’s available after your fee is subtracted.

### Account debits

You can [directly debit](https://docs.stripe.com/connect/account-debits.md) your connected account’s Stripe balance and credit your platform account’s Stripe balance to collect fees. After the Instant Payout, call the [Charge API](https://docs.stripe.com/api.md#create_charge), specifying the connected account ID as the `source` parameter. Consider the following limitations when using account debits to collect Instant Payout fees:

- Both your platform and the connected account must be in the same region.
- You must get legally binding consent from your connected accounts.
- Account debits carry an [additional cost](https://stripe.com/connect/pricing).
- Debiting an account can’t make the connected account balance become negative unless you have [reserves enabled](https://docs.stripe.com/connect/account-balances.md#understanding-connected-reserve-balances) (on by default for all new platforms created after January 31, 2017) and have a bank account in the same currency as the debit.
- If the connected account has already paid out their available balance in full, you might be delayed in collecting the fee.
- Reconciliation requires maintaining an internal database of debits and related payouts.

## Enable your connected accounts to initiate instant payouts

You can initiate Instant Payouts either manually on your users’ behalf or use the Stripe APIs or [Connect embedded components](https://docs.stripe.com/connect/get-started-connect-embedded-components.md) to create user interfaces that allow your users to initiate an Instant Payout themselves. When you initiate Instant Payouts on your users’ behalf, make sure to follow the instructions and authorizations provided by your users.

#### Embedded components

You can enable your connected accounts to initiate Instant Payouts directly from your website by using the [instant-payouts-promotion](https://docs.stripe.com/connect/supported-embedded-components/instant-payouts-promotion.md) component, [balances](https://docs.stripe.com/connect/supported-embedded-components/balances.md) component, or [payouts](https://docs.stripe.com/connect/supported-embedded-components/payouts.md) component, and then enabling the `instant_payouts` [account session feature](https://docs.stripe.com/api/account_sessions/create.md#create_account_session-components-balances-features-instant_payouts). Connect embedded components offer an alternative to using the API directly and handle evaluating eligibility and making all relevant API calls to initiate an Instant Payout.

Note: The following is a preview/demo component that behaves differently than live mode usage with real connected accounts. The actual component has more functionality than what might appear in this demo component. For example, for connected accounts without Stripe dashboard access (custom accounts), no user authentication is required in production.

Learn how to [get started with Connect embedded components](https://docs.stripe.com/connect/get-started-connect-embedded-components.md) or create an integration using the [quickstart](https://docs.stripe.com/connect/connect-embedded-components/quickstart.md).

#### API

1. Call [retrieve balance](https://docs.stripe.com/api/balance/balance_retrieve.md), expanding [instant_available-net_available](https://docs.stripe.com/api/balance/balance_object.md#balance_object-instant_available-net_available).

The property `instant_available.net_available` is the connected account’s instant balance net of platform fees for each instantly available destination. You must use this field if you’re monetizing with [Application Fees](https://docs.stripe.com/connect/instant-payouts.md#application-fees). This amount is calculated from the platform’s Application Fee pricing structure set in the Dashboard.

The property `instant_available.amount` is the connected account’s gross balance, not including any platform fees.

The following example shows a platform setting 2% pricing for any USD Instant Payout:

```curl
curl -G https://api.stripe.com/v1/balance \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Account: {{CONNECTED_ACCOUNT_ID}}" \
  -d "expand[]=instant_available.net_available"
```

```json
{
  "object": "balance",
  "available": [
    {
      "amount": 500,
      "currency": "usd",
      "source_types": {
        "card": 500
      }
    }
  ],
  "instant_available": [
    {
      "amount": 500,
      "currency": "usd",
      "net_available": [
        {
          "amount": 490,
          "destination": "{{BANK_ACCOUNT_ID}}",
          "source_types": {
            "card": 490
          }
        }
      ],
      "source_types": {
        "card": 500
      }
    }
  ],
  ...
}
```

> Funds from card charges are available immediately, but funds from bank debits (such as ACH) aren’t available immediately.

Key considerations:

- `net_available` only appears when included as an [expanded parameter](https://docs.stripe.com/api/expanding_objects.md).
- `net_available` only appears for connected accounts. You’ll receive an error expanding this for your platform.
- A hash in `net_available` only appears for instantly-available external accounts. External accounts that aren’t valid instant payouts destinations won’t appear.
- External accounts can have different `net_available` balances based on external account properties and platform-set pricing rules.

1. Call [create payout](https://docs.stripe.com/api/payouts/create.md) with `method=instant`. Use the amount field corresponding with your monetization strategy: either `instant_available.amount` or the `amount` on the `net_available` entry for the desired external account. Pass the entry’s `destination` value in the `destination` parameter.

```curl
curl https://api.stripe.com/v1/payouts \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Account: {{CONNECTED_ACCOUNT_ID}}" \
  -d amount=490 \
  -d currency=usd \
  -d method=instant \
  -d "destination={{BANK_ACCOUNT_TOKEN_ID}}"
```

> Instant payouts to ineligible external accounts will fail, so [confirm eligibility](https://docs.stripe.com/connect/instant-payouts.md#external-account-eligibility) before surfacing the capability to your connected accounts.

1. View your [application fee](https://docs.stripe.com/api/application_fees/retrieve.md) that was created by the payout.

```curl
curl https://api.stripe.com/v1/application_fees/{{APPLICATION_FEE_ID}} \
  -u "<<YOUR_SECRET_KEY>>:"
```

#### Dashboard

You can manually initiate an Instant Payout for a connected account in the Dashboard. If you want your connected accounts to have the ability to do this independently from your website, use Connect Embedded Components or the API.

To initiate an Instant Payout manually in the Dashboard:

1. Go to the specific Connected Account page.
2. If the Connected Account has an Instant Available balance, click **Pay out account balance**.
3. In the modal, enter the amount and choose **Instant** as the payout type.
4. Click **Pay out** to complete the payment.

## Eligibility and daily volume limits 

Each platform account has a maximum amount that it can pay out instantly per day across all connected accounts. Your connected accounts can’t initiate Instant Payouts after you reach your daily limit. Daily limits reset at midnight US Central Time (CT).

## Manage risk and eligibility 

When platforms and marketplaces are liable for losses, you’re liable for uncovered negative balances due to refunds or disputes on instantly paid out funds.

Because Instant Payouts deliver funds before the dispute window closes, Stripe recommends setting risk parameters to protect your platform from unintended losses. We provide a number of [best practices for managing fraud and risk](https://docs.stripe.com/connect/risk-management/best-practices.md#fraud), such as setting trust thresholds like the following:

- Minimum processing volume
- Days active
- Chargeback rate

### Use the Stripe Dashboard to manage your risk  (Private preview)

You can use the Stripe Dashboard eligibility tools to determine which of your accounts are eligible for Instant Payouts based on your target values for these fields. When you’re liable for negative balances, users that meet your criteria will get access to Instant Payouts in their Express Dashboard, Standard Dashboard, or embedded components.

Sign in to request access to Dashboard eligibility tools for Instant Payouts in private preview.

If you don’t have a Stripe account, you can [register here](https://dashboard.stripe.com/register).

## Market Instant Payouts 

Your marketing of Instant Payouts to Connected Accounts must clearly and conspicuously disclose any fees you intend to apply for Instant Payouts.

Make sure your marketing is consistent with Stripe’s marketing of the product, which states that: “You can request Instant Payouts 24/7, including weekends and holidays, and funds typically appear in the associated bank account or debit card within 30 minutes”. Instant Payouts typically settle within 30 minutes, but might be delayed, depending on your bank.

## Pricing

Regardless of your monetization decisions, Stripe charges marketplaces and platforms a [fee for all Instant Payouts](https://stripe.com/connect/pricing). Each Instant Payout transaction has a minimum and maximum amount dependent on the currency. These fees are assessed as part of your overall Connect fees.

| Country | Instant Payout minimum | Instant Payout maximum |
| --- | --- | --- |
| US | 0.50 USD | 9,999 USD |
| CA | 0.60 CAD | 9,999 CAD |
| SG | 0.50 SGD | 9,999 SGD |
| GB | 0.40 GBP | 9,999 GBP |
| AU | 0.50 AUD | 9,999 AUD |
| European Union (Euro Area) | 0.40 EUR | 9,999 EUR |
| CZ | 10.00 CZK | 99,999 CZK |
| DK | 5.00 DKK | 9,999 DKK |
| HU | 200.00 HUF | 999,999 HUF |
| NO | 5.00 NOK | 9,999 NOK |
| PL | 2.00 PLN | 9,999 PLN |
| RO | 2.00 RON | 9,999 RON |
| SE | 5.00 SEK | 9,999 SEK |
| NZ | 0.50 NZD | 9,999 NZD |
| MY | 2.00 MYR | 9,999 MYR |
| AE | 2.00 AED | 9,999 AED |
| HK | 5.00 HKD | 9,999 HKD |

If your connected accounts need to make larger individual Instant Payouts, contact [Stripe Support](https://support.stripe.com/). Limit increases are subject to risk review.

## See also

- [Instant Payouts for Stripe Dashboard users](https://docs.stripe.com/payouts/instant-payouts.md)
