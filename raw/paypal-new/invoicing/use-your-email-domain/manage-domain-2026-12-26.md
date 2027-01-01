<!-- Source URL: https://developer.paypal.com/invoicing/use-your-email-domain/manage-domain.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Manage your domain
description: Manage your verified custom email domain and sender settings.
badges:
  - type: neutral
    text: Dashboard
---

# Manage your domain (/invoicing/use-your-email-domain/manage-domain)



Manage your verified custom email domain after you complete the initial setup. Before you begin, [Set up your domain](/invoicing/use-your-email-domain/set-up-domain).

## Update your sender email prefix [#update-your-sender-email-prefix]

You can update your sender email prefix at any time without re-verifying your domain.

1. From the [PayPal dashboard](https://developer.paypal.com/dashboard/), go to **Invoicing** > **Settings** > **Domain**.
2. Select **Update Sender Prefix**.
3. Enter your new prefix.
4. Select **Save**.

Your updated sender address appears in the **Domain** settings.

> **Note:** Avoid changing your sender prefix frequently. It may cause confusion for buyers who recognize your existing sender address.

## Deactivate your domain [#deactivate-your-domain]

Deactivating your domain reverts all invoice emails to [service@paypal.com](mailto:service@paypal.com) until you reactivate it. Your domain remains verified and you can reactivate it at any time.

1. Go to **Invoicing** > **Settings** > **Domain**.
2. Select **Deactivate Domain**.

Your domain status updates to inactive and invoice emails revert to [service@paypal.com](mailto:service@paypal.com).

## Reactivate your domain [#reactivate-your-domain]

1. Go to **Invoicing** > **Settings** > **Domain**.
2. Slide the toggle to activate domain.

Your domain status updates to active and invoice emails resume sending from your custom domain.

## Remove your domain [#remove-your-domain]

Removing your domain permanently reverts all invoice emails to [service@paypal.com](mailto:service@paypal.com). To use a custom domain again, complete the setup wizard from the beginning.

1. Go to **Invoicing** > **Settings** > **Domain**.
2. Select **Remove Domain**.

Your domain is removed, and invoice emails revert to [service@paypal.com](mailto:service@paypal.com) permanently.

After removing the domain from PayPal, clean up the unused DNS records from your DNS provider.

## Ongoing domain monitoring [#ongoing-domain-monitoring]

After initial verification, PayPal continuously monitors your domain to ensure email deliverability is maintained. If a record goes missing or becomes invalid, custom sending is suspended and emails revert to [service@paypal.com](mailto:service@paypal.com) until the records are restored.

You receive email notifications for the following domain lifecycle events:

| Event                                                                       | Action required                                                              |
| --------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| Domain verified                                                             | Activate your domain from Invoicing settings.                                |
| Verification failed                                                         | Review and correct your DNS records, then re-verify from Invoicing settings. |
| Transient error reverted to [service@paypal.com](mailto:service@paypal.com) | No action required. PayPal will attempt to re-verify automatically.          |
| Transient error resolved and domain verified                                | Activate your domain from Invoicing settings.                                |

## Switch to a different domain [#switch-to-a-different-domain]

Each merchant account supports one custom domain at a time. To switch to a new domain, remove your existing domain first, then run through the dashboard setup again.

### [Troubleshooting](/invoicing/use-your-email-domain/troubleshooting)

Resolve verification failures, bounce issues, and DNS configuration errors.

### [Set up your custom email domain](/invoicing/use-your-email-domain/set-up-domain)

Configure your subdomain, add DNS records, and verify ownership with PayPal.
