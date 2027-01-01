<!-- Source URL: https://developer.paypal.com/log-in/designer-guide.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Button design guide
description: Customize the Log in with PayPal button to match your site or app
  design. Use the Identity API for consistent design or create your own custom
  button.
---

# Button design guide (/log-in/designer-guide)



The branded **Log in with PayPal** buttons use the [Identity API](/limited-release/log-in-with-paypal/integrate) and offer built-in properties that ensure a consistent design experience. However, you may want to create your own custom **Log in with PayPal** buttons to better fit the design of your website or app.

The following are PayPal's branded **Log in with PayPal** buttons:

![Button,options](https://www.paypalobjects.com/ppdevdocs/img/docs/log-in-with-paypal/connect-with-paypal-buttons.png)

When creating custom **Log in with PayPal** buttons, abide by the following design guidelines:

1. [Recommended labels](#recommended-labels)

2. [Font](#font)

3. [Color and contrast](#color-and-contrast)

4. [Size and shape](#size-and-shape)

5. [PayPal icon monogram](#paypal-icon-monogram)

6. [Do's and Don'ts](#dos-and-donts)

7. [In context messaging](#in-context-messaging)

## Recommended labels [#recommended-labels]

When you use Log in with PayPal to enable account creation and log in, use either the label `Log in with PayPal` or `Continue with PayPal`. We recommend these labels because they most accurately reflect the purpose of the button. Depending on the context of your website, `Log in` or `Continue` might also be good choices.

## Font [#font]

You can choose the font, font weight, and kerning that fits the style of your website or app. Easy legibility is always important. The smallest size we recommend is 13 pt and Sans-serif typography.

## Color and contrast [#color-and-contrast]

We recommend button background colors of gray `#EEEEEE` and the PayPal accessible blue `#0070BA`.

![Color,and,Contrast](https://www.paypalobjects.com/ppdevdocs/img/docs/log-in-with-paypal/connect-with-paypal-color-and-contrast.png)

To ensure good contrast and legibility, use white font color on dark backgrounds and black font color on light backgrounds. If you decide to use other colors that are more appropriate for your website or app, always choose a combination of colors that fit within accessibility parameters.

For best results always put the button over white or light backgrounds.

## Size and shape [#size-and-shape]

Depending on the devices and context of the user action, always use an appropriate size for your button. For example, for mobile apps, always use the button close to the thumb position and be sure it's big enough to be tapped. Keep in mind that larger buttons tend to lead to higher conversion rates.

![Size,and,Shape](https://www.paypalobjects.com/ppdevdocs/img/docs/log-in-with-paypal/connect-with-paypal-size-and-shape.png)

These are the minimum sizes you can use for padding and margins. If needed, you can scale the size upwards, but you should always try to balance the proportion of all of the elements.

You can use any button shape that works for your app or site, but we recommend the pill-shaped button because its strong association with PayPal will lead to faster recognition by users. A rectangle-shaped button is also available.

## PayPal icon monogram [#paypal-icon-monogram]

Use the correct PayPal icon from [PayPal Logo and Marks](https://www.paypal.com/webapps/mpp/logos-buttons). The PayPal icon is available in various sizes for button scaling, but the proportions and typography style must stay consistent with the ones described on the original button.

Use the version of the PayPal icon that matches the color on your button. If you're using a colored button, use the white version. If you're using a white button, use the colored version of the PayPal icon.

Don't use any other icon, an outdated version, or a custom variation. Doing so could give the impression that your app is outdated or untrustworthy.

### Do's and Don'ts [#dos-and-donts]

| Do                                                                                                                                                                                                                                                                                                            | Don't                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| You can increase the size of the margins (left and right) to adjust for your implementation.<br /><br />![do-adjust-margins](https://www.paypalobjects.com/ppdevdocs/img/docs/log-in-with-paypal/do-adjust-margins.png)                                                                                       | Don't reduce the minimum size of the padding.<br /><br />![dont-reduce-padding](https://www.paypalobjects.com/ppdevdocs/img/docs/log-in-with-paypal/dont-reduce-padding.png)<br /><br />Don't change the aspect ratio of the elements.<br /><br />![dont-change-aspect-ratio](https://www.paypalobjects.com/ppdevdocs/img/docs/log-in-with-paypal/dont-change-aspect-ratio.png)<br /><br />Don't change the alignment and the position of the elements within the button.<br /><br />![dont-change-alignment](https://www.paypalobjects.com/ppdevdocs/img/docs/log-in-with-paypal/dont-change-alignment.png)<br /><br />Don't stretch any of the elements on the button. Elements must always maintain their proportions.<br /><br />![dont-stretch](https://www.paypalobjects.com/ppdevdocs/img/docs/log-in-with-paypal/dont-stretch.png) |
| Although we don't recommend changing the color of the button, you can do that if it results in a more accessible button for your site.<br /><br />![do-change-color](https://www.paypalobjects.com/ppdevdocs/img/docs/log-in-with-paypal/do-change-color.png)                                                 | Don't change the background color on the colored version of the button.<br /><br />![dont-change-background-color](https://www.paypalobjects.com/ppdevdocs/img/docs/log-in-with-paypal/dont-change-background-color.png)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| Although we don't recommend changing the shape, you can customize it to one that makes sense with your site as long as you always maintain the minimum sizes for paddings and margins.<br /><br />![do-change-shape](https://www.paypalobjects.com/ppdevdocs/img/docs/log-in-with-paypal/do-change-shape.png) |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |

## In context messaging [#in-context-messaging]

Including messaging next to your button can add more context and clarity about what's going to happen next and the actions that the button triggers.

Reassure your users that your app doesn't actually see or do any money transactions on their behalf and that it doesn't share anything private without their consent or being notified.

### Examples of in context messages [#examples-of-in-context-messages]

`We don't share your money transaction history.`

`We'll never transact anything without your permission.`

### Examples of benefits statements [#examples-of-benefits-statements]

`Log in with PayPal pre-fills your shipping address and preferred payment method while offering all the security of PayPal.`

### Example with images [#example-with-images]

![Context,message](https://www.paypalobjects.com/ppdevdocs/img/docs/log-in-with-paypal/in-context-message.png)
