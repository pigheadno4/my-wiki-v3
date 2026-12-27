## New

- For the Drop-in payment method list: When `/paymentMethods` returns a disclaimer for a payment method, the list now shows the disclaimer below the payment method.
  - When the shopper selects the link in the disclaimer, the link opens in an in-app browser.
  - To style the disclaimer, use the existing `DropInComponent.Style.listComponent.listItem` style.

- If you build your own payment method list: `PaymentMethod` now includes `disclaimer` property that `/paymentMethods` can return for a payment method, so that you can show it to the shopper. `PaymentMethodDisclaimer` contains:
  - `message`: The text of the disclaimer. Replace its %{linkText} placeholder with linkText.
  - `linkText`: The text of the link.
  - `link`: The URL that the link opens.

    
## Fixed

- China Union Pay can now be used with Apple Pay payments. 
    
