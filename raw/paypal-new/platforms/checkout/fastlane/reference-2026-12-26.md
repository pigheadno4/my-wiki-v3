<!-- Source URL: https://developer.paypal.com/platforms/checkout/fastlane/reference.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Fastlane reference
description: Look up Fastlane troubleshooting steps, FAQs, best practices,
  configuration parameters, style options, and card assets.
---

# Fastlane reference (/platforms/checkout/fastlane/reference)



Resolve Fastlane issues, follow best practices, and customize your integration.

## Troubleshooting [#troubleshooting]

The following are common issues and how to resolve them:

### Authorization error while initializing Fastlane [#authorization-error-while-initializing-fastlane]

This error indicates that your merchant account and your client credentials might not be fully provisioned for Fastlane. Contact your account team for assistance.

### Fastlane member doesn't have cards or addresses [#fastlane-member-doesnt-have-cards-or-addresses]

Add a new card or address to the member's Fastlane profile. Complete the order. PayPal processes the payment with the new card.

### No payment token returned [#no-payment-token-returned]

If `FastlaneCardComponent.getPaymentToken()` doesn't return a token, pass all required parameters in the correct format.

### Undefined methods returned [#undefined-methods-returned]

If the `identity.triggerAuthenticationFlow()`, `profile.showShippingAddressSelector()`, or `profile.showCardSelector()` methods return `undefined`, Fastlane is disabled in the PayPal dashboard.

If the merchant disables Fastlane, the Fastlane client SDK reverts to the guest experience without the option to create a Fastlane profile. Buyers experience no interruption.

## FAQs [#faqs]

The following questions cover vaulting, payment tokens, shipping locations, leaving checkout, authentication, and unsupported transaction types.

### Will Fastlane work if I save a payer's payment methods to the PayPal vault? [#will-fastlane-work-if-i-save-a-payers-payment-methods-to-the-paypal-vault]

