<!-- Source URL: https://docs.stripe.com/stripe-apps/patterns -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Design patterns for Stripe Apps

Follow our recommended design patterns to expedite your Stripe app review.

Patterns function as the foundation of your app design. Think of them as a combination of components—for example, combining the **Spinner** and other individual components to create a **Loading screen**. As we establish new patterns, we’ll add guidance to this section. Follow these patterns as you design your app so that it functions in a consistent, clear, and scalable manner.

## Where patterns apply

Your app can display views in several places in the Dashboard. Each place uses its own root component:

- Drawer: A [ContextView](https://docs.stripe.com/stripe-apps/components/contextview.md) that opens alongside a Dashboard page, such as a customer’s details.
- Full-page app: A [FullPageView](https://docs.stripe.com/stripe-apps/components/fullpageview.md) that gives your app its own Dashboard page, with [routing](https://docs.stripe.com/stripe-apps/routing.md) between views.
- Settings: A [SettingsView](https://docs.stripe.com/stripe-apps/components/settingsview.md) on your app’s settings page.
- Onboarding: An [OnboardingView](https://docs.stripe.com/stripe-apps/components/onboardingview.md) that guides users through required setup after they install your app.

Most patterns apply everywhere. When a pattern works differently in a drawer or a full-page app, its page describes each case.

## Layout

Structure full-page apps, page modules, and the content inside them.

- [Full-page apps](https://docs.stripe.com/stripe-apps/patterns/full-page-apps.md): Learn how to build a custom Stripe Dashboard page that provides a complete, multi-view interface for your users.
- [Chart layout](https://docs.stripe.com/stripe-apps/patterns/chart-layout.md): Choose the right chart for your data and control sizing, arrangement, and layout within your app.
- [Lists](https://docs.stripe.com/stripe-apps/patterns/lists.md): Choose the right component to display a collection of items in a drawer or a full-page app.
- [Filter controls](https://docs.stripe.com/stripe-apps/patterns/filter-controls.md): Let users filter table rows with the Chip component.

## Onboarding

Help users sign in and set up your app before they reach your drawer or full-page app.

- [Onboarding flow](https://docs.stripe.com/stripe-apps/patterns/onboarding-experience.md): Guide users through the setup your app requires after installation.
- [Sign in](https://docs.stripe.com/stripe-apps/patterns/sign-in.md): Let users sign in or sign up with SignInView, in a drawer or a full-page app.
- [Settings sign in](https://docs.stripe.com/stripe-apps/patterns/settings-signin.md): Sign users in from your app’s settings page when your app has no drawer or full-page view.
- [Demo content](https://docs.stripe.com/stripe-apps/patterns/demo.md): Highlight your app’s main functionality before users sign in.
- [Additional context](https://docs.stripe.com/stripe-apps/patterns/additional-context.md): Share extra context on a separate screen so sign in stays focused.
- [Return to Stripe](https://docs.stripe.com/stripe-apps/patterns/redirects.md): Give users a clear path back to Stripe after your app sends them to another site.
- [Sign out](https://docs.stripe.com/stripe-apps/patterns/sign-out.md): Let users sign out of your app from a drawer or a full-page app.

## User actions

Place navigation and actions where users expect them in drawer views and full-page apps.

- [Back link](https://docs.stripe.com/stripe-apps/patterns/back-link.md): Let users return to a previous view with a back link or breadcrumbs.
- [Action buttons](https://docs.stripe.com/stripe-apps/patterns/action-buttons.md): Place primary actions in the drawer header, page header, or page module.

## Status

Keep users informed while your app loads data, waits on a task, or has nothing to show.

- [Communicating state](https://docs.stripe.com/stripe-apps/patterns/communicating-state.md): Choose between a toast and a banner to communicate the result of an action or a required change.
- [Empty state](https://docs.stripe.com/stripe-apps/patterns/empty-state.md): Explain why a view has no data and offer a next step.
- [Loading](https://docs.stripe.com/stripe-apps/patterns/loading.md): Show loading indicators that match the scope of what’s loading.
- [Progress stepping](https://docs.stripe.com/stripe-apps/patterns/progress-stepping.md): Guide users through multi-step tasks without losing their progress.
- [Waiting screens](https://docs.stripe.com/stripe-apps/patterns/waiting-screens.md): Set clear expectations while users wait to finish onboarding.
