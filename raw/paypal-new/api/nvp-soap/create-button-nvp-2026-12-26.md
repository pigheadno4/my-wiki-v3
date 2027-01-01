<!-- Source URL: https://developer.paypal.com/api/nvp-soap/create-button-nvp.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: BMCreateButton API operation (NVP)
badges:
  - type: neutral
    text: API
---

# BMCreateButton API operation (NVP) (/api/nvp-soap/create-button-nvp)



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

## BMCreateButton request parameters [#bmcreatebutton-request-parameters]

| Field<br />           | Description<br />                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| --------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `METHOD`<br />        | *(Required)* `BMCreateButton`<br />                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `BUTTONCODE`<br />    | *(Optional)* The kind of button code to create. Value is:<br /> <br /> `HOSTED`. A secure button stored on PayPal. The default for all buttons except the **View Cart**, **Unsubscribe**, and **Pay Now** buttons<br />`ENCRYPTED`. An encrypted button, not stored on PayPal. The default for **View Cart** button.<br />`CLEARTEXT`. An unencrypted button, not stored on PayPal. The default for **Unsubscribe** button.<br />`TOKEN`. A secure button, not stored on PayPal, used only to initiate the Hosted Solution checkout flow. The default for **Pay Now** button. Since version 65.1<br />                                                                                                                                                                                                |
| `BUTTONTYPE`<br />    | *(Required)* The kind of button you want to create. Value is:<br /> <br /> `BUYNOW`. **Buy Now** button<br />`CART`. **Add to Cart** button<br />`SUBSCRIBE`. **Subscribe** button<br />`DONATE`. **Donate** button<br />`UNSUBSCRIBE`. **Unsubscribe** button<br />`VIEWCART`. **View Cart** button<br />`AUTOBILLING`. **Automatic Billing** button. Since version 63.0.<br />`PAYMENT`. **Pay Now** button. Since version 65.1.<br /> > **Note:** &#x2A;*Note:** Do not specify `BUYNOW` if `BUTTONCODE=TOKEN`; specify `PAYMENT` instead. Do not specify `PAYMENT` if `BUTTONCODE=HOSTED`. > **Note:** &#x2A;*Note:** `BMCreateButton` does not create a button to upload the contents of a third-party shopping cart. To upload a cart's contents, use the [cart upload](/api/nvp-soap) command. |
| `BUTTONSUBTYPE`<br /> | *(Optional)* The use of button you want to create. Value is:<br /> <br /> `PRODUCTS`. The button is used to purchase products. The default for **Buy Now** and **Add to Cart** buttons.<br />`SERVICES`. button is used to purchase services<br />                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `L_BUTTONVARn`<br />  | *(Optional)* HTML standard button variables<br />                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |

## Option details fields [#option-details-fields]

| Field<br />         | Description<br />                                                                                                                                                                               |
| ------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `OPTIONnNAME`<br /> | *(Optional)* The menu name.<br /> It is one or more variables, in which n is a digit between 0 and 4, inclusive, for hosted buttons; otherwise, it is a digit between 0 and 9, inclusive.<br /> |

## Option selection details fields [#option-selection-details-fields]

| Field                    | Description                                                                                                                                                                                                                                                       |
| ------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `L_OPTIONnSELECTx`<br /> | *(Optional)* The menu item name.<br /> A list of variables for each `OPTIONnNAME`, where xis a digit between 0 and 9, inclusive.<br />                                                                                                                            |
| `L_OPTION0PRICEx`<br />  | *(Optional)* The price associated with the first menu item.<br /> List of variables for each `OPTION0NAME`, where x is a digit between 0 and 9, inclusive.<br /> > **Note:** &#x2A;*Note:** If you specify a price, you cannot set a button variable to `amount`. |
| `OPTIONnTYPE`<br />      |                                                                                                                                                                                                                                                                   |

## Button language options [#button-language-options]

The button language must be compatible with the country identified by the country code.

