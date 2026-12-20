<!-- Source URL: https://docs.stripe.com/stripe-apps/components -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# UI components

Use the Stripe components library to build your user interface.

If your app needs a front end, use this reference documentation to compose a UI. The Stripe library of prebuilt components has customizable properties to help you build apps aligned with Stripe best practices. Use components to structure layouts and create graphical or interactive interfaces in your apps.

## Views

Every [view you add](https://docs.stripe.com/stripe-apps/build-ui.md) needs a view component. These determine which view of your app the user sees at different moments, similar to different HTML pages of a website.

The most common view is `ContextView`. When a user begins a workflow or task in your app, switch their view to `FocusView` to hide the background details. To design your app settings page, use `SettingsView`. To design a sign in screen, use `SignInView`. To build a [full-page app](https://docs.stripe.com/stripe-apps/patterns/full-page-apps.md), use `FullPageView`.

Some views are root components. `ContextView`, `FullPageView`, `SettingsView`, and `SignInView` are view roots—the foundational components that contain all other UI elements—whereas `FocusView` is a child component of `ContextView`.

| Component | Description |
| --- | --- |
| [ContextView](https://docs.stripe.com/stripe-apps/components/contextview.md) | ContextView allows apps to render next to Stripe content in a drawer so users can look at them side by side and share context. |
| [FullPageView](https://docs.stripe.com/stripe-apps/components/fullpageview.md) | Use FullPageView to render your app in a full-page viewport. |
| [OnboardingView](https://docs.stripe.com/stripe-apps/components/onboardingview.md) | Use OnboardingView to guide users through an onboarding flow in your app. |
| [SettingsView](https://docs.stripe.com/stripe-apps/components/settingsview.md) | Use SettingsView to let users to change details about how the app works with their account. |
| [SignInView](https://docs.stripe.com/stripe-apps/components/signinview.md) | Use SignInView to display a sign in screen to users. |

## Layout

Use layout components to create the structure of your pages and elements.

| Component | Description |
| --- | --- |
| [Box](https://docs.stripe.com/stripe-apps/components/box.md) | Use boxes to wrap other components and add custom styles and layouts. |
| [DetailPage](https://docs.stripe.com/stripe-apps/components/detailpage.md) | Use DetailPage to implement detail-style layouts in your app. |
| [Divider](https://docs.stripe.com/stripe-apps/components/divider.md) | Render a simple horizontal rule with the divider component. |
| [OverviewPage](https://docs.stripe.com/stripe-apps/components/overviewpage.md) | Use OverviewPage to implement overview-style layouts in your app. |

## Navigation

Use navigation components to help users wayfind and interact with your app.

| Component | Description |
| --- | --- |
| [Button](https://docs.stripe.com/stripe-apps/components/button.md) | Buttons allow users to take actions in Stripe products, and you can use them to direct users’ attention or warn them of outcomes. |
| [ButtonGroup](https://docs.stripe.com/stripe-apps/components/buttongroup.md) | Use ButtonGroup to handle the layout for multiple buttons and collapse them into an overflow menu when space is limited. |
| [Link](https://docs.stripe.com/stripe-apps/components/link.md) | Links are used for navigating users from one page to another, and for actions that need more subtlety than a button provides. |
| [Menu](https://docs.stripe.com/stripe-apps/components/menu.md) | A menu presents a group of actions that a user can choose from, often related to a particular object or context. |
| [Tabs](https://docs.stripe.com/stripe-apps/components/tabs.md) | Use tabs to display sections of content. |

## Content 

Use content components to organize and place information within your app.

| Component | Description |
| --- | --- |
| [Accordion](https://docs.stripe.com/stripe-apps/components/accordion.md) | Use accordions to split long or complex content into collapsible chunks. |
| [Badge](https://docs.stripe.com/stripe-apps/components/badge.md) | Use badges to indicate states that an item or object might move through or change to. |
| [Banner](https://docs.stripe.com/stripe-apps/components/banner.md) | Use the Banner to show a variety of alerts or messages you want to make explicit to the user. |
| [Chip](https://docs.stripe.com/stripe-apps/components/chip.md) | Use chips to display and allow users to manipulate values. |
| [Code](https://docs.stripe.com/stripe-apps/components/code.md) | Use Code to display code snippets, terminal output, keyboard input, and other technical content. |
| [DataTable](https://docs.stripe.com/stripe-apps/components/datatable.md) | Use DataTable to display tabular data with sorting, filtering, and pagination. |
| [FocusView](https://docs.stripe.com/stripe-apps/components/focusview.md) | Use FocusView to open a dedicated space for the end user to complete a specific task. |
| [Icon](https://docs.stripe.com/stripe-apps/components/icon.md) | Display an icon graphic in a compatible format. |
| [Img](https://docs.stripe.com/stripe-apps/components/img.md) | Display images with the Img UI component. |
| [Inline](https://docs.stripe.com/stripe-apps/components/inline.md) | Use the inline component to style inline content such as text. |
| [List](https://docs.stripe.com/stripe-apps/components/list.md) | Display a list of information in a variety of preconfigured formats. |
| [PropertyList](https://docs.stripe.com/stripe-apps/components/propertylist.md) | Use PropertyList to display data as key-value pairs. |
| [Spinner](https://docs.stripe.com/stripe-apps/components/spinner.md) | Use the Spinner component to indicate something is loading. |
| [Table](https://docs.stripe.com/stripe-apps/components/table.md) | Display rows and columns of data. |
| [TaskList](https://docs.stripe.com/stripe-apps/components/tasklist.md) | Use TaskList to help users track progress through a list of tasks. |
| [Toast](https://docs.stripe.com/stripe-apps/components/toast.md) | Inform users of temporary status. |
| [Tooltip](https://docs.stripe.com/stripe-apps/components/tooltip.md) | Use Tooltips to provide additional contextual information about a particular element or subject. |

## Forms

Use form components to compose input fields and controls that require user input. For example, use them to create checklists or to enable users to select settings.

| Component | Description |
| --- | --- |
| [Checkbox](https://docs.stripe.com/stripe-apps/components/checkbox.md) | Use checkboxes to indicate or control Boolean values. |
| [CurrencyField](https://docs.stripe.com/stripe-apps/components/currencyfield.md) | Use CurrencyField for handling payment amounts. |
| [DateField](https://docs.stripe.com/stripe-apps/components/datefield.md) | Use DateField to create a date input field. |
| [DateRangePicker](https://docs.stripe.com/stripe-apps/components/daterangepicker.md) | Use DateRangePicker to collect a date range from users. |
| [FormFieldGroup](https://docs.stripe.com/stripe-apps/components/formfieldgroup.md) | Group form fields with the FormFieldGroup component. |
| [Radio](https://docs.stripe.com/stripe-apps/components/radio.md) | Use Radios to make a selection from a mutually exclusive set of options. |
| [SearchField](https://docs.stripe.com/stripe-apps/components/searchfield.md) | Use SearchField to let users search and filter content in your app. |
| [Select](https://docs.stripe.com/stripe-apps/components/select.md) | Use Select to pick from a set of options in a dropdown. |
| [Switch](https://docs.stripe.com/stripe-apps/components/switch.md) | Similar to Checkboxes, you can use Switches to indicate or control Boolean values. |
| [TextArea](https://docs.stripe.com/stripe-apps/components/textarea.md) | Use TextArea to create an input field for multiple lines of text. |
| [TextField](https://docs.stripe.com/stripe-apps/components/textfield.md) | Use TextField to create a text input field. |

## Charts

Use chart components to map data points visually. For example, use a chart in your app to help users track payments data or compare progress over time.

| Component | Description |
| --- | --- |
| [BarChart](https://docs.stripe.com/stripe-apps/components/barchart.md) | A bar chart visualizes data as a series of data points using bars. |
| [LineChart](https://docs.stripe.com/stripe-apps/components/linechart.md) | A line chart visualizes data as a series of data points connected into a line. |
| [Sparkline](https://docs.stripe.com/stripe-apps/components/sparkline.md) | A type of line chart to display data succinctly as a simple line. |
| [MeterChart](https://docs.stripe.com/stripe-apps/components/meterchart.md) | A meter chart displays a whole divided into segments, each representing a proportion of the total. |

## See also

- [Design patterns to follow](https://docs.stripe.com/stripe-apps/patterns.md)
- [Style your app](https://docs.stripe.com/stripe-apps/style.md)
- [UI testing](https://docs.stripe.com/stripe-apps/ui-testing.md)
