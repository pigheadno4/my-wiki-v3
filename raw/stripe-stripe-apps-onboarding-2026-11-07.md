<!-- Source URL: https://docs.stripe.com/stripe-apps/onboarding -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Onboarding

Guide your users through your app's sign in and initial setup flows.

Onboarding is the process your users go through to get your app set up after installation. It’s their first interaction with your app, and it needs to be intuitive and polished, with minimal friction before they can start using your app.

The required onboarding steps are different for every app, but we provide tools and best practices to help you.

## Design patterns 

View our [onboarding design patterns](https://docs.stripe.com/stripe-apps/patterns.md#onboarding) for common scenarios including activation, sign in, redirection, and so on.

## Display your onboarding view 

When a user installs your app and goes to view it in the Dashboard, it’s important that the onboarding flow is the first thing they encounter. Create your onboarding using the [OnboardingView](https://docs.stripe.com/stripe-apps/components/onboardingview.md) and [SignInView](https://docs.stripe.com/stripe-apps/components/signinview.md) components, if you need a sign-in flow.

In each view where users can open your app, check whether the user completed onboarding when the view first loads. If they haven’t, display a button that launches your onboarding:

- **Page-specific views**: Add the check to each of your [page-specific views](https://docs.stripe.com/stripe-apps/reference/viewports.md#page-specific-availability).
- **Dashboard default view**: Add the check to your [Dashboard default view](https://docs.stripe.com/stripe-apps/reference/viewports.md#dashboard-wide-availability). If you don’t have one, create a default view that presents the appropriate flow to the user when they open your app. If you don’t need a default view for purposes other than onboarding, you can return `null` if the user already completed onboarding. The Dashboard then displays the Stripe Dashboard default drawer that guides users to a page-specific view.
- **Full-page view**: If your app has a [full-page view](https://docs.stripe.com/stripe-apps/patterns/full-page-apps.md), add the check to its landing route, such as your overview tab. Launch onboarding with the `onboarding` [route descriptor](https://docs.stripe.com/stripe-apps/route-descriptors.md), which opens your onboarding view in a modal over the full-page view. A full-page view has no default drawer fallback, so always render content instead of returning `null`. If you don’t set a [post-install action](https://docs.stripe.com/stripe-apps/post-install-actions.md), the Dashboard sends users to your full-page view after installation, so they might never open your Dashboard default view.

## Rely on Stripe authentication for zero-touch user onboarding 

If you’re building an app that stores data in an external back end but doesn’t need its own concept of user accounts, you can rely on Stripe’s authentication to offer zero-touch onboarding. Using this method, your app doesn’t require any onboarding and is usable immediately after installation.

Start by setting up your back end to [authenticate requests from your app’s UI](https://docs.stripe.com/stripe-apps/build-backend.md#authenticate-ui-to-backend). With that in place, you can store information in your database with an added column for the user ID or account ID provided by Stripe. Users are already signed into the Stripe Dashboard when they use your app, so there’s no need for additional authentication.

## See also

- [OnboardingView](https://docs.stripe.com/stripe-apps/components/onboardingview.md)
- [SignInView](https://docs.stripe.com/stripe-apps/components/signinview.md)
- [Add an app settings page](https://docs.stripe.com/stripe-apps/app-settings.md)
- [Full-page apps](https://docs.stripe.com/stripe-apps/patterns/full-page-apps.md)
