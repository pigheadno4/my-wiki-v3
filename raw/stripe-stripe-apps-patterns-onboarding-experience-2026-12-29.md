<!-- Source URL: https://docs.stripe.com/stripe-apps/patterns/onboarding-experience -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Onboarding for Stripe Apps

Learn how to build an onboarding flow for your Stripe app users.

An onboarding flow helps users complete your app’s required setup, such as connecting their account or configuring their settings. Users can onboard inside your app’s drawer view, in the settings page or full-page app, or from a link outside the Dashboard.

## Before you begin

[Create an app](https://docs.stripe.com/stripe-apps/create-app.md).

## Best practices

The ideal onboarding flow is:

- **Effortless**: Users should finish setup quickly without losing focus on their immediate task. Ask only for the information your app needs.
- **Customizable**: Onboarding should scale to what each user needs. Skip steps that don’t apply to them.
- **Relevant**: Users should complete the most important tasks first.

## Design the onboarding flow

Let users start using your app with as little setup as possible. Keep the onboarding flow brief, and include the authorization step that connects your users’ Stripe accounts to your product.

If users must complete setup tasks before using the app, use the [OnboardingView](https://docs.stripe.com/stripe-apps/components/onboardingview.md) component in the `onboarding` [viewport](https://docs.stripe.com/stripe-apps/reference/viewports.md). The view opens as a modal over the current Dashboard page and lists the required setup tasks. For each step, show users a primary action to continue to the next step, such as “Continue.”

> You can’t use the OnboardingView component for new feature guidance, promotional offers, or to display large documents unrelated to onboarding.

### Launch the onboarding flow

Open the onboarding flow from wherever users need to start setup:

- **After installation**: Set the [post-install action](https://docs.stripe.com/stripe-apps/post-install-actions.md#link-to-onboarding) to `onboarding` so the flow opens when users install your app.
- **From inside your app**: Use the `onboarding` [route descriptor](https://docs.stripe.com/stripe-apps/route-descriptors.md) to open the flow from your drawer view, settings page, or full-page app. The modal opens over the page the user is on.
- **From outside the Dashboard**: Create a [deep link](https://docs.stripe.com/stripe-apps/deep-links.md) with the `modal` target to open the flow from an email, your website, or another external source.

To customize onboarding, pass context to [environment.queryParams](https://docs.stripe.com/stripe-apps/reference/extensions-sdk-api.md#environment). Use `envParams` in a route descriptor, or add `app_`-prefixed query parameters to a deep link. For example, `task: 'rewardsConfig'` lets users resume onboarding at a specific step, and `?app_source=email` tracks how users arrived at your onboarding flow.

```jsx
import {Button} from '@stripe/ui-extension-sdk/ui';

<Button href={{name: 'onboarding', envParams: {task: 'rewardsConfig'}}}>
  Finish setup
</Button>
```

## Onboard users in a full-page app

Users open a [full-page app](https://docs.stripe.com/stripe-apps/patterns/full-page-apps.md) from **Apps** in the left navigation of the Dashboard. They can open it at any time, including after they skip the post-install action, so your full-page view must handle users who haven’t finished setup.

If your entire app requires setup, check the user’s setup state in your full-page view before you render the [router](https://docs.stripe.com/stripe-apps/routing.md). Until setup is complete, render a prompt inside [FullPageView](https://docs.stripe.com/stripe-apps/components/fullpageview.md) that opens the onboarding flow, instead of your routes. This means every URL in your app leads users to setup first.

```jsx
// src/views/FullPage.tsx
import {AppRouter, NavigationProvider} from '@stripe/ui-extension-sdk/navigation';
import {Box, Button, FullPageView, Inline} from '@stripe/ui-extension-sdk/ui';
import {routes} from '../routes';

export default function FullPage(context) {
  // Set this variable based on your app's setup state
  const isSetupComplete = ...;

  if (!isSetupComplete) {
    return (
      <FullPageView>
        <Box css={{stack: 'y', gap: 'medium', alignX: 'center', padding: 'xlarge'}}>
          <Inline css={{font: 'heading'}}>Finish setting up SuperTodo</Inline>
          <Inline css={{color: 'secondary'}}>
            Connect your SuperTodo account to start syncing tasks with Stripe.
          </Inline>
          <Button type="primary" href={{name: 'onboarding'}}>
            Start setup
          </Button>
        </Box>
      </FullPageView>
    );
  }

  return (
    <NavigationProvider routes={routes}>
      <AppRouter context={context} />
    </NavigationProvider>
  );
}
```

If only some features require setup, let users explore the rest of your app. Prompt users to finish setup on your overview tab, and use [empty states](https://docs.stripe.com/stripe-apps/patterns/empty-state.md) in sections that can’t show data until setup is complete.

When users complete onboarding, the modal closes and returns them to the page they started from, so users who start setup in your full-page app stay there. To send users to your full-page app after they finish onboarding from the post-install action, set `redirectOnComplete` to `fullpage` on the [OnboardingView](https://docs.stripe.com/stripe-apps/components/onboardingview.md) component.

If users must also sign in to your product, see [Sign in to a full-page app](https://docs.stripe.com/stripe-apps/patterns/sign-in.md#sign-in-to-a-full-page-app).

## Sign-in flow

Detect whether the user already has an account for your product and let them sign in instead of creating a new one. Keep the sign-in flow to the fewest steps possible, as shown in the following example.
![Sign-in flow. Signed-in users allow access and return to Stripe. Users who aren't signed in either sign in or sign up and create an account, then allow access and return to Stripe.](https://b.stripecdn.com/docs-statics-srv/assets/activation-flow-01.03627e4cf7c6d6f62583c6814248114e.png)

If users must sign in as part of setup, use the [SignInView](https://docs.stripe.com/stripe-apps/components/signinview.md) component as a step during onboarding.

If users sign in on an external site, collect their credentials on that site, not in the Stripe Dashboard, to avoid exposing passwords. After users sign in, redirect them back to the Stripe Dashboard.
