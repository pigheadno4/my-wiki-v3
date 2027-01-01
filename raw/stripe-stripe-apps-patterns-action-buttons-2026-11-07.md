<!-- Source URL: https://docs.stripe.com/stripe-apps/patterns/action-buttons -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Action buttons for Stripe Apps

Learn where to add action buttons in your Stripe app.

Keep action buttons in a consistent place.

## Before you begin

[Create an app](https://docs.stripe.com/stripe-apps/create-app.md).

## Suggested use

- Place action buttons in the header to make sure they’re visible to users, even when content flows off-screen. Use the header that matches the view:
  - **Drawer views**: Pass up to three buttons to the `actions` prop of [ContextView](https://docs.stripe.com/stripe-apps/components/contextview.md). They appear directly under the drawer header.
  - **[Full-page apps](https://docs.stripe.com/stripe-apps/patterns/full-page-apps.md)**: Use the `pageAction` prop of [FullPageView](https://docs.stripe.com/stripe-apps/components/fullpageview.md) for a primary action that applies across your app. It appears in the Dashboard page header on every tab. On a detail view, use the `actions` prop of [DetailPage](https://docs.stripe.com/stripe-apps/components/detailpage.md#page-actions) for actions on the selected item, with the primary action first.
- Place actions that apply to a single section of a full-page app in that section’s module, using the `extraActions` prop of [PageModule](https://docs.stripe.com/stripe-apps/components/overviewpage.md#pagemodule). [OverviewPage](https://docs.stripe.com/stripe-apps/components/overviewpage.md) doesn’t have its own header, so use modules for actions specific to a tab.
- When content areas don’t require a scroll bar, place buttons below the content.
![Action buttons below the header in two drawer views](https://b.stripecdn.com/docs-statics-srv/assets/action-buttons.f204ac997c38fd5c2d63d6775da482a0.png)

Action buttons in drawer views
