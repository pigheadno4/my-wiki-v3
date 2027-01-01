<!-- Source URL: https://docs.stripe.com/workbench/overview -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# How Workbench works

Use Workbench to debug, manage, and grow your Stripe integration.

> Workbench replaces the existing [Developers Dashboard](https://docs.stripe.com/development/dashboard.md), and we enable Workbench by default for all new Stripe accounts. Configure the setting from the [Developers](https://dashboard.stripe.com/settings/developers/preferences) settings in the Dashboard.

See the [related set of guides](https://docs.stripe.com/workbench/guides.md) for using Workbench to solve common developer problems.

Workbench provides developer tools to help you debug, manage, and grow your Stripe integration from your browser, anywhere in the Dashboard. For example, using Workbench you can:

- Review a summary of recent integration errors.
- Inspect API objects, request logs, events, and webhook deliveries.
- Create and manage your event destination configuration.
- Run API requests using the built-in command line environment, or build them with the API Explorer.

**Share your ideas:** improve Workbench by clicking **Share feedback** at the top of the tool with feature requests, bug reports, and feedback.

## Get started 

To use Workbench, you [need a Stripe account](https://dashboard.stripe.com/register).

Only users with the **Administrator** or **Developer** role have full access to all Workbench tools.

1. Sign in to the [Dashboard](https://dashboard.stripe.com). From the **Developers** menu, click [Workbench](https://dashboard.stripe.com/workbench).

2. You can drag the top handle of the Workbench pane to resize it, or you can click the maximize icon (↔ Maximize ) to leave or enter full-screen mode.

3. Click the minimize icon ( Minimize ) to collapse Workbench to a taskbar at the bottom of the page, or the expand icon (:chevronUp: Expand ) to reopen the pane. The taskbar lets you quickly inspect API objects and includes a notification tray that alerts you to critical API errors and event activity.

4. To hide the Workbench taskbar, click the collapse icon (❌ Collapse Workbench) to minimize the taskbar to an icon on the right of the Dashboard. Hover over the icon to display the notification tray. Click the icon to reopen the full Workbench pane.



Workbench includes multiple tools in each tab. Learn more about the functionality of each tab and how to use it below.

> To open or minimize Workbench from anywhere in the Dashboard, press the tilde key (**\~**) on your keyboard.

### Use Workbench tools

While using Workbench, keep these tools in mind:

- Click **Copy link** to generate a shareable URL of the current Workbench view.
- Click **Send feedback** to share ideas or questions with the core development team.

## Overview of your Stripe integration 

See an overview of your account’s API activity in the [Overview](https://dashboard.stripe.com/workbench/overview) tab.

- The **API keys** widget displays a list of standard and restricted keys on your account. Click **Manage** to create or update your API keys.

- The **API versions** widget displays a breakdown of the API versions specified by recent API requests to your account. To [upgrade the default API version](https://docs.stripe.com/upgrades.md) of your Stripe account, go to **Settings** > **Developers** > [**Preferences**](https://dashboard.stripe.com/settings/developers/preferences) in the Dashboard.

- The **API requests** and **Webhooks** graphs visualize recent API activity on your account. Choose a time period from the dropdown to update the graphs for that interval.

- **Recent errors** summarizes the most recent errors on your Stripe account.
![](https://b.stripecdn.com/docs-statics-srv/assets/workbench-overview.82e64e4151ee0da510e97050956b1a96.png)

The Overview tab shows a quick snapshot of your account’s API activity

## View recent errors 

The [Errors](https://dashboard.stripe.com/workbench/errors) tab summarizes recent errors for your Stripe account. You can learn more about how to resolve each type of API error, and review recent API request logs for each error. Choose a time period from the dropdown to see errors from that interval.
![](https://b.stripecdn.com/docs-statics-srv/assets/workbench-errors.f9bc5a18ecacc6f161ebc9cd2a8d9f0a.png)

The Errors tab summarizes recent API errors and highlights related request logs

The left-hand pane shows error types and the number of individual errors per type. Select an error group to learn more about the error’s details and impact on your integration.

- The number of **Occurrences** shows how frequently this error has occurred in the specified time period.

- The **Path** specifies the API endpoint used for requests resulting in this error.

- The **Source** specifies the user agent used for requests resulting in this error.

- The **Logs** section summarizes requests logs for the specified API errors. Clicking on one reveals more details in the **Requests** tab, which provides a complete and detailed view of relevant request logs. If you’re viewing logs for an [organization](https://docs.stripe.com/get-started/account/orgs.md), this section identifies the account in the organization that each error applies to.

## Use the Inspector to learn about API objects 

Use the [Inspector](https://dashboard.stripe.com/workbench/inspector) to explore a JSON view of API objects on your Stripe account. To inspect an object, you can:

- Enter an object ID from the **Inspector** tab.
- Visit a Dashboard page for any object (for example, a `Payment`, `Customer`, or `Subscription`) and click the **Inspector** icon (:explorer: Inspect object'), or open the **Inspector** tab in Workbench.
![](https://b.stripecdn.com/docs-statics-srv/assets/workbench-inspector.132a139ddb20906e606a39d4eaf51af5.png)

The Inspector shows a JSON view of the API object, and any related API objects, request logs and events

When inspecting an API object, the Inspector provides several details:

- The left-hand pane shows a **Data map** with a hierarchy of related API objects.
- The **Overview** tab provides a JSON view of the object.
- The **Logs** tab shows request logs related to the object.
- The **Events** tab summarizes recently generated events related to the object.

When in a [sandbox](https://docs.stripe.com/sandboxes.md), the **Edit in API Explorer** button prefills the API object into the API Explorer on the **Shell** tab. From there, you can update API properties to modify the object. If the **Auto-inspect** toggle is on, the Inspector automatically updates to show currently-visible objects as you browse the Dashboard.

## View API request logs 

The [Logs](https://dashboard.stripe.com/workbench/logs) tab includes a list of recent API requests and responses for your Stripe account. Workbench highlights recent errors with suggestions on how to resolve them. You can filter API requests by:

- Date of the request
- HTTP status (for example, `200`)
- HTTP method (for example, `POST` or `DELETE`)
- API endpoint (for example, `/v1/checkout/sessions`)
- IP address that created the request
- Source (direct API requests or Dashboard)
- Account that the request applied to, which might be the connected account of a Connect platform or an account within an organization.
- API version (for example, `2020-08-27`)
- Error code (for example, `resource_missing`)
- Error type (for example, `invalid_request_error`)
- Error parameter (for example, `line_items[*][price]`)

Workbench doesn’t automatically refresh this tab in real-time as your account receives new API requests. Click **Refresh logs** to fetch the latest request logs from your Stripe account.

To find out who changed an object, such as who voided an invoice or created a refund, open the object in the [Inspector](https://docs.stripe.com/workbench/overview.md#inspector), go to its **Logs** tab, and select the request that made the change. If a team member made the change in the Dashboard, the request details show `Dashboard` as the `Source`, and the `User` field identifies that team member. For most requests that your integration makes, the details show the `API key` that made the request, but not the person or system that used it. To find out which system made the change, check which of your systems use that API key.
![](https://b.stripecdn.com/docs-statics-srv/assets/workbench-logs.eca1ad610d58aa7493eff9d064a659d9.png)

The Logs tool presents a timeline of API activity, with filters for time endpoint, response code, and other properties

## View MCP tool call logs 

In Workbench, open [MCP tool calls](https://dashboard.stripe.com/workbench/logs/mcp) on the **Logs** tab to review calls made to Stripe’s MCP server. Select a call to inspect its status, arguments, and response. You can also filter calls by date, status, tool, or MCP client.

## View account health alerts and insights

The [Health](https://docs.stripe.com/workbench/health.md) tab in Workbench offers a consolidated view of critical and non-critical alerts affecting your Stripe payment processing. It features a 30-day history and actionable insights, allowing you to improve your API integration health proactively.

## Review recent events on your Stripe account 

The [Events](https://dashboard.stripe.com/workbench/events) tab includes a list of recent events on your Stripe account. Click **Refresh events** to fetch the latest events from your Stripe account. You can filter events by:

- Date of the event
- Delivery status (delivered or failed)
- Event type (for example, `customer.subscription.created`); you can also use wildcards (for example, `customer.*`)
- API resource (for example, `cus_123`)
![](https://b.stripecdn.com/docs-statics-srv/assets/workbench-events.45cfc616e1e6b03ac93673581b47b8ba.png)

The Events tab shows recent activity on your Stripe account. Stripe can deliver events to event destinations.

Click an event in the list on the left to review the event’s details, payload, and attempted deliveries on the right:

- Filter the delivery attempts for a specific event by choosing the **Succeeded** or **Failed** tab.
- From the overflow menu (⋯), click **View webhook endpoint** to see which event destination this event was sent to.
- Click **Resend** on a delivery attempt to resend that event to the event destination.

Learn more about [managing event destinations](https://docs.stripe.com/workbench/event-destinations.md) with Workbench.

## Manage event destinations 

You can create a new [event destination](https://docs.stripe.com/events/set-up-events.md) for Stripe to deliver events to in the [Webhooks](https://dashboard.stripe.com/workbench/webhooks) tab.

- URL endpoints using webhooks
- Cloud destinations like Amazon EventBridge and Azure Event Grid
- Your local machine using the [Stripe CLI](https://docs.stripe.com/cli.md)

### Create a new destination 

1. Click **Add destination** to configure a new webhook endpoint or cloud destination that Stripe sends events to.
2. Choose whether the destination receives events for your account or for connected accounts within your platform.
3. Select the API version that Stripe uses to generate events.
4. Choose which event types to listen for.
5. Click **Continue**.
6. Select the destination type and click **Continue**.
7. Provide the necessary destination metadata (for example, an HTTPS URL where your server hosts the webhook endpoint).
8. Click **Create destination**.

On the left, Workbench lists any configured event destinations. The **Overview** summarizes the activity on that configured endpoint, and **Event deliveries** provides a complete list of attempts by Stripe to deliver events to that endpoint. Click **Retry now** next to any delivery attempt so Stripe can redeliver the event to that endpoint.
![](https://b.stripecdn.com/docs-statics-srv/assets/main.a385ccd665e5fbafa035600ecee9021a.png)

Set up a new webhook endpoint or route events to your local development machine

## Run API commands using Shell and Explorer 

[Shell](https://dashboard.stripe.com/workbench/shell) provides a command line interface to manage your Stripe resources within Workbench, similar to the [Stripe CLI](https://docs.stripe.com/cli.md). See [Shell and API Explorer](https://docs.stripe.com/workbench/shell.md) for the full list of available commands.

> Shell is read-only in live mode. Switch to a [sandbox](https://docs.stripe.com/sandboxes.md) to run API requests that create, modify, or delete API objects.

When using Workbench, a minimal Shell is always available in the pane, or you can use the **Shell** tab to launch a full-screen session. From the **Shell** tab, click **New pane** to split the pane into multiple shell sessions.

Click **API Explorer** to reveal the interactive command builder on the right. Choose the API resource and HTTP method to show the required and optional parameters for that request. The **Headers** tab allows setting some HTTP headers, such as the [Stripe-Account header](https://docs.stripe.com/connect/authentication.md#stripe-account-header) which allows making API requests to a connected account. Click **Run** to execute the API request.

Filling in parameters in the API Explorer automatically constructs the corresponding Shell command. Select a programming language, then click **Print SDK request** to see the corresponding SDK code for the API request.
![](https://b.stripecdn.com/docs-statics-srv/assets/workbench-shell.bda499755fff63eadcbcc0c90c7a70f1.png)

Shell and the API Explorer help you experiment with Stripe’s API from Workbench

## Keyboard shortcuts 

You can open or minimize [Workbench](https://docs.stripe.com/workbench.md) from anywhere in the Dashboard with the **\~** keyboard shortcut.

## Keyboard shortcuts for Shell 

[Shell](https://docs.stripe.com/workbench/shell.md) uses a set of keyboard shortcuts similar to other command line environments, such as [Bash](https://en.wikipedia.org/wiki/Bash_\(Unix_shell\)).

| Operation | Keyboard shortcut |
| --- | --- |
| Command line completion provides suggestions after typing `stripe` and pressing spacebar | - **Tab** to see the next suggestion - **Shift**+**Tab** to see previous suggestions |
| Navigate through command prompt history to select a recent command | - **Up arrow** and **Down arrow** keys to cycle through recent commands - **Enter** to run the selected command |
| Move the cursor position by one character | - **Left arrow** key or **Control**+**B** to move left - **Right arrow** key or **Control**+**F** to move right |
| Move the cursor position to the beginning of the command prompt | - **Control**+**Left arrow** key (Windows or Linux) - **Command**+**Left arrow** key (macOS) |
| Move the cursor position to the end of the command prompt | - **Control**+**Right arrow** key (Windows or Linux) - **Command**+**Right arrow** key (macOS) |
| Delete one word at a time in the command prompt | **Control**+**W** |
| Delete one character after (and starting from) the cursor | **Control**+**D** |
| Delete one character before the cursor | **Backspace** |
| Remove all characters starting from the cursor to the end of the command prompt | **Control**+**K** |
| Clear the command prompt | **Control**+**U** |
| Open a new terminal pane (or click **New pane**) | - **Alt**+**Shift**+**D** (Windows or Linux) - **Command**+**D** (macOS) |
| Clear the terminal pane (or type “clear”) | - **Control**+**L** (Windows or Linux) - **Command**+**K** (macOS) |

## See also

- [Use cases](https://docs.stripe.com/workbench/guides.md)
- [Manage event destinations](https://docs.stripe.com/workbench/event-destinations.md)
- [Shell and API Explorer](https://docs.stripe.com/workbench/shell.md)
