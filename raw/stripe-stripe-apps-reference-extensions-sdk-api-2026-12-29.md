<!-- Source URL: https://docs.stripe.com/stripe-apps/reference/extensions-sdk-api -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# UI Extension SDK API reference

An index of all fields, types, and descriptions for the UI Extension SDK API.

*UI extensions* (A set of APIs that allow you to inject user interface elements into the Stripe Dashboard using TypeScript and React) have access to [context props](https://docs.stripe.com/stripe-apps/reference/extensions-sdk-api.md#props) and [utility functions](https://docs.stripe.com/stripe-apps/reference/extensions-sdk-api.md#functions) that let them interact with an app’s users and the Stripe Dashboard ecosystem. This page documents these values and functions.

## Props 

Views are passed props that the extension can use for context on where the extension is being displayed. Your view can take some or all of these props as arguments, and they’re of type `ExtensionContextValue`.

```ts
import type {ExtensionContextValue} from '@stripe/ui-extension-sdk/context';

const ExampleApp = ({ userContext, environment, oauthContext, appContext}: ExtensionContextValue) => {
  ...
}
```

### User context

The `userContext` prop has data about the end user using your app, including these fields:

| Field | Type | Example | **Description** |
| --- | --- | --- | --- |
| name | string | Jenny Rosen | The app user’s name |
| account.country | string | UK | The app user’s country |
| account.id | string | acct_1032D82eZvKYlo2C | The app user’s account ID |
| account.name | string | Jenny’s Llama Emporium | The name of the Stripe account |
| account.org_id | string | org_1032D82eZvKYlo2C | The ID of the Stripe organization the app user belongs to |
| account.isSandbox | Boolean | true | Whether the Stripe account is a sandbox or not |
| roles | Array<[RoleDefinition](https://docs.stripe.com/stripe-apps/reference/extensions-sdk-api.md#roledefinition)\> |  | A list of the active user’s [user roles](https://docs.stripe.com/get-started/account/teams/roles.md). |
| locale | string | en-GB | The app user’s system language ID |

### RoleDefinition 

A role definition has these fields:

| Field name | Type | Example | **Description** |
| --- | --- | --- | --- |
| id | string | developer | A stable, machine-readable identifier for the user role. Unlike `name`, this value won’t change when role display names are updated and is safe to use for comparisons. |
| type | ‘builtIn’ \| ‘custom’ | builtIn | Specifies the role type. Custom roles are only available to [private apps](https://docs.stripe.com/stripe-apps/distribution-options.md#share-with-team-members). |
| name | string | Developer | Plain language name for the user role. Use `id` for programmatic comparisons because the `name` can change. |

### Environment 

Every view receives an `environment` prop that describes where and how the Dashboard renders it. The prop contains the following fields. For [drawer views](https://docs.stripe.com/stripe-apps/reference/extensions-sdk-api.md#environment-drawer), `viewportID` and `objectContext` come from the current Dashboard page. For [full-page and settings views](https://docs.stripe.com/stripe-apps/reference/extensions-sdk-api.md#environment-full-page), these fields have fixed values.

| Field | Type | Example | **Description** |
| --- | --- | --- | --- |
| mode | ‘live’ \| ‘test’ | live | The Stripe API mode the current page is in. |
| constants | Object | `{"API_BASE": "https://api.example.com/v1"}` | An object with arbitrary constant values passed from the *app manifest* (In a Stripe App, the app manifest is a stripe-app.json file in your app's root directory. It defines your app's ID, views, permissions, and other essential properties) that can be [overridden for local development using the CLI manifest flag](https://docs.stripe.com/stripe-apps/reference/app-manifest.md#extended-manifest). |
| queryParams | Object | `{"task": "onboardingStart", "source": "email"}` | Query parameters passed to your app through a [route descriptor](https://docs.stripe.com/stripe-apps/route-descriptors.md#passing-parameters-to-the-destination-view) or a [deep link](https://docs.stripe.com/stripe-apps/deep-links.md) URL. Stripe removes the `app_` prefix from each parameter name before adding it to `queryParams`. |

#### Drawer views 

A drawer view opens beside a Dashboard page and receives values from that page.

| Field | Type | Example | **Description** |
| --- | --- | --- | --- |
| `viewportID` | string | `stripe.dashboard.customer.detail` | The viewport ID for the current page if your app defines a view for it. Otherwise, the value is `stripe.dashboard.drawer.default`. |
| `objectContext.id` | string | `cus_NffrFeUfNV2Hib` | The ID of the Stripe object on the current details page. |
| `objectContext.object` | string | `customer` | The type of the Stripe object on the current details page. |

`objectContext` is `null` on list and overview pages and in the `stripe.dashboard.drawer.default` view. The [viewports reference](https://docs.stripe.com/stripe-apps/reference/viewports.md) lists the object type that each viewport receives.

#### Full-page and settings views 

Full-page and settings views aren’t tied to a Dashboard page, so `viewportID` and `objectContext` have fixed values.

| Field | Full-page view | Settings view |
| --- | --- | --- |
| `viewportID` | `stripe.dashboard.fullpage` | `settings` |
| `objectContext` | `null` | `null` |

The `environment` prop doesn’t include the URL path or search parameters for your full-page view. Use the [routing](https://docs.stripe.com/stripe-apps/routing.md) hooks instead: [useAppRoute](https://docs.stripe.com/stripe-apps/routing.md#read-the-current-route) to read the current route and [useSearchParam](https://docs.stripe.com/stripe-apps/routing.md#read-and-write-search-parameters) to read search parameters.

### OAuth context

The `oauthContext` prop contains information about the current [OAuth workflow](https://docs.stripe.com/stripe-apps/pkce-oauth-flow.md), if one is underway.

| Field | Type | Example | **Description** |
| --- | --- | --- | --- |
| error | string |  | OAuth error code |
| code | string |  | OAuth authorization code |
| state | string |  | OAuth state used by your app |
| verifier | string |  | OAuth code verifier |

### App context 

The `appContext` prop contains information about the user’s app install, and has the following fields:

| Field | Type | Example | **Description** |
| --- | --- | --- | --- |
| authorizedPermissions | Array<string> | `['event_read', 'charge_write']` | App’s current authorized permissions |
| authorizedCSP.connectSrc | Array<string> | `['http://o.ingest.sentry.io/api/']` | URLs of permitted third-party APIs. If the URL ends in a slash, all of its children are also permitted. |
| authorizedCSP.imageSrc | Array<string> | `['https://images.example.com/', 'https://images.example.org']` | URLs that the [Img](https://docs.stripe.com/stripe-apps/components/img.md) component can load images from. A URL that ends with a slash also permits all paths under it. |

## Utility functions 

The UI extension SDK provides these functions to help apps interact with the Stripe API, the Dashboard user, and Dashboard navigation.

- [clipboardWriteText](https://docs.stripe.com/stripe-apps/reference/extensions-sdk-api.md#clipboardWriteText)—Write text to the end user’s clipboard.
- [createHttpClient](https://docs.stripe.com/stripe-apps/reference/extensions-sdk-api.md#createHttpClient)-Get an authenticated Stripe API client.
- [createOAuthState](https://docs.stripe.com/stripe-apps/reference/extensions-sdk-api.md#createOAuthState)—Obtain values to use when you create an authorization link in an OAuth workflow.
- [fetchStripeSignature](https://docs.stripe.com/stripe-apps/reference/extensions-sdk-api.md#fetchStripeSignature)—Get a signature from Stripe’s servers.
- [getDashboardUserEmail](https://docs.stripe.com/stripe-apps/reference/extensions-sdk-api.md#getDashboardUserEmail)—Get the end user’s email address.
- [getUserAuthorizedPermissions](https://docs.stripe.com/stripe-apps/reference/extensions-sdk-api.md#getUserAuthorizedPermissions)—Get the intersection of the app’s authorized permissions and those of the current Dashboard user.
- [isPermissionAuthorized](https://docs.stripe.com/stripe-apps/reference/extensions-sdk-api.md#isPermissionAuthorized)—Indicate whether a permission is currently in an app’s authorized permissions.
- [isSourceInAuthorizedCSP](https://docs.stripe.com/stripe-apps/reference/extensions-sdk-api.md#isSourceInAuthorizedCSP)—Indicate whether a URL is currently in an app’s authorized content security policy.
- [navigateToDashboardRoute](https://docs.stripe.com/stripe-apps/reference/extensions-sdk-api.md#navigateToDashboardRoute)—Programmatically navigate to a different Dashboard route.
- [showToast](https://docs.stripe.com/stripe-apps/reference/extensions-sdk-api.md#showToast)—Show a toast message to the user.
- [useRefreshDashboardData](https://docs.stripe.com/stripe-apps/reference/extensions-sdk-api.md#useRefreshDashboardData)—Enable your view to update data in the Dashboard.
- [useStorage](https://docs.stripe.com/stripe-apps/reference/extensions-sdk-api.md#useStorage)—Share data across different viewports of a Stripe App.

### clipboardWriteText 

Write text to the app user’s clipboard. The user can then paste it as if they had copied it.

| Argument | Type | Example | **Description** |
| --- | --- | --- | --- |
| text | string | Hello, world! | Text to copy |

To use this function, first import it from the SDK:

```ts
import {clipboardWriteText} from '@stripe/ui-extension-sdk/utils';
```

For example, provide a button that copies `Hello, world!` to the clipboard when pressed. In a real app, you could use this to copy an address, invoice number, or other important detail.

```ts
import {useCallback} from 'react';
import {Button} from '@stripe/ui-extension-sdk/ui';
import {clipboardWriteText} from '@stripe/ui-extension-sdk/utils';

const App = () => {
  const writeToClipboard = useCallback(async () => {
    try {
      await clipboardWriteText('Hello, world!');
      // Writing to the clipboard succeeded
    } catch (e) {
      // Writing to the clipboard failed
    }
  }, []);
  return (
    <Button
      onPress={writeToClipboard}
    >
      Copy to clipboard
    </Button>
  );
};
```

### createHttpClient 

Obtain an authenticated Stripe API client for the installed user’s account. You must use the `STRIPE_API_KEY` provided by the SDK to give your client the permissions defined in the [app manifest](https://docs.stripe.com/stripe-apps/reference/app-manifest.md).

To use this function, first import it from the SDK and then provide its values to the Stripe constructor from [stripe-node](https://github.com/stripe/stripe-node).

```ts
import {createHttpClient, STRIPE_API_KEY} from '@stripe/ui-extension-sdk/http_client';
import Stripe from 'stripe';

const stripe = new Stripe(
  STRIPE_API_KEY,
  {
    httpClient: createHttpClient(),
    apiVersion: '2022-11-15'
  }
);
```

For an example in context, see [Build a UI](https://docs.stripe.com/stripe-apps/build-ui.md#code-sample-update-customer-name).

### createOAuthState 

Obtain `state` and `challenge` values to use when you [create an authorization link](https://docs.stripe.com/stripe-apps/pkce-oauth-flow.md#create-authorization-link) in an OAuth workflow.

To use this function, first import it from the SDK.

```ts
import {createOAuthState} from '@stripe/ui-extension-sdk/utils';
```

For an example in context, see [Add authorization workflows](https://docs.stripe.com/stripe-apps/pkce-oauth-flow.md).

### fetchStripeSignature 

Get a signature from Stripe’s servers. Your UI extension can use this signature to send signed requests to your app’s back end.

To use this function, first import it from the SDK.

```ts
import {fetchStripeSignature} from '@stripe/ui-extension-sdk/utils';
```

> In preview mode, the `fetchStripeSignature` function errors until you complete your first app upload. See [server-side logic](https://docs.stripe.com/stripe-apps/build-backend.md#authenticate-ui-to-backend) for setup steps.

For more details and an example in context, see [server-side logic](https://docs.stripe.com/stripe-apps/build-backend.md) docs.

### getDashboardUserEmail 

Get the app user’s email address.

To use this function, first import it from the SDK.

```ts
import {getDashboardUserEmail} from '@stripe/ui-extension-sdk/utils';
```

You must also include the `user_email_read` permission in your [app manifest](https://docs.stripe.com/stripe-apps/reference/app-manifest.md). Add it using a CLI command or edit the app manifest file directly.

#### CLI command

```bash
stripe apps grant permission user_email_read "EXPLANATION" # An explanation of why these permissions are needed. Users see this when deciding whether to approve the permissions.
```

For example, access the app user’s email in a view by getting it using the `getDashboardUserEmail` function and storing it in a React state variable.

```ts
import {useEffect, useState} from 'react';
import {getDashboardUserEmail} from '@stripe/ui-extension-sdk/utils';

export const useDashboardUserEmail = () => {
  const [email, setEmail] = useState<string | null>(null);

  const fetchEmail = async () => {
    try {
      const {email} = await getDashboardUserEmail();
      setEmail(email);
    } catch(e) {
      console.error(e);
    }
  };

  useEffect(() => {
    fetchEmail();
  }, []);

  return email;
};

const App = () => {
  const dashboardUserEmail = useDashboardUserEmail();
  ...
};
```

### getUserAuthorizedPermissions 

Gets the intersection of the app’s authorized permissions and those of the current Dashboard user.

For instance, if the app’s current [authorized permissions](https://docs.stripe.com/stripe-apps/reference/extensions-sdk-api.md#appContext) are `event_read` and `charge_write`, but the current Dashboard user has a `view_only` role (that is, no edit permissions), calling the function returns the array `['event_read']`.

To use this function, first import it from the SDK.

```ts
import {getUserAuthorizedPermissions} from '@stripe/ui-extension-sdk/utils';
```

### isPermissionAuthorized 

Indicate if a permission is in the app’s authorized permissions. Throws an error if the permission isn’t on the app manifest.

| Argument | Type | Example | **Description** |
| --- | --- | --- | --- |
| permission | string | charge_read | Permission to check |

To use this function, first import it from the SDK.

```ts
import {isPermissionAuthorized} from '@stripe/ui-extension-sdk/utils';
```

#### Gating functionality by permission

This function can gate app functionality by user authorized permissions.

For instance, on the customer details page, only update customer details if the app user has authorized the `customer_write` permission.

```ts
import {isPermissionAuthorized} from '@stripe/ui-extension-sdk/utils';

const App = () => {

  const updateCustomer = useCallback(async () => {

    const customerWriteEnabled = await isPermissionAuthorized('customer_write');
    if (customerWriteEnabled){
      await updateCurrentCustomer()
    }
    ...
  })
}

```

### isSourceInAuthorizedCSP 

Indicate if a URL is in the app’s authorized connect sources or image sources.

| Argument | Type | Example | **Description** |
| --- | --- | --- | --- |
| source | string | https://images.example.org/ | URL to check |

To use this function, first import it from the SDK.

```ts
import {isSourceInAuthorizedCSP} from '@stripe/ui-extension-sdk/utils';
```

### navigateToDashboardRoute 

Programmatically navigate from a Stripe App to a different Dashboard route. This is useful for navigating the user to a related Dashboard page in response to an in-app action.

> `navigateToDashboardRoute` is only available in SDK version 9.2.0 and later.

| Argument | Type | Example | **Description** |
| --- | --- | --- | --- |
| descriptor | [RouteDescriptor](https://docs.stripe.com/stripe-apps/route-descriptors.md) | `{name: 'customers'}` | A descriptor object specifying the target Dashboard route. |

To use this function, first import it from the SDK:

```ts
import {navigateToDashboardRoute} from '@stripe/ui-extension-sdk/navigation';
```

For example, navigate to a specific customer’s details page when a button is pressed:

```tsx
import {useCallback} from 'react';
import {Button} from '@stripe/ui-extension-sdk/ui';
import {navigateToDashboardRoute} from '@stripe/ui-extension-sdk/navigation';

const App = ({customerId}: {customerId: string}) => {
  const goToCustomer = useCallback(() => {
    navigateToDashboardRoute({
      name: 'customerDetails',
      params: {customerId},
    });
  }, [customerId]);

  return (
    <Button onPress={goToCustomer}>
      View customer
    </Button>
  );
};
```

You can also navigate to your app’s own full-page view by using the `fullPage` route descriptor:

```ts
import {useCallback} from 'react';
import {Button} from '@stripe/ui-extension-sdk/ui';
import {navigateToDashboardRoute} from '@stripe/ui-extension-sdk/navigation';

const App = ({appId}: {appId: string}) => {
  const goToFullPage = useCallback(() => {
    navigateToDashboardRoute({
      name: 'fullPage',
      params: {appId, tabId: 'overview'},
    });
  }, [appId]);

  return (
    <Button onPress={goToFullPage}>
      Open full-page view
    </Button>
  );
};
```

### showToast 

Render a toast at the bottom of your view to inform the user about the status of an action. For example, a toast can show a user whether an API call succeeded or failed.

```ts
import {showToast} from '@stripe/ui-extension-sdk/utils';

const App = () => {
  const handleClick = () => {
    fetch(...)
      .then((response) => {
        showToast("Invoice updated", {type: "success"})
        return response.json()
      })
      .catch(() => {
        showToast("Invoice could not be updated", {type: "caution"})
      })
  }

  // Use the `handleClick`...
}
```

The `showToast()` function takes two arguments, a `message` and `options`. The function is defined as follows:

```ts
type ToastType = "success" | "caution" | "pending" | undefined;
type ToastOptions = { type?: ToastType; action?: string; onAction: () => void; }
const showToast: (message: string, options?: ToastOptions) => Promise<{
    update: (updateMessage: string, updateOptions?: ToastOptions) => void;
    dismiss: () => void;
}>;
```

Toast messages can’t exceed 30 characters in length or be empty. If a message is too long or empty, the console logs an error.

Unless they’re of type `pending`, toasts dismiss automatically.

| Is Pending | Has Action | Timeout |
| --- | --- | --- |
| `false` | `false` | 4s |
| `false` | `true` | 6s |
| `true` | `false` | None |
| `true` | `true` | None |

```ts
import {showToast} from '@stripe/ui-extension-sdk/utils';

const App = () => {
  const handleClick = async () => {
    const { dismiss, update } = await showToast("Refreshing data", {
      type: "pending",
    });
    try {
      await refreshData();
      dismiss();
    } catch (error) {
      update("Data could not be refreshed", { type: "caution" });
    }
  }

  // Use the `handleClick`...
}
```

Toasts can also prompt the user to take an action. Clicking the action button automatically dismisses the toast.

```ts
import {showToast} from '@stripe/ui-extension-sdk/utils';

const App = () => {
  const handleClick = async () => {
    let timeout;
    const { dismiss } = await showToast('Message "sent"', {
      action: "Undo",
      onAction: () => {
        clearTimeout(timeout);
        showToast('Message "unsent"');
      },
    });
    timeout = setTimeout(() => {
      sendMessage();
      dismiss();
    }, 3000);
  }

  // Use the `handleClick`...
}
```

### useRefreshDashboardData 

Enable your view to update data in the Dashboard. This function returns another callback function. Store that callback, and call it when Stripe data changes. When you call it, the Dashboard updates to reflect the new values.

To use this function, first import it from the SDK.

```ts
import {useRefreshDashboardData} from '@stripe/ui-extension-sdk/utils';
```

For instance, on a customer details page, get the callback function that refreshes Dashboard data, and then call it after updating the current customer.

```ts
import {useCallback} from 'react';
import {useRefreshDashboardData} from '@stripe/ui-extension-sdk/utils';

const App = () => {
  const refreshDashboardData = useRefreshDashboardData();

  const updateCustomer = useCallback(async () => {
    try {
      await updateCurrentCustomer();
      await refreshDashboardData();
    } catch (error) {}
  }, [refreshDashboardData]);
}
```

### useStorage 

> The `useStorage` React hook is only available in SDK version 9.x.

You can use the `useStorage` React hook for reading and writing shared data across different viewports of a Stripe App.

This hook synchronizes state between all active instances (viewports) of your Stripe App within the same browser. When the value updates in one instance, all other instances in the same browser reflect the change automatically. This is session-based storage that exists only while the app runs.

This hook can help you:

- Coordinate state between multiple viewports of your app.
- Avoid redundant API calls by caching fetched data and sharing it across viewports.

The hook has the following limitations:

- Values are limited to strings, so use `JSON.stringify` or `JSON.parse` for complex objects.
- Storage isn’t persistent between app sessions.
- Storage changes don’t synchronize between different browsers or devices.

The following example shows how two independently rendered instances of the same app can synchronize the value of a variable across different viewports. Try opening this app in multiple tabs to see how cross-window synchronization works.

## See also

- [How UI extensions work](https://docs.stripe.com/stripe-apps/how-ui-extensions-work.md)
- [Viewports reference](https://docs.stripe.com/stripe-apps/reference/viewports.md)
- [Using Roles in UI Extensions](https://docs.stripe.com/stripe-apps/using-roles-in-ui-extensions.md)
