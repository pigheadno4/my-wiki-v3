<!-- Source URL: https://developer.paypal.com/platforms/embedded-integration/manage-merchant-services/build-action-widgets.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Build action widgets for embedded integration
description: Load, initialize, and render the SDK to show widgets that prompt
  merchants to complete account tasks.
---

# Build action widgets for embedded integration (/platforms/embedded-integration/manage-merchant-services/build-action-widgets)



Embed PayPal's action widgets in your platform with the Partner SDK so merchants can stay on top of important tasks.

## 1. Load Partner SDK [#1-load-partner-sdk]

The Partner SDK provides the tools to render action widgets on your webpage.

* For the live environment: `https://www.paypalobjects.com/sdk/v1/js/servicing.js`
* For the sandbox environment: `https://www.paypalobjects.com/sdk/v1/js/sandbox.servicing.js`

```javascript lineNumbers
<script src="https://www.paypalobjects.com/sdk/v1/js/servicing.js"></script>
<!-- or for sandbox -->
<script src="https://www.paypalobjects.com/sdk/v1/js/sandbox.servicing.js"></script>
```

**Result:** The script introduces the `window.PayPal.ACTION_WIDGETS` element for initializing and rendering the servicing experience.

### Before you deploy [#before-you-deploy]

Follow these guidelines when you load the SDK:

* Review the SDK security [best practices](/sdk/js/v5/best-practices) and update your implementation to match.
* Use sandbox URLs only in development and testing environments.
* Switch to live URLs when you deploy to the live environment.

## 2. Initialize Partner SDK [#2-initialize-partner-sdk]

Use the `window.PayPal.ACTION_WIDGETS.initialize()` method to create an instance of the Partner SDK and include the following parameters:

* `payerId`: The merchant's spoke account payer ID.
* `style`: An optional object that customizes the experience.
* `targetElementId`: The ID of the block-level container element where PayPal renders the experience.
* `partnerId`: Your partner identifier.

**Response:** The method creates an initialized servicing instance that is ready to render action widgets on your platform.

```html lineNumbers
window.PayPal.ACTION_WIDGETS.initialize({
  targetElementId: 'money-container',
  payerId: '6A4E4T8774XD5456767',
  style: {
    color: {
      primary: { main: 'red' },
      secondary: { main: 'green' },
    },
  },
  partnerId: 'BigC'
});
```

## 3. Render Partner SDK [#3-render-partner-sdk]

After you initialize the Partner SDK, render the servicing experience in your container.

* Define a block-level container element in your HTML where you want to render the widgets.
* Render the SDK in the logged-in customer experience of your platform.

**Result:** The SDK renders the action widgets for your merchants.

> **Note:** **Note**: Make sure the target element is a [block-level](https://developer.mozilla.org/en-US/docs/Glossary/Block-level_content) element and is visible in your platform's authenticated experience.

## Use action widgets [#use-action-widgets]

After you initialize the Partner SDK, the SDK prompts merchants to log in with their PayPal Business account credentials. Merchants complete the login in a pop-up window.

> **Note:** **Note:** Logging into PayPal.com is a temporary solution.

When merchants select an action button on a widget, the platform redirects them to the corresponding flow. For example, when merchants select **View Hold**, the embedded experience opens an overlay page with details about the hold.

### Sample action widgets [#sample-action-widgets]

The following examples show how different action widgets help merchants manage their accounts.

#### Complete your profile [#complete-your-profile]

If a merchant has not finished onboarding, the platform shows an action widget that prompts the merchant to complete their profile to start accepting payments. When merchants select **Complete your profile**, the integration redirects them to the onboarding flow at the point where they left off.

#### Manage Disputes [#manage-disputes]

The platform shows a disputes widget when merchants have pending disputes on their accounts. When merchants select **Manage Disputes**, the platform takes them to the disputes experience on the partner website.

#### View Hold [#view-hold]

When a hold on the merchant's account requires action to release money, the platform shows a **View Hold** action widget. This widget helps merchants identify and resolve issues that affect their accounts.
