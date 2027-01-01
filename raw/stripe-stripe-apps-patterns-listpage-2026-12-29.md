<!-- Source URL: https://docs.stripe.com/stripe-apps/patterns/listpage -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Build a list page

Let users search, filter, sort, and browse records with ListPage in a full-page Stripe app.

`ListPage` provides a full-page layout for browsing a collection of records: a title, controls, and a table. You define the columns and supply the data. Your app applies search, filters, sorting, and pagination before passing the results to the component.

This guide builds a **Customers** page as an example. Users can search by name or email, filter by status, sort by name, and browse three customers per page. Adapt the columns, filters, and query to the records your app displays.

## Before you begin

Before you build a list page, make sure your app meets these requirements:

- [Create an app](https://docs.stripe.com/stripe-apps/create-app.md) or use an existing one.
- Install the latest version of `@stripe/ui-extension-sdk`.
- Review the [ListPage](https://docs.stripe.com/stripe-apps/components/listpage.md) component reference for the full API.

## Build Customers list page

### Define your viewport

Add a `stripe.dashboard.fullpage` [viewport](https://docs.stripe.com/stripe-apps/how-ui-extensions-work.md#views-and-viewports) to your app manifest.

```json
{
  "ui_extension": {
    "views": [
      {
        "viewport": "stripe.dashboard.fullpage",
        "component": "CustomersPage"
      }
    ]
  }
}
```

`CustomersPage` must render `ListPage` as its root element. The runtime enforces this requirement and displays an error if you violate it.

### Define the data and columns

Inside `CustomersPage`, define the sample customers and the columns to display, then pass them to `ListPage`. You add the controls and pagination in the following steps.

The example uses a local dataset. Each item needs a unique `id`, and each column’s `key` identifies the property to display. For supported item values and column options, see [columns and data](https://docs.stripe.com/stripe-apps/components/listpage.md#columns-and-data).

The `Status` column uses a status cell. Its `statusMap` displays `Active` with a positive style and `Archived` with a neutral style. For other cell types, see [cell formatting](https://docs.stripe.com/stripe-apps/components/listpage.md#format-cells).

```tsx
import React, {useState} from 'react';
import {ListPage} from '@stripe/ui-extension-sdk/ui';
import type {
  ListPageColumn,
  ListPageItem,
} from '@stripe/ui-extension-sdk/ui';

export function CustomersPage() {
  interface Customer extends ListPageItem {
    name: string;
    email: string;
    status: 'Active' | 'Archived';
  }

  const customers: Customer[] = [
    {id: 'cus_1', name: 'Ava Lee', email: 'ava@example.com', status: 'Active'},
    {id: 'cus_2', name: 'Noah Kim', email: 'noah@example.com', status: 'Active'},
    {id: 'cus_3', name: 'Mia Patel', email: 'mia@example.com', status: 'Archived'},
    {id: 'cus_4', name: 'Liam Chen', email: 'liam@example.com', status: 'Active'},
  ];

  const columns: ListPageColumn[] = [
    {key: 'name', label: 'Name'},
    {key: 'email', label: 'Email'},
    {
      key: 'status',
      label: 'Status',
      cell: {
        type: 'status',
        statusMap: {Active: 'positive', Archived: 'neutral'},
      },
    },
  ];

  return (
    <ListPage
      title="Customers"
      columns={columns}
      data={{items: customers}}
    />
  );
}
```

Users can also change column visibility and order through [table settings](https://docs.stripe.com/stripe-apps/components/listpage.md#table-settings).

### Query and paginate the results

Your app supplies the results to `ListPage`. This example queries a local dataset, but you can replace the local query with an API call that fetches the current page’s results.

Set `data.loading` to `true` while fetching rows and back to `false` when the results are available. See [loading options](https://docs.stripe.com/stripe-apps/components/listpage.md#columns-and-data).

Define a `queryCustomers` function that returns the requested page and the total number of customers:

```tsx
interface CustomerQuery {
  currentPage: number;
  pageSize: number;
}

function queryCustomers({currentPage, pageSize}: CustomerQuery) {
  const offset = (currentPage - 1) * pageSize;
  return {
    items: customers.slice(offset, offset + pageSize),
    totalItems: customers.length,
  };
}
```

Track the current page and call `queryCustomers`. This example shows three customers per page and starts on page 1.

```tsx
const [currentPage, setCurrentPage] = useState(1);
const pageSize = 3;

const {items, totalItems} = queryCustomers({currentPage, pageSize});
```

Replace `data={{items: customers}}` with the current page’s results and add [pagination with a total count](https://docs.stripe.com/stripe-apps/components/listpage.md#paginate-with-a-total-count):

```tsx
data={{items}}
pagination={{
  pageSize,
  currentPage,
  totalItems,
  onPageChange: setCurrentPage,
}}
```

`items` contains only the current page. `totalItems` counts all customers before pagination. `ListPage` uses that count for its page controls and result summary. Your app must select the rows for the current page before passing them to `ListPage`.

For API responses that include a total count, pass that count as `totalItems`. For cursor-based responses, pass `hasMore` instead and track the cursors needed to fetch each page. See [cursor pagination](https://docs.stripe.com/stripe-apps/components/listpage.md#paginate-with-a-cursor).

### Connect search, filters, and sorting

Extend the query to search names and emails, filter by status, and sort by name. Then connect the controls to the query state so users can change the displayed results.

Add `ListPageFilter` and `ListPageSortState` to the type import:

```tsx
import type {
  ListPageColumn,
  ListPageFilter,
  ListPageItem,
  ListPageSortState,
} from '@stripe/ui-extension-sdk/ui';
```

Inside `CustomersPage`, define the control state before the `queryCustomers` call:

```tsx
const [search, setSearch] = useState('');
const [filters, setFilters] = useState<ListPageFilter[]>([
  {
    column: 'status',
    type: 'select',
    label: 'Status',
    options: {Active: 'Active', Archived: 'Archived'},
    value: undefined,
  },
]);
const [sort, setSort] = useState<ListPageSortState>();
```

The status filter starts without a selected value, so both statuses match.

Replace `CustomerQuery` and `queryCustomers` with the following definitions. The query applies search, filters, and sorting before selecting the page. If you use an API call, pass the criteria supported by your API in the request.

```tsx
interface CustomerQuery {
  search: string;
  filters: ListPageFilter[];
  sort: ListPageSortState | undefined;
  currentPage: number;
  pageSize: number;
}

function queryCustomers({
  search,
  filters,
  sort,
  currentPage,
  pageSize,
}: CustomerQuery) {
  const query = search.trim().toLowerCase();
  const status = filters.find((filter) => filter.column === 'status')?.value;

  const matching = customers.filter((customer) => {
    const matchesSearch = [customer.name, customer.email].some((value) =>
      value.toLowerCase().includes(query),
    );
    const matchesStatus = status === undefined || customer.status === status;
    return matchesSearch && matchesStatus;
  });

  if (sort?.key === 'name') {
    matching.sort((a, b) => {
      const order = a.name.localeCompare(b.name);
      return sort.direction === 'asc' ? order : -order;
    });
  }

  const offset = (currentPage - 1) * pageSize;
  return {
    items: matching.slice(offset, offset + pageSize),
    totalItems: matching.length,
  };
}
```

Update the `queryCustomers` call to pass the control state:

```tsx
const {items, totalItems} = queryCustomers({
  search,
  filters,
  sort,
  currentPage,
  pageSize,
});
```

`totalItems` now counts only the customers that match the search and filter, before pagination.

Add `sortable: true` to the `Name` column.

```tsx
{key: 'name', label: 'Name', sortable: true}
```

`sortable: true` enables the column’s sort controls. The query applies the selected direction to the data.

Add the following props to `ListPage`:

```tsx
search={{
  state: search,
  onChange: setSearch,
  placeholder: 'Search customers by name or email',
}}
filters={{state: filters, onChange: setFilters}}
sort={{state: sort, onChange: setSort}}
```

For other filter types and control options, see [search, sort, and filters](https://docs.stripe.com/stripe-apps/components/listpage.md#search-sort-and-filters).

When users change search, filters, or sorting through the controls, `ListPage` returns to page 1 if necessary. If your code changes these values directly, reset the page in the same action.

### Handle empty results

Use `states.empty` to explain why no items appear and give users a way to recover. Add an action that clears the search and selected filter values and returns to page 1. For supported messages and action types, see [empty-state options](https://docs.stripe.com/stripe-apps/components/listpage.md#empty-state).

```tsx
states={{
  empty: {
    message: 'No customers match your search or filters.',
    action: {
      label: 'Clear search and filters',
      onPress: () => {
        setSearch('');
        setFilters((current) =>
          current.map((filter) => ({...filter, value: undefined})),
        );
        setCurrentPage(1);
      },
    },
  },
}}
```

Clearing the criteria preserves the selected sort and the available filters. Use a different message and recovery action when the dataset itself is empty. For guidance on writing these messages, see the [empty state pattern](https://docs.stripe.com/stripe-apps/patterns/empty-state.md).

### Complete customers page

The complete source example combines the controls, query, pagination, and empty-state recovery in one component.

## Next steps

- To open an item’s details, configure [row interactions](https://docs.stripe.com/stripe-apps/components/listpage.md#row-links) and [app routing](https://docs.stripe.com/stripe-apps/routing.md).

- This example stores list criteria and current page in the local React state. To restore them when users return from a details page, persist that state, for example with the [search parameter hooks](https://docs.stripe.com/stripe-apps/routing.md#read-and-write-search-parameters).

- To add header actions, row menus, or batch actions for selected items, see [ListPage actions](https://docs.stripe.com/stripe-apps/components/listpage.md#actions).

## See also

- [Full-page apps](https://docs.stripe.com/stripe-apps/patterns/full-page-apps.md)
- [ListPage API reference](https://docs.stripe.com/stripe-apps/components/listpage.md)
- [Routing and navigation](https://docs.stripe.com/stripe-apps/routing.md)
