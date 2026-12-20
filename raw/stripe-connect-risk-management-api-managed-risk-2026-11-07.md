<!-- Source URL: https://docs.stripe.com/connect/risk-management/api-managed-risk -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# API-based Managed Risk

Use Managed Risk while retaining control over your interaction with connected accounts.

You can use Stripe APIs to integrate Managed Risk in your own website interface without providing embedded or hosted onboarding and Dashboard access. This allows you to offload the financial risk of unrecoverable negative balances to Stripe, while still controlling interactions with your connected accounts. These interactions include:

- Email communications
- Notification alerts
- Onboarding
- Authentication

## Responsibilities

Integrating Managed Risk without direct Stripe communication to your connected accounts requires you to assume the following responsibilities:

- **Merchant support**: You must provide support to your connected accounts regarding payments, payouts, and risk issues.
- **Communication systems**: Because we won’t email your users, you must build systems to receive Stripe webhooks and alert your users to complete required actions to resolve a risk intervention.

## Requirements

You must meet the following requirements to mitigate the risk associated with owning primary interactions with your connected accounts.

- Your user authentication (whether internally managed or 3P managed) must meet or exceed Stripe’s minimum requirements.
- You must have a history of very low account takeover rates.
- You must [configure access policies](https://docs.stripe.com/keys.md#access-policies) to allow Stripe API calls only from your known servers.
- You must use [restricted access API keys](https://docs.stripe.com/keys.md#create-restricted-api-key).

## Access the preview

### Request to join the preview for API-based Risk Management.

Enter your email to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/connect/risk-management/api-managed-risk" \
  -d '{"email": "EMAIL", "preview": "api_based_managed_risk_preview"}'
```
