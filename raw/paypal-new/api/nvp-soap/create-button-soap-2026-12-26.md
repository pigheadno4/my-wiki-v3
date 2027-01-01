<!-- Source URL: https://developer.paypal.com/api/nvp-soap/create-button-soap.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: BMCreateButton API operation (SOAP)
badges:
  - type: neutral
    text: API
---

# BMCreateButton API operation (SOAP) (/api/nvp-soap/create-button-soap)



> **Note:** **Important:** NVP/SOAP is a legacy integration method. We accept new integrations and support existing integrations, but there are newer solutions. If you're starting an integration, [we recommend our latest solutions](/).

Creates a PayPal Payments Standard button.

> **Note:** **Important:**
>
> The Button Manager API is deprecated. For new integrations, see the associated topic.
>
> | Button                                          | See                                                                               |
> | ----------------------------------------------- | --------------------------------------------------------------------------------- |
> | **Buy Now**<br />                               | [PayPal Checkout Overview](/checkout)<br />                                       |
> | **Add to Cart**<br />                           | [Solution Providers](https://www.paypal.com/webapps/mpp/solution-providers)<br /> |
> | **Donate**<br />                                | [Create a Donate button](/api/nvp-soap/paypal-payments-pro)<br />                 |
> | **Automatic Billing**<br /> **Subscribe**<br /> | [Subscriptions Overview](/subscriptions/about)<br />                              |

You can create either a button that is hosted on PayPal or a non-hosted button.

## BMCreateButton request [#bmcreatebutton-request]

The request parameters specify the characteristics of your button, which include associated menu items related to the button. You can specify up to five menu items, each of which can include up to 10 possible selections.

![BM,CreateButton,request,Message,Diagram](https://www.paypalobjects.com/webstatic/en_US/developer/docs/api/BMCreateButtonRequest.gif)

![OptionsDetailsType,Diagram](https://www.paypalobjects.com/webstatic/en_US/developer/docs/api/OptionDetailsType.gif)

![OptionSelectionDetailsType,Diagram](https://www.paypalobjects.com/webstatic/en_US/developer/docs/api/OptionSelectionDetailsType.gif)

## BMCreateButton request parameters [#bmcreatebutton-request-parameters]

| Field<br />           | Description<br />                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `ButtonCode`<br />    | `ebl:ButtonCodeType`<br /&#x3E; &#x2A;(Optional)* The kind of button code to create. Value is:<br /> <br /> `HOSTED`. A secure button that is stored on PayPal. The default for all buttons except the **View Cart**, **Unsubscribe**, and **Pay Now** buttons.<br />`ENCRYPTED`. An encrypted button, not stored on PayPal. The default for **View Cart** button.<br />`CLEARTEXT`. An unencrypted button, not stored on PayPal. The default for **Unsubscribe** button.<br />`TOKEN`. A secure button, not stored on PayPal, used only to initiate the Hosted Solution checkout flow. The default for **Pay Now** button. Since version 65.1.                                                                                                                                                                     |
| `ButtonType`<br />    | `ebl:ButtonTypeType`<br /&#x3E; &#x2A;(Required)* The kind of button you want to create. Value is:<br /> <br /> `BUYNOW`. **Buy Now** button.<br />`CART`. **Add to Cart** button.<br />`SUBSCRIBE`. **Subscribe** button.<br />`DONATE`. **Donate** button.<br />`UNSUBSCRIBE`. **Unsubscribe** button.<br />`VIEWCART`. **View Cart** button.<br />`AUTOBILLING`. **Automatic Billing** button. Since version 63.0.<br />`PAYMENT`. *Pay Now* button. Since version 65.1.<br /> > **Note:** &#x2A;*Notes:** Do not specify `BUYNOW` if `BUTTONCODE=TOKEN`; specify `PAYMENT` instead. Do not specify `PAYMENT` if `BUTTONCODE=HOSTED`.`BMCreateButton` does not create a button to upload the contents of a third-party shopping cart. To upload a cart's contents, use the [cart upload](/api/nvp-soap) command. |
| `ButtonSubType`<br /> | `ebl:ButtonSubTypeType`<br /&#x3E; &#x2A;(Optional)* The use of button you want to create. Value is:<br /> <br /> `PRODUCTS`. The button is used to purchase products. The default for **Buy Now** and **Add to Cart** buttons<br />`SERVICES`. The button to purchase services.<br />                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| `ButtonVar`<br />     | `xs:string`<br /&#x3E; &#x2A;(Optional)* HTML standard button variables.<br />                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |

## Option details fields [#option-details-fields]

| Field<br />                    | Description                                                                    |
| ------------------------------ | ------------------------------------------------------------------------------ |
| `OptionName`<br />             | `xs:string`<br /&#x3E; &#x2A;(Optional)* The menu name.<br />                  |
| `OptionSelectionDetails`<br /> | `ns:OptionSelectionDetailsType`<br /&#x3E; &#x2A;(Optional)* Menu items.<br /> |

## Option selection details fields [#option-selection-details-fields]

| Field                   | Description                                                                                                                                                                                    |
| ----------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `OptionSelection`<br /> | `xs:string`<br /&#x3E; &#x2A;(Optional)* The menu item's name<br />                                                                                                                            |
| `Price`<br />           | `xs:string`<br /&#x3E; &#x2A;(Optional)* The price associated with the first menu item.<br /> > **Note:** &#x2A;*Note:** If you specify a price, you cannot set a button variable to `amount`. |

## Button language options [#button-language-options]

The button language must be compatible with the country identified by the country code.

| Country<br />                            | Button language options<br />                                                                     |
| ---------------------------------------- | ------------------------------------------------------------------------------------------------- |
| All countries not identified below<br /> | <br /> `en`. English. The default.<br />                                                          |
| Austria<br />                            | <br /> `de`. German. The default<br />`en`. English<br />                                         |
| Belgium<br />                            | <br /> `en`. English. The default.<br />`nl`. Dutch<br />`fr`. French.<br />                      |
| Canada<br />                             | <br /> `en`. English. The default.<br />`fr`. French.<br />                                       |
| China (worldwide)<br />                  | <br /> `en`. English. The default.<br />`zh`. Chinese<br />                                       |
| France<br />                             | <br /> `fr`. French. The default.<br />`en`. English<br />                                        |
| Germany<br />                            | <br /> `de`. German. The default<br />`en`. English<br />                                         |
| Hong Kong<br />                          | <br /> `zh`. Chinese. The default<br />`en`. English<br />                                        |
| Italy<br />                              | <br /> `it`. Italian. The default<br />`en`. English<br />                                        |
| Japan<br />                              | <br /> `ja`. Japanese. The default<br />`en`. English<br />                                       |
| Mexico<br />                             | <br /> `es`. Spanish. The default<br />`en`. English<br />                                        |
| Netherlands<br />                        | <br /> `nl`. Dutch. The default<br />`en`. English<br />                                          |
| Poland<br />                             | <br /> `pl`. Polish. The default<br />`en`. English<br />                                         |
| Spain<br />                              | <br /> `es`. Spanish. The default<br />`en`. English<br />                                        |
| Switzerland<br />                        | <br /> `de`. German. The default<br />`fr`. French.<br />`en`. English<br />                      |
| United States<br />                      | <br /> `en`. English. The default.<br />`fr`. French.<br />`es`. Spanish<br />`zh`. Chinese<br /> |

## BMCreateButton response [#bmcreatebutton-response]

The response contains an ID if the button is hosted on PayPal, and code for HTML in a website and for a link in email.

![BM,CreateButton,response,Message,Diagram](https://www.paypalobjects.com/webstatic/en_US/developer/docs/api/BMCreateButtonResponse.gif)

## BMCreateButton response fields [#bmcreatebutton-response-fields]

| Field                  | Description                                                                                                                                        |
| ---------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| `Website`<br />        | `xs:string`<br /> HTML code for web pages<br />                                                                                                    |
| `Email`<br />          | `xs:string`<br /> Code for email links, links in other documents that support external links, and links to the Hosted Solution checkout flow<br /> |
| `HostedButtonID`<br /> | `xs:string`<br /> ID of a PayPal-hosted button or a Hosted Solution token<br />                                                                    |

## BMCreateButton errors [#bmcreatebutton-errors]

| Error code  | Short and long messages                                                                                                                                            | User action                                                                                                                                                                                 |
| ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 10001       | Internal Error<br />Internal Error                                                                                                                                 | To learn more about possible causes and corrective actions, see [What is API error code 10001?](https://www.paypal.com/selfhelp/article/what-is-api-error-code-10001-ts1041/3?channel=MTS). |
| 11923       | Invalid Argument<br />The button image value specified is invalid.                                                                                                 |                                                                                                                                                                                             |
| 11924       | Invalid Argument<br />The button image URL specified is invalid.                                                                                                   |                                                                                                                                                                                             |
| 11925       | Invalid Argument<br />The button type specified is invalid.                                                                                                        |                                                                                                                                                                                             |
| 11926       | Invalid Data<br />One of the parameters specified using ButtonVar is invalid.                                                                                      |                                                                                                                                                                                             |
| 11927       | Invalid Argument<br />The **Buy Now** button text specified is invalid.                                                                                            |                                                                                                                                                                                             |
| 11928       | Invalid Argument<br />The email or merchant ID specified is invalid.                                                                                               |                                                                                                                                                                                             |
| 11929       | Invalid Data<br />A cart button must have an item name and amount specified.                                                                                       |                                                                                                                                                                                             |
| 11931       | Invalid Argument<br />The subscription button text specified is invalid.                                                                                           |                                                                                                                                                                                             |
| 11932       | Invalid Data<br />You must specify a corresponding number of entries for option names and selections.                                                              |                                                                                                                                                                                             |
| 11933       | Invalid Data<br />You cannot skip index numbers for option selections. Option selections must be specified sequentially.                                           |                                                                                                                                                                                             |
| 11934       | Invalid Data<br />You must specify the same number of entries for option prices and selections.                                                                    |                                                                                                                                                                                             |
| 11936       | Invalid Data<br />You cannot specify both an item price and prices for individual selections within an option.                                                     |                                                                                                                                                                                             |
| 11937       | Invalid Argument<br />A text box name specified is invalid. Text box names must not exceed 64 characters.                                                          |                                                                                                                                                                                             |
| 11938       | Invalid Argument<br />The button code value specified is invalid.                                                                                                  |                                                                                                                                                                                             |
| 11940       | Invalid Argument<br />An option name specified is invalid. Option names must not exceed 64 characters.                                                             |                                                                                                                                                                                             |
| 11941       | Invalid Argument<br />An option selection value specified is invalid. Option selection values must not exceed 64 characters.                                       |                                                                                                                                                                                             |
| 11942       | Invalid Argument<br />An option price value specified is invalid. Make sure any punctuation marks are in the correct places.                                       |                                                                                                                                                                                             |
| 11943       | Invalid Argument<br />The button country value specified is invalid.                                                                                               |                                                                                                                                                                                             |
| 11945       | Invalid Data<br />The button country and language code combination specified is invalid.                                                                           |                                                                                                                                                                                             |
| 11947       | Invalid Argument<br />The tax rate specified is invalid. Make sure any punctuation marks are in the correct places and value specified is in the range 0.0 to 100. |                                                                                                                                                                                             |
| 11948       | Invalid Argument<br />The amount specified is invalid. Make sure any punctuation marks are in the correct places.                                                  |                                                                                                                                                                                             |
| 11995       | Feature Temporarily Unavailable<br />This button cannot be created or updated now. Try again later.                                                                |                                                                                                                                                                                             |
| 12210<br /> | Invalid Argument<br />The currency code value specified is invalid.                                                                                                |                                                                                                                                                                                             |
| 13117<br /> | Invalid Argument<br />Subtotal amount is not valid.                                                                                                                |                                                                                                                                                                                             |
| 13118<br /> | Invalid Argument<br />Tax amount is not valid.                                                                                                                     |                                                                                                                                                                                             |
| 13119<br /> | Invalid Argument<br />Handling amount is not valid.                                                                                                                |                                                                                                                                                                                             |
| 13120<br /> | Invalid Argument<br />Shipping amount is not valid.                                                                                                                |                                                                                                                                                                                             |
