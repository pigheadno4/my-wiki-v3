<!-- Source URL: https://docs.stripe.com/stripe-apps/design -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Design your app

Get started with design tools, guidelines, and philosophy.

Stripe Apps lets you build your own app on top of the Stripe platform. To give your app a user interface in the Stripe Dashboard, [build a UI extension](https://docs.stripe.com/stripe-apps/build-ui.md). Your app can appear in a drawer next to Stripe pages, on a full page of its own, or both. Use the guidelines on this page to choose where your app appears, which views to build, and how to design them.

## Choose where your app appears 

Each place your app can appear corresponds to a [viewport](https://docs.stripe.com/stripe-apps/reference/viewports.md). Choose based on what your users need to do:

- **App drawer**: Adds context and actions to the Stripe page a user is already on, such as a customer or payment details page. Use the drawer when your app supports an existing Stripe workflow.
- **Full page**: Gives your app its own Dashboard page, with room for tabs, overviews, and lists that open into detail views. Use a full page when your app has its own data and workflows that don’t belong to a single Stripe page.

Many apps use both. For example, a drawer view on a customer’s details page can show a summary of that customer. It can then link to the customer’s record in your full-page app using a [route descriptor](https://docs.stripe.com/stripe-apps/route-descriptors.md).

### App drawer
![](https://b.stripecdn.com/docs-statics-srv/assets/user-experience.f17e6a3c8a23fcc4cb78f414c6c2d066.png)

Users open your app in a drawer next to Stripe content

When users install an app that has drawer views, the app’s icon appears in the app dock. Clicking the icon opens a drawer that shows your app next to the current Stripe page. You choose which Dashboard pages your drawer views appear on.

#### All pages

A view for the `stripe.dashboard.drawer.default` viewport appears on every Dashboard page that doesn’t have a page-specific view from your app. Use it for features that don’t depend on the page the user is viewing.

#### Details pages

Details pages show a single Stripe object, such as a payment, invoice, subscription, customer, or product. On a details page, your app can access the current object using the [UI extensions SDK](https://docs.stripe.com/stripe-apps/reference/extensions-sdk-api.md). For security reasons, this requires permission. For more information, see [Permissions](https://docs.stripe.com/stripe-apps/reference/permissions.md).

Consider which Stripe objects best correspond to your product, and build a view for each of them.

#### List pages

List pages give an overview of activity on your account. For example, the [Customers page](https://dashboard.stripe.com/customers) lists all customers, and the [Payments page](https://dashboard.stripe.com/payments) lists all payments.

Not every app needs a view for list pages. Build one only if you have features that don’t relate to a specific object.

#### Home

The Dashboard home page gives users an overview of their business and routes them to core workflows. Consider building a view for the home page if you can show a relevant overview of the user’s business that relates to your product.

Not every app needs a view for the home page. Build one only if you have relevant overview information to show users when they arrive.

### Full page
![A full-page app in the Stripe Dashboard with a page header and tabs](https://b.stripecdn.com/docs-statics-srv/assets/full-page-app.bbdba7dd57ac8ff80531601b0acb43d9.png)

A full-page app has its own page in the Dashboard, which users open from the left navigation. The page has its own URL, and [routing](https://docs.stripe.com/stripe-apps/routing.md) maps paths under that URL to views in your app. Users can bookmark and share specific views, and use the browser’s back and forward buttons to move between them.

Build a full page when your app needs more room than a drawer provides. Full pages work well for overviews of activity, lists of records that open into detail views, and workflows that don’t depend on a single Stripe object. To get started, see [Full-page apps](https://docs.stripe.com/stripe-apps/patterns/full-page-apps.md).

## App anatomy

### App drawer anatomy
![](https://b.stripecdn.com/docs-statics-srv/assets/app-anatomy.c14d4c86a8882de27b023d62302faba6.png)

The parts of an app in the drawer

**App indicator** is the color bar and icon at the top of your app that helps users identify which app they’re in. It appears on the pages you’ve built a drawer view for.

**Header** shows your app name, the view name, an external link to your product, and a few top-level actions users can take in your app.

**Content** is the area of your app that you compose using UI components.

**App Marketplace entry point** lets users explore and install apps. When a user installs an app from the App Marketplace, the dock updates to show the new app’s icon.

**Active app icon** represents the app that’s currently open. If the user has other apps installed, their icons appear above or below it in the dock. To set your app icon, see the [app manifest reference](https://docs.stripe.com/stripe-apps/reference/app-manifest.md).

### Full-page anatomy

**Page header** shows your app’s name and icon from your app manifest, an optional primary action, and a link to your app’s settings. The [FullPageView](https://docs.stripe.com/stripe-apps/components/fullpageview.md) component renders the page header.

**Content** is the area below the page header. Most full-page apps organize content into tabs, following the layout of other Dashboard pages.

## Types of views

Views determine what users see as they interact with your app, similar to the pages of a website. Each place your app appears has a view component at the root that contains the rest of your UI:

- **App drawer**: [ContextView](https://docs.stripe.com/stripe-apps/design.md#contextview) is the default view. It can open a [FocusView](https://docs.stripe.com/stripe-apps/design.md#focusview) for longer tasks.
- **Full page**: [FullPageView](https://docs.stripe.com/stripe-apps/design.md#fullpageview) renders your app’s Dashboard page.
- **Settings**: [SettingsView](https://docs.stripe.com/stripe-apps/design.md#settingsview) renders your app’s settings page.

### ContextView 
![](https://b.stripecdn.com/docs-statics-srv/assets/views-contextview.be48c893f02a6e6be989ec659ddd29a7.png)

What ContextView looks like

Use a [ContextView](https://docs.stripe.com/stripe-apps/components/contextview.md) as the root of each drawer view. It’s the view users see when they open your app in the drawer, similar to the `index.html` of a website.

`ContextView` renders your app next to Stripe content, so users can see both side by side. This lets your app add contextual information and actions to the workflows users already have.

### FocusView 
![](https://b.stripecdn.com/docs-statics-srv/assets/views-focusview.3e3f40d737518fc2f2e083cc6395710c.png)

What FocusView looks like

A [FocusView](https://docs.stripe.com/stripe-apps/components/focusview.md) opens from a `ContextView` or a full-page app for deeper or longer tasks. It applies a backdrop that prevents users from interacting with the rest of the page, which keeps their attention on completing a task from start to finish.

Use `FocusView` when:

- Your user is filling out a form or completing a workflow that doesn’t need the context of the Stripe page and needs their full attention.
- You need a wider canvas to show a more complex view, for example, to preview an object from your product, such as a support ticket.
- Your user is creating or editing an item in a full-page app and needs to keep their place on the page.

### FullPageView 

A [FullPageView](https://docs.stripe.com/stripe-apps/components/fullpageview.md) is the root view of a full-page app. It renders the Dashboard page header and a content area for your app’s UI. Use [routing](https://docs.stripe.com/stripe-apps/routing.md) to map URLs to the pages of your app, and build each page with the layout components that native Dashboard pages use:

- **Overview**: Use [OverviewPage](https://docs.stripe.com/stripe-apps/components/overviewpage.md) to summarize activity with metrics, charts, and modules.
- **List**: Use [ListPage](https://docs.stripe.com/stripe-apps/components/listpage.md) to show records that users can sort and open. See [Build a list view](https://docs.stripe.com/stripe-apps/patterns/full-page-apps.md#build-a-list-view).
- **Detail**: Use [DetailPage](https://docs.stripe.com/stripe-apps/components/detailpage.md) to show a single record, with breadcrumbs that lead back to the list. A `DetailPage` is the root of its own route, so don’t wrap it in `FullPageView`.

### SettingsView 
![](https://b.stripecdn.com/docs-statics-srv/assets/views-settings.b878b0d4b8240d7f3f2cdb89d5fc7626.png)

What SettingsView looks like

A [SettingsView](https://docs.stripe.com/stripe-apps/components/settingsview.md) appears on your app’s settings page, where users configure your app. In a full-page app, users can open it from the page header. Learn how to [add an app settings page](https://docs.stripe.com/stripe-apps/app-settings.md).

> #### Choose which view to use
> 
> Default to `ContextView` when your app adds to a Stripe page the user’s already on. Open a `FocusView` when the user needs to complete a focused task from start to finish. Build a `FullPageView` when your app needs its own page for overviews, lists, and detail views.

## Components and patterns

Stripe Apps provides a range of [UI components](https://docs.stripe.com/stripe-apps/components.md) that match the look and feel of the Stripe Dashboard. Combine them to build your views, including page layout components such as `OverviewPage` and `DetailPage` for full-page apps.

[Patterns](https://docs.stripe.com/stripe-apps/patterns.md) are compositions of components that show how to use them effectively, such as [full-page apps](https://docs.stripe.com/stripe-apps/patterns/full-page-apps.md) and [empty states](https://docs.stripe.com/stripe-apps/patterns/empty-state.md). Building with recommended patterns keeps your app consistent with the rest of the Dashboard and speeds up the app review process.

## Brand expression and custom styling

### Custom styling

Custom styling of UI elements is intentionally limited. This maintains consistency with core Dashboard UI and ensures a high accessibility bar. In particular, we limit the colors you can use for each element because color contrast is an important aspect of accessible UI.

### Branding elements

In the app drawer, use the app indicator to make your app visually distinctive. The app indicator is a color bar and icon at the top of your app that helps users quickly identify which app they’re in. Unlike other UI elements, you can select any color for the app indicator.

Select your brand’s primary color and a simple icon or logo to match it. Specify the color and icon using the `brandColor` and `brandIcon` props of your app’s [ContextView](https://docs.stripe.com/stripe-apps/components/contextview.md) component.
![Five example apps with different color schemes and icons](https://b.stripecdn.com/docs-statics-srv/assets/branding.a28aed3191edfeb83ac39ca45f6638bc.png)

How your brand color and icon choices appear to users

In a full-page app, the page header shows the `name` and `icon` from your [app manifest](https://docs.stripe.com/stripe-apps/reference/app-manifest.md).

## See also

- [Full-page apps](https://docs.stripe.com/stripe-apps/patterns/full-page-apps.md)
- [Routing](https://docs.stripe.com/stripe-apps/routing.md)
- [Extension SDK API reference](https://docs.stripe.com/stripe-apps/reference/extensions-sdk-api.md)
- [Stripe Apps UI Components](https://docs.stripe.com/stripe-apps/components.md)
- [Build a UI](https://docs.stripe.com/stripe-apps/build-ui.md)