Yes, the `paymentToken` returned on the client can be saved to the vault. You can vault the `paymentToken` before transacting or transact before vaulting. PayPal only supports vaulting when using the `store_in_vault` attribute of the [create order request](/api/orders/v2#orders_create!path=payment_source/card/attributes/vault/store_in_vault\&t=request).

Fastlane doesn't support a flow where a `customer` or `payment_method` is created prior to a transaction.

### How long is a payment token valid? [#how-long-is-a-payment-token-valid]

A `paymentToken` is valid for 3 hours from the time of issuance.

### What if the payer's shipping address is in a location that my site does not ship to? [#what-if-the-payers-shipping-address-is-in-a-location-that-my-site-does-not-ship-to]

When you first call `window.paypal.fastlane.create()`, you can pass a list of allowed locations with the `addressOptions` object.

### How should I handle when a payer leaves the checkout page? [#how-should-i-handle-when-a-payer-leaves-the-checkout-page]

Sometimes the buyer navigates away from the checkout page to add or remove items. Call the `triggerAuthenticationFlow()` method every time the checkout page reloads. The SDK determines whether the buyer must authenticate with a one-time password again or whether to restore the session. In either case, the method returns the `authenticatedCustomerResult`, which includes a new `paymentToken`.

### Does a Fastlane member have to authenticate with an OTP for every transaction? [#does-a-fastlane-member-have-to-authenticate-with-an-otp-for-every-transaction]

A Fastlane member who authenticated on their device doesn't receive a one-time password for other transactions with the same merchant during the same session. After the session expires, the member must authenticate again.

### Does Fastlane support transactions through MOTO or manual entry? [#does-fastlane-support-transactions-through-moto-or-manual-entry]

Fastlane doesn't support mail order or telephone order (MOTO) transactions or manual entry transactions.

## Best practices [#best-practices]

Optimize your buyer experience, Fastlane member experience, integration, and styling.

### Buyer experience [#buyer-experience]

Follow these best practices to give buyers the best Fastlane experience.

#### Present the branded PayPal button upstream [#present-the-branded-paypal-button-upstream]

Show the PayPal button upstream on the cart page or alongside the Fastlane email field so buyers can use their PayPal account.

#### Make email entry the first step [#make-email-entry-the-first-step]

Because Fastlane looks up accounts by email address, the email address field must be the first step of the checkout process. If Fastlane finds a profile, it retrieves shipping and payment information for the Fastlane member. If the email comes later in the process, the experience is confusing.

#### Render the Fastlane watermark [#render-the-fastlane-watermark]

Render the Fastlane watermark below any merchant-rendered fields for full buyer transparency. The watermark contains a link to the Fastlane terms of service.

#### Streamline the process [#streamline-the-process]

After a registered Fastlane member authenticates and the profile information loads, hide the member's other payment methods under a single link.

When a buyer enters the one-time password, their intent is to use Fastlane. Keep other payment methods available to give the buyer as many choices as possible. However, a simple and minimalistic page helps the buyer focus on the transaction.

### Member flow [#member-flow]

After a Fastlane member authenticates, implement the following best practices to further reduce friction:

* Send the buyer to the order review page, or your site's equivalent.
* Preselect the least expensive shipping option.
* Render a **change** button for the shipping address. The button calls the `showAddressSelector()` method of the client SDK. This opens the shipping address selector so the buyer can select a shipping address or add a new one.
* Render a **change** button for the card used for the purchase. The button calls the `showCardSelector()` method of the client SDK. This opens the card selector so the buyer can select another card or add a new one to their profile.
* For other use cases, such as adding a gift message, you can send a returning buyer to that specific page.

### Integration [#integration]

Follow these best practices to optimize your integration.

#### Load the Fastlane SDK on your checkout page [#load-the-fastlane-sdk-on-your-checkout-page]

Load Fastlane on the `onload` event of your checkout page. Loading the SDK after a buyer interacts with the page might cause conversion issues.

#### Send shipping and billing addresses server-side [#send-shipping-and-billing-addresses-server-side]

This practice is particularly important for Fastlane. When the buyer adds a shipping address or a new card to their profile, the changes apply only after you send the token and address information in the `/v2/checkout/orders` request.

#### Call the authentication flow every time the checkout page is refreshed [#call-the-authentication-flow-every-time-the-checkout-page-is-refreshed]

Call the `triggerAuthenticationFlow()` method every time the checkout page reloads. The SDK determines whether the buyer must authenticate with a one-time password again or whether to restore the session. In either case, the method returns the `authenticatedCustomerResult`, which includes a new single-use token.

#### Ensure that Fastlane members can update their stored credentials [#ensure-that-fastlane-members-can-update-their-stored-credentials]

Whether you use the Fastlane components or render the Fastlane profile information yourself, a change button is required.

Render the edit option in the way that best fits the look and feel of your site checkout. Have the `onclick` event call the `profile.showShippingAddressSelector()` or `profile.showCardSelector()` method to launch the necessary modals.

## Customize your integration [#customize-your-integration]

Use the following configuration parameters, profile method reference types, and style options to customize your Fastlane integration.

### Configuration parameters [#configuration-parameters]

`window.paypal.Fastlane(options);`

```typescript lineNumbers
interface FastlaneOptions {
  shippingAddressOptions: AddressOptions,
  cardOptions: CardOptions,
  styles: StyleOptions
}
/*
 * To restrict the use of Fastlane to specific countries or regions, set
 * allowedLocations to an array containing the countries or regions where Fastlane
 * should be allowed.
 *
 * To allow all regions within a particular country, specify only the country's
 * ISO 3166-1 alpha-2 country code.
 *
 * To allow only specific regions in a country, specify the country's
 * ISO 3166-1 alpha-2 country code, followed by a colon (":"), followed by the
 * name of the region.
 *
 * Examples:
 *
   - [ "US" ] = Allow all regions within the United States
 *
   - [ "US:CA", "US:AZ" ] = Allow in California in Arizona, but nowhere else
 *
   - [ "US:CA", "US:AZ", "FR" ] = Allow in California, Arizona, and France,
 *       but nowhere else
 */
interface AddressOptions {
  // default: empty array = all locations allowed
  allowedLocations: [AddressLocationEnum];
}
Enum AddressLocationEnum {
  {
    ISO - country - code
  } {
    ISO - country - code
  }: {
    ISO - region - code
  }
}
interface CardOptions {
  // default: empty array = all brands allowed
  allowedBrands: [CardBrandEnum];
}
Enum CardBrandEnum {
  VISA
  MASTERCARD
  AMEX
  DINERS
  DISCOVER
  JCB
  CHINA_UNION_PAY
  MAESTRO
  ELO
  MIR
  HIPER
  HIPERCARD
}
```

```typescript lineNumbers
type create = (options: FastlaneOptions) => Fastlane;
```

### Fastlane namespace [#fastlane-namespace]

```typescript lineNumbers
interface Fastlane {
  identity {
    lookupCustomerByEmail: (email: string) => LookupCustomerResult,
    triggerAuthenticationFlow: (customerContextId: string, options: AuthenticationFlowOptions) => AuthenticatedCustomerResult
  }
  profile {
    showShippingAddressSelector: () => ShowShippingAddressSelectorResult,
    showCardSelector: () => ShowCardSelectorResult,
  }
  setLocale: (locale: string) => void, // options: en_us, es_us, fr_us, zh_us
    FastlaneCardComponent: (options: FastlaneCardComponentOptions) => FastlaneCardComponent,
    FastlanePaymentComponent: (options: FastlanePaymentComponentOptions) => FastlanePaymentComponent,
    FastlaneWatermarkComponent: (options: FastlaneWatermarkOptions) => FastlaneWatermarkComponent
}
```

### LookupCustomerResult [#lookupcustomerresult]

The `LookupCustomerResult` object type is returned from the `identity.lookupCustomerByEmail(email)` method.

```typescript lineNumbers
interface LookupCustomerResult {
  customerContextId: string
}
```

### FastlaneWatermarkComponent [#fastlanewatermarkcomponent]

```typescript lineNumbers
interface FastlaneWatermarkOptions {
  includeAdditionalInfo: boolean
}
interface FastlaneWatermarkComponent {
  render: (container) => null
}
```

### AuthenticatedCustomerResult [#authenticatedcustomerresult]

The `AuthenticatedCustomerResult` object type is returned from the `identity.triggerAuthenticationFlow()` call.

```typescript lineNumbers
interface AuthenticatedCustomerResult {
  authenticationState: 'succeeded' | 'failed' | 'canceled' | 'not_found';
  profileData: ProfileData;
}
interface ProfileData {
  name: Name;
  shippingAddress: Shipping;
  card: PaymentToken;
}
interface Name = {
  firstName: string;
  lastName: string;
  fullName: string;
};
interface Phone = {
  nationalNumber: string;
  countryCode: string;
};
interface Address = {
  addressLine1: string,
  addressLine2: string,
  adminArea1: string,
  adminArea2: string;
  postalCode: string,
  countryCode: string
  phone: Phone;
};
interface Shipping = {
  name: Name;
  address: Address;
  companyName: string;
}
interface BillingAddress = Address;
interface PaymentToken {
  id: string; // This is the payment paymentToken
  paymentSource: PaymentSource;
}
interface PaymentSource {
  card: CardPaymentSource;
}
interface CardPaymentSource {
  brand: string;
  expiry: string; // "YYYY-MM"
  lastDigits: string; // "1111"
  name: string;
  billingAddress: Address;
}
```

### Profile method reference types [#profile-method-reference-types]

```typescript lineNumbers
interface ShowShippingAddressSelectorResult {
  selectionChanged: boolean;
  selectedAddress: Address;
}
interface ShowCardSelectorResult {
  selectionChanged: boolean;
  selectedCard: PaymentToken;
}
```

### FastlaneCardComponent [#fastlanecardcomponent]

The `FastlaneCardComponent` uses hosted card fields. The resulting interface is a subset of the card fields interface.

Create an instance of a `FastlaneCardComponent` with the following code:

```javascript lineNumbers
const fastlaneCardComponent = await fastlane.FastlaneCardComponent({
  ...
})
fastlaneCardComponent.render("#card-container")
```

The following code shows the `FastlaneCardComponent` reference types:

```typescript lineNumbers
type FastlaneCardComponent = (options: FastlaneCardComponentOptions) => FastlaneCardComponent;
interface FastlaneCardComponent {
  render: (container) => FastlaneCardComponent;
  getPaymentToken: async (options: PaymentTokenOptions) => PaymentToken;
}
interface FastlaneCardComponentOptions {
  styles: StyleOptions;
  fields: {
    Field
  };
}
interface Field {
  placeholder: string;
  prefill: string;
  enabled: boolean;
}
interface PaymentTokenOptions {
  billingAddress: Address;
  cardholderName: Name;
}
```

### Card field configurations [#card-field-configurations]

You can configure the card fields in the `FastlaneCardComponent` or `FastlanePaymentComponent` when you initialize the components:

```javascript lineNumbers
const styles: {};
const fields: {
  number: {
    placeholder: "Number",
  },
  phoneNumber: {
    prefill: "555-555-5555"
  }
}
}

fastlane.FastlaneCardComponent({
  styles,
  fields
}).render(elem);
fastlane.FastlanePaymentComponent({
  styles,
  fields
}).render(elem);
```

You can prefill both `FastlaneCardComponent` and `FastlanePaymentComponent`.

| **Name**          | **Type** | **Attributes** | **Description**                                                                                                                                                                     |
| ----------------- | -------- | -------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `number`          | field    | \<optional>    | A field for the card number.                                                                                                                                                        |
| `expirationDate`  | field    | \<optional>    | A field for expiration date in `MM/YYYY` or `MM/YY` format. Don't use this field with the `expirationMonth` and `expirationYear` properties.                                        |
| `expirationMonth` | field    | \<optional>    | A field for expiration month in `MM` format. Use this field with the `expirationYear` property.                                                                                     |
| `expirationYear`  | field    | \<optional>    | A field for expiration year in `YYYY` or `YY` format. Use this field with the `expirationMonth` property.                                                                           |
| `cvv`             | field    | \<optional>    | A field for a 3 or 4-digit card verification code, such as CVV or CID. To create a CVV-only payment token that verifies a card already stored in your vault, omit all other fields. |
| `postalCode`      | field    | \<optional>    | A field for the postal or region code.                                                                                                                                              |
| `cardholderName`  | field    | \<optional>    | A field for the cardholder name on the buyer's credit card.                                                                                                                         |
| `phoneNumber`     | field    | \<optional>    | A field for the cardholder name on the buyer's credit card.                                                                                                                         |

## Style options and guidelines [#style-options-and-guidelines]

Colors can be any CSS value in hex, RGB, RGBA, or color name format.

```typescript lineNumbers
interface StyleOptions {
  root: {
    backgroundColor: string,
    errorColor: string,
    fontFamily: string,
    textColorBase: string,
    fontSizeBase: string,
    padding: string,
    primaryColor: string,
  },
  input: {
    backgroundColor: string,
    borderRadius: string,
    borderColor: string,
    borderWidth: string,
    textColorBase: string,
    focusBorderColor: string,
  },
}
```

### Design guidance [#design-guidance]

When you style the Fastlane components to match your checkout page, follow these guidelines to give your buyer an accessible and transparent experience:

* Use adequate contrast between the `backgroundColor` and `textColor` so all text, especially the legal text under the opt-in, is clear and legible. If the contrast ratio between the two is below 4.5:1, PayPal automatically sets the contrast to the default values in the following table.
* Use adequate contrast between the `borderColor`, which sets the consent toggle color, and the `backgroundColor`.

> **Note:** **Note:** All Fastlane integrations must conform to [WCAG levels A and AA](https://www.w3.org/TR/WCAG21/). If the colors of the legal text and toggle button aren't distinguishable from the text and background, the Fastlane component colors revert to the default.

### Payment component UI [#payment-component-ui]

#### See payment component UI values [#see-payment-component-ui-values]

| **Value**                | **Description**                                                                                                                                                       | **Default**                     | **Guidance and thresholds**                                                                                         |
| ------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| `root.backgroundColor`   | The background color of the components.                                                                                                                               | `#ffffff`                       | May be any valid CSS color. No transparency allowed.                                                                |
| `root.errorColor`        | The color of errors in the components.                                                                                                                                | `#D9360B`                       | May be any valid CSS color. No transparency allowed.                                                                |
| `root.fontFamily`        | The font family used throughout the UI.                                                                                                                               | `PayPal Open`                   | Must be one of the following:ArialVerdanaTahomaTrebuchet MSTimes New RomanGeorgiaGaramondCourier NewBrush Script MT |
| `root.fontSizeBase`      | The base font size. Increasing this value changes the text size of all text within the UI components.                                                                 | `16px`, `13px` min, `24px` max  |                                                                                                                     |
| `root.textColorBase`     | The text color used across all text outside of inputs.                                                                                                                | `#01080D`                       | May be any valid CSS color. No transparency allowed.                                                                |
| `root.padding`           | The padding between content and borders.                                                                                                                              | `4px`, `0px` min, `10px` max    |                                                                                                                     |
| `root.primaryColor`      | This value sets the default for the checkbox for billing address, and the link for the "change", the toggle primary color, and the legal links for privacy and terms. | `#0057FF`                       | May be any valid CSS color. No transparency allowed.                                                                |
| `input.backgroundColor`  | The background color of the inputs within the components.                                                                                                             | `#ffffff`                       | May be any valid CSS color. No transparency allowed.                                                                |
| `input.borderRadius`     | The border radius used for the email field.                                                                                                                           | `0.25em`, `0px` min, `32px` max |                                                                                                                     |
| `input.borderColor`      | The border color of the email field.                                                                                                                                  | `#DADDDD`                       | May be any valid CSS color. No transparency allowed.                                                                |
| `input.focusBorderColor` | The border color of the email field when focused.                                                                                                                     | `#0057FF`                       | May be any valid CSS color. No transparency allowed.                                                                |
| `input.borderWidth`      | The width of the input borders.                                                                                                                                       | `1px`, `5px` max                | Default size is 1px.                                                                                                |
| `input.textColorBase`    | The text color used for text within input fields.                                                                                                                     | `#01080D`                       | May be any valid CSS color. No transparency allowed.                                                                |

#### Load card assets [#load-card-assets]

Use the following image URLs to load card assets. These images let buyers see the branded image of their card.

| **Card brand** | **Image URL**                                                                                                                                                    |
| -------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Amex           | [https://www.paypalobjects.com/fastlane-v1/assets/cc\_amex\_light.81e1.svg](https://www.paypalobjects.com/fastlane-v1/assets/cc_amex_light.81e1.svg)             |
| Diners Club    | [https://www.paypalobjects.com/fastlane-v1/assets/cc\_dinersclub\_light.354d.svg](https://www.paypalobjects.com/fastlane-v1/assets/cc_dinersclub_light.354d.svg) |
| Discover       | [https://www.paypalobjects.com/fastlane-v1/assets/cc\_discover\_light.85a5.svg](https://www.paypalobjects.com/fastlane-v1/assets/cc_discover_light.85a5.svg)     |
| JCB            | [https://www.paypalobjects.com/fastlane-v1/assets/cc\_jcb\_light.6fb4.svg](https://www.paypalobjects.com/fastlane-v1/assets/cc_jcb_light.6fb4.svg)               |
| Mastercard     | [https://www.paypalobjects.com/fastlane-v1/assets/cc\_mastercard\_light.1621.svg](https://www.paypalobjects.com/fastlane-v1/assets/cc_mastercard_light.1621.svg) |
| Union Pay      | [https://www.paypalobjects.com/fastlane-v1/assets/cc\_unionpay\_light.1519.svg](https://www.paypalobjects.com/fastlane-v1/assets/cc_unionpay_light.1519.svg)     |
| Visa           | [https://www.paypalobjects.com/fastlane-v1/assets/cc\_visa\_light.0a3a.svg](https://www.paypalobjects.com/fastlane-v1/assets/cc_visa_light.0a3a.svg)             |

## See also [#see-also]

Related documentation:

> **Info:**
>
> ### Integrate Fastlane [#integrate-fastlane]
>
> Use the ready-made quickstart integration or customize form fields with the flexible integration.

> **Info:**
>
> ### Upgrade to Fastlane [#upgrade-to-fastlane]
>
> Upgrade existing PayPal and card integrations to use Fastlane.

> **Info:**
>
> ### Get started [#get-started]
>
> Set up your development environment to integrate Fastlane.
