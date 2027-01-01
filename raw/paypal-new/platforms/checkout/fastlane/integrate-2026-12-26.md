<!-- Source URL: https://developer.paypal.com/platforms/checkout/fastlane/integrate.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Integrate Fastlane
description: Initialize the SDK, capture the buyer's email address, authenticate
  Fastlane members, collect payment details, and complete the order on your
  server.
badges:
  - type: neutral
    text: JavaScript SDK v5
---

# Integrate Fastlane (/platforms/checkout/fastlane/integrate)



Complete the steps in this guide to add Fastlane to your checkout.

Fastlane is PayPal's quick guest checkout solution. It securely saves and retrieves payment and shipping information for Fastlane members. Fastlane members enter their email and receive prefilled checkout forms.

## Availability [#availability]

Fastlane is available for desktop and mobile web in the following countries and territories.

<CountryAvailabilityCheck
  regions="[
  {
    name: &#x22;Americas&#x22;,
    countries: [&#x22;Canada (CA)&#x22;, &#x22;United States (US)&#x22;],
  },
  {
    name: &#x22;Asia&#x22;,
    countries: [
      &#x22;China (CN)&#x22;,
      &#x22;Hong Kong (HK)&#x22;,
      &#x22;Malaysia (MY)&#x22;,
      &#x22;Singapore (SG)&#x22;,
    ],
  },
  {
    name: &#x22;Europe&#x22;,
    countries: [
      &#x22;Andorra (AD)&#x22;,
      &#x22;Austria (AT)&#x22;,
      &#x22;Belgium (BE)&#x22;,
      &#x22;Bulgaria (BG)&#x22;,
      &#x22;Croatia (HR)&#x22;,
      &#x22;Cyprus (CY)&#x22;,
      &#x22;Czech Republic (CZ)&#x22;,
      &#x22;Denmark (DK)&#x22;,
      &#x22;Estonia (EE)&#x22;,
      &#x22;Finland (FI)&#x22;,
      &#x22;France (FR)&#x22;,
      &#x22;Germany (DE)&#x22;,
      &#x22;Greece (GR)&#x22;,
      &#x22;Hungary (HU)&#x22;,
      &#x22;Iceland (IS)&#x22;,
      &#x22;Ireland (IE)&#x22;,
      &#x22;Italy (IT)&#x22;,
      &#x22;Latvia (LV)&#x22;,
      &#x22;Liechtenstein (LI)&#x22;,
      &#x22;Lithuania (LT)&#x22;,
      &#x22;Luxembourg (LU)&#x22;,
      &#x22;Malta (MT)&#x22;,
      &#x22;Monaco (MC)&#x22;,
      &#x22;Netherlands (NL)&#x22;,
      &#x22;Norway (NO)&#x22;,
      &#x22;Portugal (PT)&#x22;,
      &#x22;Romania (RO)&#x22;,
      &#x22;San Marino (SM)&#x22;,
      &#x22;Slovakia (SK)&#x22;,
      &#x22;Slovenia (SI)&#x22;,
      &#x22;Spain (ES)&#x22;,
      &#x22;Sweden (SE)&#x22;,
      &#x22;Switzerland (CH)&#x22;,
      &#x22;United Kingdom (GB)&#x22;,
    ],
  },
  {
    name: &#x22;Oceania&#x22;,
    countries: [&#x22;Australia (AU)&#x22;, &#x22;New Zealand (NZ)&#x22;],
  },
]"
/>

## Prerequisites [#prerequisites]

* If you process payments on legacy PayPal APIs, [upgrade to Orders v2](/api/orders/v2).
* Complete the steps in [Get started with Fastlane](/platforms/checkout/fastlane/getstarted/).
* You must process card payments with PayPal.
* You must present PayPal as a payment option alongside a field for Fastlane email collection. Email collection is the first step in Fastlane checkout.
* You must collect a billing address during checkout.

## 1. Integrate front-end [#1-integrate-front-end]

Set up your client side to integrate Fastlane.

### 1. Initialize SDK and Fastlane [#1-initialize-sdk-and-fastlane]

Initialize the SDK with the following script tag on your HTML page.

```html lineNumbers
<script>
  src="https://www.paypal.com/sdk/js?client-id=<CLIENT_ID>&components=buttons,fastlane"
  data-sdk-client-token="<SDK_CLIENT_TOKEN>"
</script>
```

Initialize Fastlane with a call to `paypal.Fastlane`. Pass a configuration object during initialization.

The following fields are required to initialize the SDK:

* `client-id`
* `data-sdk-client-token` from [setting up your server](/platforms/checkout/fastlane/getstarted/#link-setup).

#### Initialize Fastlane component [#initialize-fastlane-component]

```javascript lineNumbers
// instantiates the Fastlane module
const fastlane = await window.paypal.Fastlane({
  FastlanePaymentComponent, // used for quick start integration
  FastlaneCardComponent, // used for flexible integration
  FastlaneWatermarkComponent
// For more details about available options parameters, see the Reference section.
});

// Convenience parameters for calling later on
const { identity, profile } = fastlane;
```

#### Specify locale [#specify-locale]

Specify the language for the Fastlane components. After you initialize the `Fastlane` component, set the locale.

```javascript lineNumbers
fastlane.setLocale("en_us"); // en_us is the default value
```

Fastlane supports the following languages:

* `en_us` - English, default
* `es_us` - Spanish
* `fr_us` - French
* `zh_us` - Mandarin

### 2. Capture user email address [#2-capture-user-email-address]

> **Info:** PayPal is a data controller and business under the California Consumer Privacy Act. You'll be sharing consumer's email addresses with PayPal. We recommend you make PayPal known to your consumers by leveraging our SDK to render the "Powered by Fastlane" logo and information tooltip. If you have any questions about this feature or your compliance with data protection laws, consult your legal advisors.

Render your own email field to capture the buyer's email address.

Because you share the email address with PayPal, inform the buyer. Display the Fastlane watermark below the email field.

After you collect the email address, PayPal determines whether the email is associated with a Fastlane profile or belongs to a PayPal member. Use the following code to look up the buyer's email.

```javascript lineNumbers
const {
  customerContextId
} = await identity.lookupCustomerByEmail( /* email address */ );
```

#### Authenticate profile with one-time password [#authenticate-profile-with-one-time-password]

If the buyer has a Fastlane profile, they must authenticate before Fastlane retrieves their saved payment and address information. The buyer enters a one-time password sent to their registered mobile number.

Use the following code to trigger the authentication flow and handle the response:

> **Info:** Note: The following code sets a variable called `renderFastlaneMemberExperience` to simplify the conditional logic. You can use this variable or another method in your implementation.

```javascript lineNumbers
const {
  customerContextId
} = await identity.lookupCustomerByEmail(document.getElementById("email").value);

//this variable  will turn to True if user authenticates successfully with OTP
//will remain False by default

 let renderFastlaneMemberExperience = false;

if (customerContextId) {
  // Email is associated with a Fastlane member or a PayPal member,
  // send customerContextId to trigger the authentication flow.
  const {
    authenticationState,
    profileData
  } = await identity.triggerAuthenticationFlow(customerContextId);

  if (authenticationState === "succeeded") {
    // Fastlane member successfully authenticated themselves
    // profileData contains their profile details

    renderFastlaneMemberExperience = true;

    const name = profileData.name;
    const shippingAddress = profileData.shippingAddress;
    const card = profileData.card;
} else {
  // Member failed or canceled authentication. Treat them as a guest payer
  renderFastlaneMemberExperience = false;
  }
} else {
  // No profile found with this email address. This is a guest payer
  renderFastlaneMemberExperience = false;
}
```

The `triggerAuthenticationFlow()` method returns an `AuthenticatedCustomerResult` object. Use the `authenticationState` property in the `AuthenticatedCustomerResult` object to check whether the buyer authenticated.

On authentication:

* Fastlane returns the member's card details and default shipping address in the `profileData` object.
* The `renderFastlaneMemberExperience` is set to `True`.

If a buyer fails or declines to authenticate, render the same experience as you would for a guest buyer.

### 3. Render shipping address [#3-render-shipping-address]

This step isn't required for:

* Fastlane members without a shipping address.
* Fastlane members with a shipping address in a region you don't support.
* Guest buyers.

For Fastlane members with a shipping address, render the following:

* Shipping address returned from profile data on authentication.
* Fastlane watermark.
* Fastlane by PayPal logo.
* Change address button that calls `showShippingAddressSelector()` so the buyer can change or add an address.

If the buyer adds a new address to their Fastlane profile, send the new address in the Orders v2 server-side request.

The following code renders a shipping address for Fastlane members and guest buyers:

```javascript lineNumbers
// Code to execute when a user clicks on changeAddressButton
if (renderFastlaneMemberExperience) {
  if (profileData.shippingAddress) {
    // Render shipping address from the profile
    const {
      selectedAddress,
      selectionChanged
    } = await profile.showShippingAddressSelector();
    if (selectionChanged) {
      // selectedAddress contains the new address
    } else {
      // Selection modal was dismissed without selection
    }
  } else {
    // Render your shipping address form
  }
} else {
  // Render your shipping address form
}
```

### 4. Accept payments [#4-accept-payments]

Fastlane offers two integration patterns to accept payments: quick start and flexible.

#### Quick start [#quick-start]

The quick start payment integration loads a prebuilt template form to collect payments, which requires less integration effort. It's also compliant with the Payment Card Industry Data Security Standard, so PayPal handles buyer payment information securely.

The prebuilt payment UI component automatically renders the following:

1. Selected card for the Fastlane member.
2. "Change card" link that lets buyers change the selection or add a new card.
3. Card fields for guest buyers or for Fastlane members who don't have a card in their profile.
4. Billing address fields.

##### Add the Fastlane button [#add-the-fastlane-button]

```html lineNumbers
<!-- Div container for the Payment Component -->
<div id="payment-container"></div>
<!-- Submit Button -->
<button id="submit-button">Submit Order</button>
```

##### Collect shipping address and prefill phone field [#collect-shipping-address-and-prefill-phone-field]

```javascript lineNumbers
const shippingAddress = {
  firstName: "Jen",
  lastName: "Smith",
  company: "Braintree",
  streetAddress: "1 E 1st St",
  extendedAddress: "5th Floor",
  locality: "Bartlett",
  region: "IL", // must be sent in 2-letter format
  postalCode: "60103",
  countryCodeAlpha2: "US",
  phoneNumber: "14155551212"
}

const options = {
  fields: {
    phoneNumber: {
      // Example of how to prefill the phone number field in the FastlanePaymentComponent
      prefill: "4026607986"
    }
  },
  styles: {
    root: {   //specify styles here
      backgroundColorPrimary: "#ffffff"
    }
  }
};

const fastlanePaymentComponent = await fastlane.FastlanePaymentComponent({
    options,
    shippingAddress
  });
  await fastlanePaymentComponent.render("#payment-container");

// event listener when the user clicks to place the order
const submitButton = document.getElementById("submit-button");
submitButton.addEventListener("click", async ()=> {
  const { id } = await fastlanePaymentComponent.getPaymentToken();

  // Send the paymentToken and previously captured device data to server
  // to complete checkout
});
```

After you receive the `paymentTokenId` from the `paymentToken` object, send the `paymentTokenId` to your server to create a transaction with it.

For more information on the options you can pass to the functions in the previous code sample, see [Customize your integration](/platforms/checkout/fastlane/reference/#link-customizeyourintegration).

##### Render watermark [#render-watermark]

When you display the card from the buyer's Fastlane profile, you must inform the buyer by displaying the Fastlane watermark below the card.

To improve the buyer experience, preload the watermark asset by adding the following code to the `<head>` section of the page:

```html lineNumbers
<link rel="preload" href="https://www.paypalobjects.com/fastlane-v1/assets/fastlane-with-tooltip_en_sm_light.0808.svg" as="image" type="image/avif" />
<link rel="preload" href="https://www.paypalobjects.com/fastlane-v1/assets/fastlane_en_sm_light" />
```

#### Flexible [#flexible]

The flexible payment integration lets you customize and style the payment page to match your website. You can customize how you render:

* The shipping address and payment method fields for guest buyers.
* The shipping address and payment method fields for Fastlane members.

#### Integration requirements [#integration-requirements]

Vary your integration for each use case.

For Fastlane members with a stored card, render the following:

* The selected card from the `profile` object
* The Fastlane watermark
* The change card button that calls `showCardSelector()`

For Fastlane members with no card, an unsupported card, and guest buyers, render the following:

* The `FastlaneCardComponent` to accept new card information.
* A form to capture the buyer's billing address.

Pass the billing address and cardholder name in the `getPaymentToken()` method. Include the billing address in the request.

If the `cardholderName` field is disabled in your checkout process, it must still be sent in the `getPaymentToken()` request.

```javascript lineNumbers
const name = profileData.name;
const shippingAddress = profileData.shippingAddress;
const card = profileData.card;

var selectedCardForCheckout = card;

if (memberAuthenticatedSuccessfully && card) {
    // render the card here
    // render Fastlane watermark
    // render a change button and call `profile.showCardSelector()` when it is clicked
} else {
  // User is a guest, failed to authenticate or does not have a card in the profile.
  // render the card fields

    const fastlaneCardComponentOptions = {
    fields: {
      phoneNumber: {
        // Example of how to prefill the phone number field in the FastlaneCardComponent
        prefill: "4026607986"
      },
      cardholderName: {
        //Example of enabling and prefilling the cardholder name field
        prefill: "John Doe",
        enabled: true
      }
    },
    styles: {
      root: {   //specify styles here
        backgroundColorPrimary: "#ffffff"
      }
    }
  };
  const fastlaneCardComponent = await fastlane.FastlaneCardComponent(
    fastlaneCardComponentOptions
  );
  fastlaneCardComponent.render("#card-container");
}

// Handle changes to the card selection
const changeCardButton = document.getElementById("change-card-button");
changeCardButton.addEventListener("click", async ()=> {
  const { selectionChanged, selectedCard } = await profile.showCardSelector();
  if (selectionChanged) {
    // selectedCard contains the new card
    // selectedCard.id contains the paymentToken
    // selectedCard.paymentSource.card contains more details such as last 4 card dits

    selectedCardForCheckout = selectedCard

    // re-render the selected card UI if required
  } else {
    // selection modal was dismissed without selection
  }
});

// Handle form submission
const submitButton = document.getElementById("submit-button");
submitButton.addEventListener("click", async ()=> {
  var paymentToken = null;
  // if the card component is rendered, pass the billing address and get the payment token
  if (selectedCardForCheckout) {
    paymentToken = selectedCardForCheckout.id;
  } else {
    paymentToken = await fastlaneCardComponent.getPaymentToken({
      billingAddress: {
        addressLine1: "2211 North 1st St",
        adminArea1: "CA",
        adminArea2: "San Jose",
        postalCode: "95131",
        countryCode: "US"
      }
    });
  }

  // Send the paymentToken ID and previously captured device data to server
  // to complete checkout
});
```

##### Render watermark [#render-watermark-1]

When you display the card from the buyer's Fastlane profile, you must inform the buyer by displaying the Fastlane watermark below the card.

To improve the buyer experience, preload the watermark asset by adding the following code to the `<head>` section of the page:

```html lineNumbers
<link rel="preload" href="https://www.paypalobjects.com/fastlane-v1/assets/fastlane-with-tooltip_en_sm_light.0808.svg" as="image" type="image/avif" />
<link rel="preload" href="https://www.paypalobjects.com/fastlane-v1/assets/fastlane_en_sm_light" />
```

##### Display watermark with info icon [#display-watermark-with-info-icon]

The image tag in the watermark container div lets the watermark render instantly.

#### HTML

```html lineNumbers
<!-- add a div where the watermark will render -->
<div id="watermark-container">
  <img src="https://www.paypalobjects.com/fastlane-v1/assets/fastlane-with-tooltip_en_sm_light.0808.svg" />
</div>
```

#### JavaScript

```javascript lineNumbers
const fastlaneWatermark = (await fastlane.FastlaneWatermarkComponent({
    includeAdditionalInfo: true
  })).render("#watermark-container");
```

#### ImageURL

```text lineNumbers
https://www.paypalobjects.com/fastlane-v1/assets/fastlane-with-tooltip_en_sm_light.0808.svg
```

##### Display watermark without info icon [#display-watermark-without-info-icon]

The image tag in the watermark container div lets the watermark render instantly.

The Watermark component adds the mouse-over tooltip to the image when it finishes loading. After it loads, the information appears when the buyer hovers over the **i** icon.

[Load card assets](/platforms/checkout/fastlane/reference/#load-card-assets) for the selected card so that the buyer can see their card brand.

#### HTML

```html lineNumbers
<!-- add a div where the watermark will render -->
<div id="watermark-container">
  <img src="https://www.paypalobjects.com/fastlane-v1/assets/fastlane_en_sm_light.0296.svg" />
</div>
```

#### JavaScript

```javascript lineNumbers
const fastlaneWatermark = (await fastlane.FastlaneWatermarkComponent({
    includeAdditionalInfo: true
  })).render("#watermark-container");
```

#### ImageURL

```text lineNumbers
https://www.paypalobjects.com/fastlane-v1/assets/fastlane_en_sm_light.0296.svg
```

## 2. Integrate back end [#2-integrate-back-end]

### 1. Create order [#1-create-order]

On your server, create an order by calling the Orders API and passing the single-use token, the item details, and the shipping address.

Provide detailed item descriptions and product images for each item to:

* Create a better buyer experience for email communications.
* Streamline any potential dispute resolution.

#### Direct capture Orders API checkout with shipping [#direct-capture-orders-api-checkout-with-shipping]

```bash lineNumbers
curl -v -k -X POST 'https://api-m.sandbox.paypal.com/v2/checkout/orders' \
 -H 'PayPal-Request-Id: UNIQUE_ID' \
 -H 'PayPal-Partner-Attribution-ID: BN-CODE' \
 -H 'PayPal-Auth-Assertion: AUTH-ASSERTION-TOKEN' \
 -H 'Authorization: Bearer PAYPAL_ACCESS_TOKEN' \
 -H 'Content-Type: application/json' \
 -H 'PayPal-Client-Metadata-Id: <CM_ID>' \
 -d '{
  "intent": "CAPTURE",
  "payment_source": {
    "card": {
      "single_use_token": "1h371660pr490622k" //paymentToken from the client
    }
  },
  "purchase_units": [
    {
      "amount": {
        "currency_code": "USD",
        "value": "50.00",
        "breakdown": {
          "item_total": {
            "currency_code": "USD",
            "value": "40.00"
          },
          "shipping": {
            "currency_code": "USD",
            "value": "10.00"
          }
        }
      },
      "items": [
        {
          "name": "Coffee",
          "description": "1 lb Kona Island Beans",
          "sku": "sku03",
          "unit_amount": {
            "currency_code": "USD",
            "value": "40.00"
          },
          "quantity": "1",
          "category": "PHYSICAL_GOODS",
          "image_url": "https://example.com/static/images/items/1/kona_coffee_beans.jpg",
          "url": "https://example.com/items/1/kona_coffee_beans",
          "upc": {
            "type": "UPC-A",
            "code": "987654321015"
          }
        }
      ],
      "shipping": {
        "type": "SHIPPING",
        "name": {
          "full_name": "Lawrence David"
        },
        "address": {
          "address_line_1": "585 Moreno Ave",
          "admin_area_2": "Los Angeles",
          "admin_area_1": "CA", //must be sent in 2-letter format
          "postal_code": "90049",
          "country_code": "US"
        },
        "phone_number": {
          "country_code": "1",
          "national_number": "5555555555"
        }
      }
    }
  ]
}'
```

### Special use cases [#special-use-cases]

**Store pick-up**: If the buyer picks up the item from a storefront, modify the shipping type parameter in the call and make sure the [shipping method](/api/orders/v2#orders_create!path=purchase_units/shipping\&t=request) is set to `PICKUP_IN_STORE`. This setting prevents PayPal from creating buyer profiles with the address of your store as the shipping address.

**Vaulting**: You can save a payment method with or without a transaction.

* **Vault with transaction:** If you want to save the `paymentToken` returned by the Fastlane SDK at the time of transaction, you can do so only when using the [`store_in_vault`](/api/orders/v2#orders_create!path=payment_source/card/attributes/vault\&t=request) attribute in the request to `/v2/orders` on your server. This returns a payment token, which can be vaulted before or after a transaction and used for future transactions. See the [Orders v2 documentation](/api/orders/v2#orders_create!path=payment_source/card/attributes/vault/store_in_vault\&t=request) for more details.
* **Vault without transaction:** If you want to save the `paymentToken` returned by the Fastlane SDK without completing the transaction, PayPal generates the payment token but doesn't create a Fastlane profile for the buyer. PayPal creates a Fastlane profile for vaulting buyers only if they also complete a transaction during checkout.

## 3. Test integration [#3-test-integration]

Test your integration for guest buyers and Fastlane members, with and without the consent toggle on. Testing varies by integration type: quick start or flexible.

### Quick start [#quick-start-1]

#### Guest payers [#guest-payers]

Guest buyers enter an email not associated with a PayPal account or Fastlane profile. Before you test the guest buyer flow, make sure you have the following:

* **New email address**: Provide a new email address not associated with a sandbox Fastlane account.
* **Opt-in toggle on**: Go through the checkout process with one of the test card numbers. Make sure the opt-in toggle is on.
* **Phone number for sandbox**: Enter any valid phone number. Make sure to pass a valid area code and prefix. PayPal doesn't create a Fastlane profile if you pass an invalid number such as `111-111-1111`. No SMS is sent in sandbox mode.

When you complete the transaction with the consent toggle on, PayPal creates a Fastlane profile. Use that profile to test transactions as a Fastlane member.

##### Guest opts out of Fastlane [#guest-opts-out-of-fastlane]

| User flow                                                                                                                                  | Result                                                             |
| ------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------ |
| The `FastlanePaymentComponent` renders card fields and the consent toggle. The buyer turns the consent toggle off and completes the order. | The payment succeeds and PayPal doesn't create a Fastlane profile. |

##### Guest opts in to Fastlane [#guest-opts-in-to-fastlane]

| User flow                                                                                                                            | Result                                                                                      |
| ------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------- |
| The `FastlanePaymentComponent` renders card fields and the consent toggle. The buyer completes the order with the consent toggle on. | The payment succeeds and PayPal creates a Fastlane profile for the email the guest entered. |

#### Member testing [#member-testing]

A Fastlane member enters a recognized email at checkout.

* **A Fastlane member profile**: Go through the previous step and register a new Fastlane account. Save the email address you used to create the account so you can use it for additional testing.
* **One-time password for testing**: When the authentication modal prompts you for a one-time password, use `111111` to trigger a successful authentication and any other 6-digit number to simulate a failed authentication.

> **Info:** Note: Test the buyer's ability to update the addresses and cards associated with their profile.

| Scenario                                    | User flow                                                                                                                                                                                                                                                                     | Result                                                                                                       |
| ------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Happy path                                  | The one-time password (OTP) flow is triggered to authenticate the buyer.The buyer's shipping address and card information are populated after OTP entry.                                                                                                                      | The buyer completes the order.                                                                               |
| OTP failed or canceled                      | The OTP flow is triggered to authenticate the buyer.Cancel the OTP by exiting or entering an incorrect code.                                                                                                                                                                  | The `FastlanePaymentComponent` renders the card fields with no consent toggle.The buyer completes the order. |
| New address                                 | The OTP flow is triggered to authenticate the buyer.The buyer's shipping address and card information are populated after OTP entry.Select the change address link to open the address selector UI.Select Add new address and enter a new address in the address selector UI. | The buyer completes the order.A new address is added to the buyer's Fastlane profile.                        |
| New card                                    | The OTP flow is triggered to authenticate the buyer.The buyer's shipping address and card information are populated after OTP entry.Select the change card link to open the card selector UI.Select Add new card and enter a new card in the card selector UI.                | The buyer completes the order.A new card is added to the buyer's Fastlane profile.                           |
| Change address                              | The OTP flow is triggered to authenticate the buyer.The buyer's shipping address and card information are populated after OTP entry.Select the change address link to open the address selector UI with `showAddressSelector()`.Select another address from the list.         | The buyer completes the order with the changed address.                                                      |
| Change card                                 | The OTP flow is triggered to authenticate the buyer.The buyer's shipping address and card information are populated after OTP entry.Select the change card link to open the card selector UI with `showCardSelector()`.Select another card from the list.                     | The buyer completes the order with the selected card.                                                        |
| No card or unsupported card                 | The OTP flow is triggered to authenticate the buyer.The buyer's shipping address and card information are populated after OTP entry.The payment component renders card fields to capture a new card.                                                                          | The buyer completes the order.A new card is added to the buyer's Fastlane profile.                           |
| No address or address in unsupported region | The OTP flow is triggered to authenticate the buyer.The buyer's shipping address and card information are populated after OTP entry.The payment component renders card fields to capture a new card.                                                                          | The buyer completes the order.A new shipping address is added to the buyer's Fastlane profile.               |

#### PayPal member testing [#paypal-member-testing]

PayPal members who choose not to save their profile are treated as guest buyers.

PayPal members who choose to save their profile are treated as returning Fastlane members for future transactions.

PayPal members don't require additional handling in your integration because the PayPal client SDK handles this use case in the following ways:

* After you call the `lookupCustomerByEmail` method, PayPal returns a `customerContextId` as if the buyer were a Fastlane member.
* When you call the `triggerAuthenticationFlow` method, the SDK displays a call to action that explains the buyer can create a Fastlane profile populated with information from their PayPal account with one click.
* If the buyer clicks yes, PayPal returns `profileData` exactly as it does for a Fastlane member.
* If the buyer closes the dialog, PayPal returns an empty `profileData` object. Handle this as you would any Fastlane guest member.

#### Card numbers for testing [#card-numbers-for-testing]

Use the following test card numbers for sandbox transactions:

| Brand            | Card number         |
| ---------------- | ------------------- |
| Visa             | 4005 5192 0000 0004 |
| Visa             | 4012 0000 3333 0026 |
| Visa             | 4012 0000 7777 7777 |
| Mastercard       | 5555 5555 5555 4444 |
| American Express | 3782 822463 10005   |

### Flexible [#flexible-1]

#### Guest payers [#guest-payers-1]

Guest buyers enter an email not associated with a PayPal account or Fastlane profile. Before you test the guest buyer flow, make sure you have the following:

* **New email address**: Provide a new email address not associated with a sandbox Fastlane account.
* **Opt-in toggle on**: Go through the checkout process with one of the test card numbers. Make sure the opt-in toggle is on.
* **Phone number for sandbox**: Enter any valid phone number. No SMS is sent in sandbox mode.

When you complete the transaction with the consent toggle on, PayPal creates a Fastlane profile. Use that profile to test transactions as a Fastlane member.

##### Guest opts out of Fastlane [#guest-opts-out-of-fastlane-1]

| User flow                                                                                                                                                                     | Result                                                             |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Shipping address fields are rendered. The `FastlaneCardComponent` renders card fields and the consent toggle. The buyer turns the consent toggle off and completes the order. | The payment succeeds and PayPal doesn't create a Fastlane profile. |

##### Guest opts in to Fastlane [#guest-opts-in-to-fastlane-1]

| User flow                                                                                                                                                                    | Result                                                                                      |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| Shipping address fields are rendered. The `FastlaneCardComponent` renders card fields and the consent toggle. The buyer turns the consent toggle on and completes the order. | The payment succeeds and PayPal creates a Fastlane profile for the email the guest entered. |

#### Member testing [#member-testing-1]

A Fastlane member enters a recognized email at checkout.

| Scenario                                    | User flow                                                                                                                                                                                                                                                                                                        | Result                                                                                                    |
| ------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------- |
| Happy path                                  | The one-time password (OTP) flow is triggered to authenticate the buyer.The buyer's shipping address and card information are populated after OTP entry.                                                                                                                                                         | The buyer completes the order.                                                                            |
| OTP failed or canceled                      | The OTP flow is triggered to authenticate the buyer.Cancel the OTP by exiting or entering an incorrect code.                                                                                                                                                                                                     | The `FastlaneCardComponent` renders the card fields with no consent toggle.The buyer completes the order. |
| New address                                 | The OTP flow is triggered to authenticate the buyer.The buyer's shipping address and card information are populated after OTP entry.Select the change address link to open the address selector UI.Select Add new address and enter a new address in the address selector UI.                                    | The buyer completes the order.A new address is added to the buyer's Fastlane profile.                     |
| New card                                    | The OTP flow is triggered to authenticate the buyer.The buyer's shipping address and card information are populated after OTP entry.Select the change card link to open the card selector UI.Select Add new card and enter a new card in the card selector UI.                                                   | The buyer completes the order.A new card is added to the buyer's Fastlane profile.                        |
| Change address                              | The OTP flow is triggered to authenticate the buyer.The buyer's shipping address and card information are populated after OTP entry.Select the change address link to open the address selector UI with `showAddressSelector()`.Select another address from the list.                                            | The buyer completes the order with the changed address.                                                   |
| Change card                                 | The OTP flow is triggered to authenticate the buyer.The buyer's shipping address and card information are populated after OTP entry.Select the change card link to open the card selector UI with `showCardSelector()`.Select another card from the list.                                                        | The buyer completes the order with the selected card.                                                     |
| No card or unsupported card                 | The OTP flow is triggered to authenticate the buyer.After OTP entry, no card information is present on the returned profile object.Shipping address information is rendered based on the returned profile object.`FastlaneCardComponent` is rendered to collect new card information.No consent toggle is shown. | The buyer completes the order.A new card is added to the buyer's Fastlane profile.                        |
| No address or address in unsupported region | The OTP flow is triggered to authenticate the buyer.After OTP entry, no shipping address information is present on the returned profile object.Render card information based on the returned profile object.Render the address collection form.Enter a new address.                                              | The buyer completes the order.A new shipping address is added to the buyer's Fastlane profile.            |

#### PayPal member testing [#paypal-member-testing-1]

PayPal members who choose not to save their profile are treated as guest buyers.

PayPal members who choose to save their profile are treated as returning Fastlane members for future transactions.

PayPal members don't require additional handling in your integration because the PayPal client SDK handles this use case in the following ways:

* After you call the `lookupCustomerByEmail` method, PayPal returns a `customerContextId` as if the buyer were a Fastlane member.
* When you call the `triggerAuthenticationFlow` method, the SDK displays a call to action that explains the buyer can create a Fastlane profile populated with information from their PayPal account with one click.
* If the buyer clicks yes, PayPal returns `profileData` exactly as it does for a Fastlane member.
* If the buyer closes the dialog, PayPal returns an empty `profileData` object. Handle this as you would any Fastlane guest member.

Use the following test card numbers for sandbox transactions:

| Brand            | Card number         |
| ---------------- | ------------------- |
| Visa             | 4005 5192 0000 0004 |
| Visa             | 4012 0000 3333 0026 |
| Visa             | 4012 0000 7777 7777 |
| Mastercard       | 5555 5555 5555 4444 |
| American Express | 3782 822463 10005   |

## 4. Go live [#4-go-live]

If you meet the requirements for accepting card payments with Fastlane on your business account, review [Move your app to production](/api/rest/production/) to test and go live.

If this is your first time testing in a live environment, complete the following steps:

* Log into the [PayPal Developer Dashboard](/dashboard/) with your PayPal Business account.
* Complete [production onboarding](https://www.paypal.com/bizsignup/entry?_ga=1.171321763.248280996.1670866755) so you can process card payments with your live PayPal business account.

Select **Advanced Credit and Debit Card Payments** on your REST app. PayPal signs up the merchant for advanced credit and debit after onboarding through the Partner Referral API.

## Next step [#next-step]

Optionally customize your Fastlane integration.

> **Info:**
>
> ### Fastlane reference [#fastlane-reference]
>
> Find troubleshooting, FAQs, and customization options for your integration.
