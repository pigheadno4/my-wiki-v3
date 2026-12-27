---
title: "Stripe — How to publish an app to the Stripe App Marketplace"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/publish-app"
raw_files:
  - "stripe-stripe-apps-publish-app-2026-11-07.md"
tags: [stripe, apps]
---

## Overview

The November 7, 2026 guide described how developers prepared a public Stripe App, submitted its Marketplace listing for review and published it after approval. It distinguished public distribution from team-only installation and limited external testing.

## Key takeaways and detail locators

- Publication required an activated account and a business purpose outside Stripe’s prohibited and restricted businesses list. Stripe supported one published app per account and English listings only. Developers had to contact Stripe to remove an app from the Marketplace. (L9–17)
- Developers set `distribution_type` to `public`, added permissions, selected a version and uploaded the app. Dashboard apps needed matching UI views, while data-only integrations without a UI left `ui_extension` empty. The manifest and listing had to match on name and logo. Developers had to remove localhost and dummy redirect URLs before upload because they could enable unauthorized redirects. (L29–90)
- Third-party OAuth providers had to verify and approve the app, and developers were to request only necessary permissions. For Stripe authentication, the guide marked Connect Stripe authentication as deprecated and directed developers to [Stripe Apps OAuth 2.0](https://docs.stripe.com/stripe-apps/api-authentication/oauth.md#publish-app). Review required the live-mode Public Install URL from Settings. The External Test URL was for local testing and implementation only. Before publication, Stripe reviewers could use the public URL to install the app, while the developer and public could not access it. (L96–105, L200)
- Checkout payment links had to take users through the developer’s external payment page before Stripe Checkout. For subscription upgrades, the guide illustrated showing plan details and cost on the developer’s website first. Paid subscriptions required a pricing page, with disclosed fees and prices consistent with off-market pricing. (L98–99, L145–148, L203)
- The listing table covered naming restrictions, feature descriptions and images, pricing, support, privacy and permissions. Screenshots could not show real customer data or the app during testing. Full-page apps needed review instructions explaining how to open the view from Dashboard Apps. (L122–159, L201–202)
- Review guidance had to cover onboarding and all key production features. Stripe required test accounts only, credentials for the highest app role, any necessary test data and instructions for connecting through app installation instead of Connect onboarding. Region-restricted apps also needed supported regions and Stripe test account credentials with the latest app version installed. (L160–161)
- The submission checklist called for detailed permission explanations, particularly for Issuing, removal of hard-coded API keys, authentication checks and testing across roles in both a sandbox and live mode. Updated submissions needed testing instructions for new user-facing changes. (L192–200)
- The guide specified an approval or feedback email in four business days. Rejection came with feedback for resubmission. After approval, developers could preview the listing through **Review and publish**, choose **Cancel and edit** for another review, or click **Publish** to make the app discoverable and available for installation by Stripe account users. App or listing changes required another successful review. Analytics could appear as soon as 24 hours after publication. (L24–27, L205–217)

> [!warning] Contradiction
> The key-feature guidance set a 5 MB image maximum (L141), while the Image row allowed up to 10 MB (L144). The test credentials row allowed developers to disable MFA or explain how reviewers could pass it (L161), while the submission checklist said credentials should not require 2FA (L197). The guide did not resolve either discrepancy.

## Related

- [[stripe]]
- [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-publish-app-2026-11-07|stripe-apps/publish-app · 2026-11-07]]
