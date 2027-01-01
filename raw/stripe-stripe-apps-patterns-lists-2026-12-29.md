<!-- Source URL: https://docs.stripe.com/stripe-apps/patterns/lists -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Lists for Stripe Apps

Choose the right component to display collections of items in your Stripe app.

Use lists to display collections of information. Choose a component based on where the list appears:

- [ListPage](https://docs.stripe.com/stripe-apps/components/listpage.md) for a page dedicated to a list.
- [DataTable](https://docs.stripe.com/stripe-apps/components/datatable.md) for a table within a larger layout.
- [List](https://docs.stripe.com/stripe-apps/components/list.md) for a compact list in a drawer.

## Before you begin

- [Create an app](https://docs.stripe.com/stripe-apps/create-app.md) or use an existing one.
- Review the [Stripe Apps UI components](https://docs.stripe.com/stripe-apps/components.md).

## Choose a list component

Match the component to the space available, the number of attributes per item and how users interact with each item. Start with the pairings in the following table and use the other component when your content calls for it.

| Component | Best for | Common view | Item interaction |
| --- | --- | --- | --- |
| `List` | Short, scannable collections with a few attributes per item | Drawer view ([ContextView](https://docs.stripe.com/stripe-apps/components/contextview.md)) | Use `onAction` to respond when a user presses a list item. |
| `ListPage` | A complete list screen with searching, filtering, sorting, and pagination | Root of a full-page view | Use `rowConfig.hrefKey` to link rows or `rowConfig.onPress` to handle row activation. |
| `DataTable` | Structured data with multiple columns, pagination, or batch selection | Full-page app ([FullPageView](https://docs.stripe.com/stripe-apps/components/fullpageview.md)) | Use `onRowClick` to respond when a user clicks a row. |

## Display lists in drawer views

Drawer views have limited width, so keep lists compact and focused on a few key attributes per item.

- To make list rows clickable, use a [List](https://docs.stripe.com/stripe-apps/components/list.md) component. A `List` can contain an icon and an image in certain treatments.
![Using the List component](https://b.stripecdn.com/docs-statics-srv/assets/listview.81a323e2c2191dc2551c503fa9d97cfa.png)

- For deeper control of the design, compose a custom list item. Rows in custom lists aren’t clickable. Add a link or button for the user to click.
![Custom list](https://b.stripecdn.com/docs-statics-srv/assets/custom-lists-01.3e7fec90ee2c9da310e6eb35cf5fea7f.png)
![Alternate custom list](https://b.stripecdn.com/docs-statics-srv/assets/custom-lists-02.c9ae81f00f993878c5008ab232bd9604.png)

## Display list views in full-page apps

Use [ListPage](https://docs.stripe.com/stripe-apps/components/listpage.md) when the entire view lets users browse a collection. `ListPage` provides its own page layout, so render it as the root component instead of nesting it inside `FullPageView`.

Follow [Build a list page](https://docs.stripe.com/stripe-apps/patterns/listpage.md) to connect your data, implement search, filtering, sorting, and pagination, and help users recover when no results match. To open an item’s details when a user selects its row, configure [row interactions](https://docs.stripe.com/stripe-apps/components/listpage.md#row-links).

Use `DataTable` when the table occupies only part of a page, such as a section in an overview or a tab in a custom layout. Use `List` for a compact collection with a few attributes per item.

To open an object’s details when a user selects a `DataTable` row, call `navigateToAppRoute` in the `onRowClick` handler. For code examples, see [Build a list view](https://docs.stripe.com/stripe-apps/patterns/full-page-apps.md#build-a-list-view) and [Build a detail view](https://docs.stripe.com/stripe-apps/patterns/full-page-apps.md#build-a-detail-view). To let users narrow the rows in a table, add [filter controls](https://docs.stripe.com/stripe-apps/patterns/filter-controls.md). To handle tables with no rows, follow the [empty state pattern](https://docs.stripe.com/stripe-apps/patterns/empty-state.md).

## See also

- [List component](https://docs.stripe.com/stripe-apps/components/list.md)
- [DataTable component](https://docs.stripe.com/stripe-apps/components/datatable.md)
- [Full-page apps](https://docs.stripe.com/stripe-apps/patterns/full-page-apps.md)
- [Filter controls](https://docs.stripe.com/stripe-apps/patterns/filter-controls.md)
