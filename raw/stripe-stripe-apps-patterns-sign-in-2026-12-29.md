<!-- Source URL: https://docs.stripe.com/stripe-apps/patterns/sign-in -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Sign in template for Stripe Apps

Learn how to use the SignInView component with your app.

If your app requires users to sign in, the `SignInView` component is required to ensure users clearly understand that they’re connecting to Stripe.

## Before you begin

[Create an app](https://docs.stripe.com/stripe-apps/create-app.md).

## Suggested use

- To avoid compromising users’ passwords, never ask users to share their full set of credentials with Stripe.
- Keep content lightweight and focused. Avoid any links that might take users away from the onboarding flow. For example:
![](https://b.stripecdn.com/docs-statics-srv/assets/sign-in-01.fea0b34449e5808d68c542be4a4301dc.png)
![](https://b.stripecdn.com/docs-statics-srv/assets/sign-in-02.65d673b4703531cf35dd1847941c7eff.png)

- Provide users the option to sign into an existing account or sign up for a new account.
- Use call-to-action labels that are consistent with your own onboarding flow outside of Stripe. For example:
![](https://b.stripecdn.com/docs-statics-srv/assets/sign-in-03.b3bce56fcedbe430099ebe2155a86537.png)

## Example

To add the component to your app:

```jsx
import {SignInView} from '@stripe/ui-extension-sdk/ui';
```

The following sample shows a `SignInView` component:

```jsx
<SignInView
  description="Connect your SuperTodo account with Stripe."
  primaryAction={{label: 'Sign in', href: 'https://example.com'}}
  footerContent={
    <>
      Don't have an account? <Link href="https://example.com">Sign up</Link>
    </>
  }
  brandColor="#635bff"
  brandIcon={appIcon}
/>
```

## Sign in to a full-page app

In a [full-page app](https://docs.stripe.com/stripe-apps/patterns/full-page-apps.md), check the user’s sign in state in your full-page view before you render the [router](https://docs.stripe.com/stripe-apps/routing.md). Until the user signs in, render `SignInView` inside [FullPageView](https://docs.stripe.com/stripe-apps/components/fullpageview.md) instead of your routes, so every URL in your app requires sign in. Outside the drawer, `SignInView` doesn’t show the drawer header. It renders as a compact block with your description and actions.

```jsx
// src/views/FullPage.tsx
import {AppRouter, NavigationProvider} from '@stripe/ui-extension-sdk/navigation';
import {FullPageView, SignInView} from '@stripe/ui-extension-sdk/ui';
import {routes} from '../routes';

export default function FullPage(context) {
  // Set this variable based on your app's concept of sign in state
  const isUserSignedIn = ...;

  if (!isUserSignedIn) {
    return (
      <FullPageView>
        <SignInView
          description="Connect your SuperTodo account with Stripe."
          primaryAction={{label: 'Sign in', href: 'https://example.com'}}
        />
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
