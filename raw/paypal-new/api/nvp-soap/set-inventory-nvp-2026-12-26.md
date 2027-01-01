<!-- Source URL: https://developer.paypal.com/api/nvp-soap/set-inventory-nvp.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: BMSetInventory API operation (NVP)
badges:
  - type: neutral
    text: API
---

# BMSetInventory API operation (NVP) (/api/nvp-soap/set-inventory-nvp)



Sets the inventory level and inventory management features for a button so that PayPal can track inventory, calculate the gross profit associated with sales, send you an alert when inventory drops below a specified quantity, and manage sold out conditions.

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

## BMSetInventory request [#bmsetinventory-request]

The request specifies inventory values related to a hosted button as well as inventory values that are specific to each menu item.

### BMSetInventory request parameters [#bmsetinventory-request-parameters]

| Field<br />                       | Description<br />                                                                                                                                                                                                                                                                                                                                                                             |
| --------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `METHOD`<br />                    | *(Required)* `BMSetInventory`<br />                                                                                                                                                                                                                                                                                                                                                           |
| `HOSTEDBUTTONID`<br />            | *(Required)* The ID of the hosted button whose inventory you want to set.<br />                                                                                                                                                                                                                                                                                                               |
| `TRACKINV`<br />                  | *(Required)* Whether to track inventory levels associated with the button. Value is:<br /> `0`. Do not track inventory<br />`1`. Track inventory.<br />                                                                                                                                                                                                                                       |
| `TRACKPNL`<br />                  | *(Required)* Whether to track the gross profit associated with inventory changes. Value is:<br /> `0`. Do not track the gross profit<br />`1`. Track the gross profit.<br /> > **Note:** &#x2A;*Note:** The gross profit is calculated as the price of the item less its cost, multiplied by the change in the inventory level since the last call to `BMSetInventory`.                       |
| `OPTIONNAMEINDEX`<br />           | *(Optional)* Option index, which identifies the button. Option index 0 is the menu that contains the price if one exists; otherwise, it is the first menu without a price.<br /> Character length and limitations: One single-byte alphanumeric character.<br />                                                                                                                              |
| `SOLDOUTURL`<br />                | *(Optional)* The URL to which the buyer's browser is redirected when the inventory drops to 0.<br /> > **Note:** &#x2A;*Note:** Specifying a URL in this field also prevents a sale when the inventory drops to 0; otherwise, sales can continue even when inventory is unavailable. Character length and limitations: 127 single-byte alphanumeric characters.<br />                         |
| `REUSEDIGITALDOWNLOADKEYS`<br />  | *(Optional)* Whether to reuse download keys:<br /> `0`. Do not reuse keys. The default.<br />`1`. Reuse keys.<br /> > **Note:** &#x2A;*Note:** If you do not reuse the download keys, you must replenish the keys when you sell out of the product being downloaded.                                                                                                                          |
| `APPENDDIGITALDOWNLOADKEYS`<br /> | *(Optional)* Whether to append download keys:<br /> `0`. Do not append keys. The default.<br />`1`. Append keys.<br /> > **Note:** &#x2A;*Note:** If you do not append the download keys, unused keys are replaced.                                                                                                                                                                           |
| `L_DIGITALDOWNLOADKEYSn`<br />    | *(Conditional)* One or more digital download keys, up to a maximum of 1,000 keys. This field is required if `REUSEDIGITALDOWNLOADKEYS` and `APPENDDIGITALDOWNLOADKEYS` are set to `1`.<br /> The variable n in the field name is a number between 0 and 999, inclusive, that specifies the key.<br /> Character length and limitations: 1,000 single-byte alphanumeric characters each.<br /> |

### Item tracking details fields [#item-tracking-details-fields]

