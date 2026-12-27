---
title: "Stripe — Shopware 6 app user guide"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/shopware6/user-guide"
raw_files:
  - "stripe-use-stripe-apps-shopware6-user-guide-2026-11-07.md"
tags: [stripe, shopware]
---

## Overview

The November 7, 2026 guide described how merchants using the Stripe Payments for Shopware 6 app could inspect payments, cancel authorizations, refund orders and troubleshoot legacy webhook notifications and shop synchronization issues.

## Key takeaways and detail locators

- The order’s **Payments** tab showed customer and order identifiers, customer email, Payment Intent status, payment method, fraud risk score and payment timeline (L11–L19).
- Merchants could cancel an uncaptured payment with **Authorized** status by changing the Shopware order status from **Authorized** to **Canceled** or selecting **Cancel** inside the order in the Stripe Dashboard (L21–L26).
- For a `Paid` order, merchants could change the payment status to `Refunded` under **Orders** > **Overview** in Shopware administration. **Both `Refunded (partially)` and `Refunded` generated a full refund.** Shopware did not support partial refunds in this workflow (L28–L35).
- The app created no client-side webhooks because synchronization went through Stripe’s systems. An old webhook registered by the previous Stripe plugin could still trigger *Webhook failed* emails without interfering with the app. To stop those emails, merchants could select the old webhook URL in Workbench’s **Webhooks** tab, choose **Delete** and confirm **Delete webhook** (L37–L45).
- A server migration or URL change could invalidate the registered shop URL and break connectivity. Copying the entire production database to staging could give both shops the same `shopId`, potentially corrupting data and making webhook notifications from the two shops appear to come from one shop (L47–L53).
- The guide recommended reinstalling the app in **production** to renew credentials and restore the connection. For staging and development, it recommended clean installations with fresh databases, without copying production data (L55–L57).
- If a fresh database was unavailable, the fallback was to delete the `core.app.shopId` row from `system_config`. **This reset the configuration for all installed applications.** Reinstalling the Stripe app then established new IDs and credentials (L59).
- To reinstall, merchants could open **Extensions** > **My Extensions** in Shopware administration, select **Uninstall** from the Stripe app’s actions menu and choose **Install the App** after the page refreshed (L61–L67).

## Related

- [[stripe]]
- [[stripe-shopware]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-shopware6-user-guide-2026-11-07|use-stripe-apps/shopware6/user-guide · 2026-11-07]]
