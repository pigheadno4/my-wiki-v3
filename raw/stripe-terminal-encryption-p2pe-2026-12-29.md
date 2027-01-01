<!-- Source URL: https://docs.stripe.com/terminal/encryption/p2pe -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Use point-to-point encryption (P2PE)

Check your eligibility and enable P2PE.

> #### Connect integrations
> 
> If you use Connect, verify that your charge type and reader ownership model support P2PE before you enable it. See [Use P2PE with Connect](https://docs.stripe.com/terminal/encryption/p2pe-connect.md).

## Enable P2PE 

1. In the Dashboard, go to **Settings** > **Terminal** > **Encryption**.
2. Under **Point-to-point encryption (P2PE)**, click **Enable P2PE**.
3. After you enable P2PE, reboot your readers to apply the setting.

If you already use [Apps on Devices](https://docs.stripe.com/terminal/features/apps-on-devices/overview.md), Stripe checks your app deployments for P2PE compliance. You must [update any noncompliant deployments](https://docs.stripe.com/terminal/encryption/p2pe.md#make-deployments-compliant) before you can enable P2PE.

## Make your deployments P2PE compliant 

To make an app P2PE compliant, Stripe must [manually review and approve the app version](https://docs.stripe.com/terminal/features/apps-on-devices/app-review.md). After you request P2PE enablement, Stripe manually reviews all new app versions and prevents you from including noncompliant versions in new deployments.

1. For each app with a previously auto-approved version, upload a new version and [submit it for manual review](https://docs.stripe.com/terminal/features/apps-on-devices/submit.md).
2. After Stripe approves the new app version, [deploy it to your deploy groups](https://docs.stripe.com/terminal/features/apps-on-devices/deploy-in-dashboard.md). Make each deployment mandatory so that every reader installs the compliant version the next time it turns on.
3. Roll out each deployment to all readers in its deploy group.
4. After all deployments are complete, return to **Settings** > **Terminal** > **Encryption**, and click **Re-check and enable**.

## Disable P2PE 

To cancel an enablement request or disable P2PE for an account, go to **Settings** > **Terminal** > **Encryption**, and click **Disable**. Terminal continues to use end-to-end encryption after you disable P2PE.