| Country<br />                            | Button language options<br />                                                                |
| ---------------------------------------- | -------------------------------------------------------------------------------------------- |
| All countries not identified below<br /> | `en`. English. The default.<br />                                                            |
| Austria<br />                            | `de`. German. The default.<br />`en`. English.<br />                                         |
| Belgium<br />                            | `en`. English. The default.<br />`nl`. Dutch.<br />`fr`. French.<br />                       |
| Canada<br />                             | `en`. English. The default.<br />`fr`. French.<br />                                         |
| China (worldwide)<br />                  | `en`. English. The default.<br />`zh`. Chinese.<br />                                        |
| France<br />                             | `fr`. French. The default.<br />`en`. English.<br />                                         |
| Germany<br />                            | `de`. German. The default.<br />`en`. English.<br />                                         |
| Hong Kong<br />                          | `zh`. Chinese. The default.<br />`en`. English.<br />                                        |
| Italy<br />                              | `it`. Italian. The default.<br />`en`. English.<br />                                        |
| Japan<br />                              | `ja`. Japanese. The default.<br />`en`. English.<br />                                       |
| Mexico<br />                             | `es`. Spanish. The default.<br />`en`. English.<br />                                        |
| Netherlands<br />                        | `nl`. Dutch. The default.<br />`en`. English.<br />                                          |
| Poland<br />                             | `pl`. Polish. The default.<br />`en`. English.<br />                                         |
| Spain<br />                              | `es`. Spanish. The default.<br />`en`. English.<br />                                        |
| Switzerland<br />                        | `de`. German. The default.<br />`fr`. French.<br />`en`. English.<br />                      |
| United States<br />                      | `en`. English. The default.<br />`fr`. French.<br />`es`. Spanish.<br />`zh`. Chinese.<br /> |

## BMCreateButton response [#bmcreatebutton-response]

The response contains an ID if the button is hosted on PayPal and code for
HTML in a website and for a link in email.

## BMCreateButton response fields [#bmcreatebutton-response-fields]

| Field<br />            | Description<br />                                                                                                                 |
| ---------------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| `WEBSITECODE`<br />    | HTML code for web pages<br />                                                                                                     |
| `EMAILLINK`<br />      | Code for email links, links in other documents that support external links, and links to the Hosted Solution checkout flow.<br /> |
| `HOSTEDBUTTONID`<br /> | ID of a PayPal-hosted button or a Hosted Solution token.<br />                                                                    |

## BMCreateButton errors [#bmcreatebutton-errors]

| Error code  | Short and long messages                                                                                                                                            | User action |
| ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------- |
| 10001       | Internal Error<br />Internal Error                                                                                                                                 |             |
| 11923       | Invalid Argument<br />The button image value specified is invalid.                                                                                                 |             |
| 11924       | Invalid Argument<br />The button image URL specified is invalid.                                                                                                   |             |
| 11925       | Invalid Argument<br />The button type specified is invalid.                                                                                                        |             |
| 11926       | Invalid Data<br />One of the parameters specified using ButtonVar is invalid.                                                                                      |             |
| 11927       | Invalid Argument<br />The **Buy Now** button text specified is invalid.                                                                                            |             |
| 11928       | Invalid Argument<br />The email or merchant ID specified is invalid.                                                                                               |             |
| 11929       | Invalid Data<br />A cart button must have an item name and amount specified.                                                                                       |             |
| 11931       | Invalid Argument<br />The subscription button text specified is invalid.                                                                                           |             |
| 11932       | Invalid Data<br />You must specify a corresponding number of entries for option names and selections.                                                              |             |
| 11933       | Invalid Data<br />You cannot skip index numbers for option selections. Option selections must be specified sequentially.                                           |             |
| 11934       | Invalid Data<br />You must specify the same number of entries for option prices and selections.                                                                    |             |
| 11936       | Invalid Data<br />You cannot specify both an item price and prices for individual selections within an option.                                                     |             |
| 11937       | Invalid Argument<br />A text box name specified is invalid. Text box names must not exceed 64 characters.                                                          |             |
| 11938       | Invalid Argument<br />The button code value specified is invalid.                                                                                                  |             |
| 11940       | Invalid Argument<br />An option name specified is invalid. Option names must not exceed 64 characters.                                                             |             |
| 11941       | Invalid Argument<br />An option selection value specified is invalid. Option selection values must not exceed 64 characters.                                       |             |
| 11942       | Invalid Argument<br />An option price value specified is invalid. Make sure any punctuation marks are in the correct places.                                       |             |
| 11943       | Invalid Argument<br />The button country value specified is invalid.                                                                                               |             |
| 11945       | Invalid Data<br />The button country and language code combination specified is invalid.                                                                           |             |
| 11947       | Invalid Argument<br />The tax rate specified is invalid. Make sure any punctuation marks are in the correct places and value specified is in the range 0.0 to 100. |             |
| 11948       | Invalid Argument<br />The amount specified is invalid. Make sure any punctuation marks are in the correct places.                                                  |             |
| 11995       | Feature Temporarily Unavailable<br />This button cannot be created or updated now. Try again later.                                                                |             |
| 12210<br /> | Invalid Argument<br />The currency code value specified is invalid.                                                                                                |             |
| 13117<br /> | Invalid Argument<br />Subtotal amount is not valid.                                                                                                                |             |
| 13118<br /> | Invalid Argument<br />Tax amount is not valid.                                                                                                                     |             |
| 13119<br /> | Invalid Argument<br />Handling amount is not valid.                                                                                                                |             |
| 13120<br /> | Invalid Argument<br />Shipping amount is not valid.                                                                                                                |             |