| Field                | Description                                                                                                                                                                                         |
| -------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `ITEMNUMBER`<br />   | *(Optional)* The ID for an item associated with this button.<br />                                                                                                                                  |
| `ITEMQTY`<br />      | The quantity of the item associated with this button. Specify either the absolute quantity in this field or the change in quantity in the quantity delta field.<br />                               |
| `ITEMQTYDELTA`<br /> | The change in quantity you want to specify for the item associated with this button. Specify either the change in quantity in this field or the absolute quantity in the item quantity field.<br /> |
| `ITEMALERT`<br />    | *(Optional)* The quantity of the item associated with this button below which PayPal sends you an email notification.<br />                                                                         |
| `ITEMCOST`<br />     | *(Optional)* The cost of the item associated with this button.<br />                                                                                                                                |

### Option tracking details fields [#option-tracking-details-fields]

| Field                     | Description                                                                                                                                                                                                                                                                                                                                                                                   |
| ------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `L_OPTIONNUMBERn`<br />   | *(Optional)* The menu item's ID for an option in a drop-down menu<br /> Lists variables for each menu item, where n is a digit between 0 and 9, inclusive.<br />                                                                                                                                                                                                                              |
| `L_OPTIONQTYn`<br />      | The quantity you want to specify for the option associated with this menu item. Specify either the absolute quantity in this field or the change in quantity in the quantity delta field<br /> Lists variables for each menu item, where n is a digit between 0 and 9, inclusive.<br />                                                                                                       |
| `L_OPTIONSELECTn`<br />   | *(Optional)* The menu item's name in a drop-down menu<br /> Lists variables for each menu item, where n is a digit between 0 and 9, inclusive.<br />                                                                                                                                                                                                                                          |
| `L_OPTIONQTYDELTAn`<br /> | The change in quantity you want to specify for the option associated with this menu item. Specify either the change in quantity in this field or the absolute quantity in the quantity field.<br /> Lists variables for each menu item, where n is a digit between 0 and 9, inclusive.<br />                                                                                                  |
| `L_OPTIONALERTn`<br />    | *(Optional)* The quantity of the option associated with this menu item below which PayPal sends you an email notification<br /> Lists variables for each menu item, where n is a digit between 0 and 9, inclusive.<br />                                                                                                                                                                      |
| `L_OPTIONCOSTn`<br />     | *(Optional)* The cost of the option associated with this menu item<br /> Lists variables for each menu item, where n is a digit between 0 and 9, inclusive.<br /> Limitations: Value must be a positive number, with no currency symbol. It must have two decimal places and the decimal separator must be a period (.). It may have an optional comma (,) for the thousands separator.<br /> |

## BMSetInventory response [#bmsetinventory-response]

The response contains only the transaction ID.

### BMSetInventory response fields [#bmsetinventory-response-fields]

| Field<br />           | Description<br />    |
| --------------------- | -------------------- |
| `TRANSACTIONID`<br /> | Transaction ID<br /> |

## BMSetInventory errors [#bmsetinventory-errors]

