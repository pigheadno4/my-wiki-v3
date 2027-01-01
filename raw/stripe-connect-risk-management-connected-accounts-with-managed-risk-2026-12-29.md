<!-- Source URL: https://docs.stripe.com/connect/risk-management/connected-accounts-with-managed-risk -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Create connected accounts with Managed Risk

Create connected accounts where Stripe manages credit and fraud risk and assumes losses from unrecoverable negative balances.

Create connected accounts with [**defaults.responsibilities.losses\_collector**](https://docs.stripe.com/api/v2/core/accounts/create.md?rds=1#v2_create_accounts-defaults-responsibilities-losses_collector) set to `stripe` when your platform plans to use [Managed Risk](https://docs.stripe.com/connect/risk-management/managed-risk.md). With Managed Risk, Stripe manages credit and fraud risk and assumes losses from unrecoverable negative balances on connected accounts. This configuration is recommended for SaaS platforms, as well as any platforms that want Stripe to manage risk and can use direct charges.

## Code sample

The following code sample creates a connected account with Stripe as the fees collector, Stripe as the losses collector, and the full Stripe Dashboard, to enable you to get started with minimal additional setup. Adjust the parameters as needed for your particular use case.

If you use a [restricted API key](https://docs.stripe.com/keys.md#create-restricted-api-key) for live-mode requests, grant it the **Merchant Configuration** write permission (`v2_account_merchant_write`), which includes the **Accounts v2** write permission (`v2_account_write`), so the key allows creating an Account with the `merchant` configuration.

```curl
curl -X POST https://api.stripe.com/v2/core/accounts \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "contact_email": "jenny.rosen@example.com",
    "dashboard": "full",
    "identity": {
        "country": "us"
    },
    "defaults": {
        "responsibilities": {
            "fees_collector": "stripe",
            "losses_collector": "stripe"
        }
    },
    "configuration": {
        "merchant": {
            "capabilities": {
                "card_payments": {
                    "requested": true
                }
            }
        }
    }
  }'
```

If you received an account-creation error because your request had your platform responsible for negative balances, update your integration:

- Use Accounts v2 for new Connect integrations; it provides configurable account behavior and supports newer Connect capabilities.
- If you were using the legacy `type` parameter with Accounts v1, Accounts v2 doesn’t use `type`. Instead, configure dashboard access, responsibilities, and supported configurations.
- Set **defaults.responsibilities.losses\_collector** to `stripe`.
- Retry account creation with the updated configuration.

If you were originally trying to create an `express` type account, set [**dashboard**](https://docs.stripe.com/api/v2/core/accounts/create.md?rds=1#v2_create_accounts-dashboard) to `express`. If you were originally trying to create a `custom` type account, set [**dashboard**](https://docs.stripe.com/api/v2/core/accounts/create.md?rds=1#v2_create_accounts-dashboard) to `none`. Then, refer to [Fee behavior on connected accounts](https://docs.stripe.com/connect/direct-charges-fee-payer-behavior.md) to determine what to set for the fees collector.

## Additional requirements for Managed Risk

Managed Risk has [specific onboarding and configuration requirements](https://docs.stripe.com/connect/risk-management/managed-risk.md#set-up-managed-risk). Review them before updating your integration.

Onboard connected accounts with [Stripe-hosted onboarding](https://docs.stripe.com/connect/hosted-onboarding.md) or [embedded onboarding](https://docs.stripe.com/connect/embedded-onboarding.md). If you aren’t using the full Stripe Dashboard or Express Dashboard, add the embedded [Notification Banner](https://docs.stripe.com/connect/supported-embedded-components/notification-banner.md) and [Account Management](https://docs.stripe.com/connect/supported-embedded-components/account-management.md) components so connected accounts can receive notifications and update their business information.

## If your platform plans to assume loss liability

If your business is a marketplace using destination charges or separate charges and transfers, you can create connected accounts where your platform is responsible for losses from unrecoverable negative balances. Set `application` as the losses collector. With this setup, your platform also manages credit and fraud risk.

Go to your [Platform profile](https://dashboard.stripe.com/settings/connect/platform-profile) settings to review and update your platform’s business model and loss-liability settings.

For SaaS platforms, use Managed Risk instead.
