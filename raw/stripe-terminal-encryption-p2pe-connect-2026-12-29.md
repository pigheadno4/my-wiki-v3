<!-- Source URL: https://docs.stripe.com/terminal/encryption/p2pe-connect -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Point-to-point encryption (P2PE) and Connect

Apply account P2PE settings to your Terminal Connect integration.

For Connect integrations, the charge type and reader owner determine whether the connected account’s or platform’s P2PE settings apply.

## Determine which P2PE settings apply 

| Charge type | Reader owner | P2PE settings |
| --- | --- | --- |
| [Direct charges](https://docs.stripe.com/connect/direct-charges.md) | Connected account | The connected account’s settings apply. |
| [Direct charges with platform-owned readers](https://docs.stripe.com/terminal/features/connect.md#direct-platform) | Platform | The platform’s settings apply. |
| [Destination charges](https://docs.stripe.com/connect/destination-charges.md) | Platform | The platform’s settings apply. |

## Allow connected accounts to enable P2PE

You must allow connected accounts to enable P2PE before they can configure their P2PE settings.

1. In the platform Dashboard, go to **Settings** > **Connect** > **Terminal encryption**.
2. Click **Allow P2PE enablement**.
3. If Stripe identifies noncompliant Apps on Devices deployments, [make every platform deployment P2PE compliant](https://docs.stripe.com/terminal/encryption/p2pe.md#make-deployments-compliant), then resubmit your request.

## Prevent connected accounts from enabling P2PE 

To prevent connected accounts from enabling P2PE, first disable P2PE on all connected accounts. Then, in your platform Dashboard, go to **Settings** > **Connect** > **Terminal encryption** and click **Disallow P2PE enablement**.