| Error code  | Short and long messages                                                                                                                                                                                         |   |
| ----------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | - |
| 10001       | Internal Error<br />To learn more about possible causes and corrective actions, see [What is API error code 10001?](https://www.paypal.com/selfhelp/article/what-is-api-error-code-10001-ts1041/3?channel=MTS). |   |
| 11950       | Invalid Data<br />A hosted button ID must be specified.                                                                                                                                                         |   |
| 11951       | Invalid Argument<br />The hosted button ID specified is invalid.                                                                                                                                                |   |
| 11951       | Invalid Argument<br />The hosted button ID specified is invalid.                                                                                                                                                |   |
| 11953       | Invalid Data<br />You can only track inventory and profit & loss for buy now, cart or subscription buttons.                                                                                                     |   |
| 11954       | Invalid Data<br />A TrackInv value must be specified.                                                                                                                                                           |   |
| 11955       | Invalid Data<br />A TrackPnl value must be specified.                                                                                                                                                           |   |
| 11956       | Invalid Argument<br />The TrackInv value specified is invalid.                                                                                                                                                  |   |
| 11957       | Invalid Argument<br />The TrackPnl value specified is invalid.                                                                                                                                                  |   |
| 11958       | Invalid Data<br />You cannot specify both an ItemQty and ItemQtyDelta value.                                                                                                                                    |   |
| 11959       | Invalid Data<br />You cannot specify both an OptionQty and OptionQtyDelta value.                                                                                                                                |   |
| 11960       | Invalid Data<br />You cannot specify item level or option level inventory when TrackInv is 0.                                                                                                                   |   |
| 11961       | Invalid Data<br />You must either track inventory by item or by option when TrackInv is 1. It cannot be tracked by both together or none at all.                                                                |   |
| 11964       | Invalid Data<br />You must either track inventory and/or track profit & loss.                                                                                                                                   |   |
| 11965       | Invalid Data<br />You cannot track inventory by item and cost by option at the same time or vice versa.                                                                                                         |   |
| 11966       | Invalid Argument<br />Item number specified is invalid. It must be a string less than 127 characters.                                                                                                           |   |
| 11967       | Invalid Data<br />You cannot set inventory for more option selections than the number of option selections saved in the button.                                                                                 |   |
| 11968       | Invalid Data<br />Option numbers must be unique within an individual button.                                                                                                                                    |   |
| 11969       | Invalid Data<br />An option name index value must be specified when tracking inventory or profit & loss by option.                                                                                              |   |
| 11970       | Invalid Argument<br />Option name index value specified is invalid.                                                                                                                                             |   |
| 11971       | Invalid Data<br />Inventory and/or profit & loss must be managed by item or an option with price when one is defined.                                                                                           |   |
| 11972       | Invalid Data<br />Option name index value specified does not exist.                                                                                                                                             |   |
| 11973       | Invalid Data<br />ItemQty and/or ItemQtyDelta must be an integer.                                                                                                                                               |   |
| 11974       | Invalid Data<br />An item quantity or item quantity delta value cannot be specified when TrackInv is 0.                                                                                                         |   |
| 11975       | Invalid Data<br />The number of option quantity or option quantity delta values specified is greater than the number of option selections in the saved button.                                                  |   |
| 11976       | Invalid Data<br />You must specify either option quantity or option quantity delta values with a valid integer value.                                                                                           |   |
| 11977       | Invalid Data<br />An option quantity or option quantity delta value must not be specified when TrackInv is 0.                                                                                                   |   |
| 11978       | Invalid Argument<br />Item alert must be specified as a positive integer.                                                                                                                                       |   |
| 11979       | Invalid Argument<br />Item alert must not be specified when TrackInv is 0.                                                                                                                                      |   |
| 11980       | Invalid Data<br />The number of option alert values specified is greater than the number of option selections in the saved button.                                                                              |   |
| 11981       | Invalid Argument<br />Option alert values must be specified as a positive integer.                                                                                                                              |   |
| 11982       | Invalid Argument<br />Option alert values cannot be specified when TrackInv is 0.                                                                                                                               |   |
| 11983       | Invalid Argument<br />Item cost value must be specified when tracking profit & loss by item.                                                                                                                    |   |
| 11984       | Invalid Argument<br />The item cost value specified is invalid.                                                                                                                                                 |   |
| 11985       | Invalid Argument<br />An item cost value cannot be specified when TrackPnl is 0.                                                                                                                                |   |
| 11986       | Invalid Data<br />The number of option cost values specified is greater than the number of option selections in the saved button.                                                                               |   |
| 11987       | Invalid Argument<br />Option cost values must be specified when tracking profit & loss by option.                                                                                                               |   |
| 11988       | Invalid Argument<br />An option cost value specified is invalid.                                                                                                                                                |   |
| 11989       | Invalid Argument<br />An option cost value cannot be specified when TrackPnl is 0.                                                                                                                              |   |
| 11990       | Invalid Argument<br />The sold out URL specified is invalid.                                                                                                                                                    |   |
| 12210<br /> | Invalid Argument<br />The currency code value specified is invalid.                                                                                                                                             |   |
