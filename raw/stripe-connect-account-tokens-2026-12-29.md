<!-- Source URL: https://docs.stripe.com/connect/account-tokens -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Handle verification with tokens

Connect platforms can use Stripe.js, the API, or mobile client libraries to securely collect account details from their users.

Before we can enable charges and *payouts* (A payout is the transfer of funds to an external account, usually a bank account, in the form of a deposit) for connected accounts, you must fulfill *Know Your Customer* (KYC) requirements. To do so, provide [identity verification information](https://docs.stripe.com/connect/identity-verification.md) about your accounts to Stripe, which we then verify. You can perform this task with [Account Tokens](https://docs.stripe.com/api/tokens/create_account.md) and [Person Tokens](https://docs.stripe.com/api/tokens/create_person.md). Tokens ensure that personally identifiable information (PII) doesn’t touch your servers, so your integration can operate securely. These tokens also allow Stripe to more accurately detect potential fraud.

You can only use tokens for:

- Legal entity details (information about the business or individual)
- Person details
- Indicating acceptance of the Stripe Connected Account Agreement

You *can’t* use tokens for any other account information, including:

- Configuration settings on the account (for example, payout schedules)
- Non-sensitive information on the account (for example, support URL, support phone number), except for the Accounts v2 properties listed in [Use tokens with Accounts v2](https://docs.stripe.com/connect/account-tokens.md#accounts-v2)
- The country of the connected account

You create tokens using [Stripe.js](https://docs.stripe.com/payments/elements.md), [the API](https://docs.stripe.com/api/tokens.md), or one of the mobile client libraries. The process is effectively the same as tokenizing payment details or external accounts. Your connected account’s information is sent directly to Stripe and exchanged for a token that you can use in `create` and `update` API calls.

In live mode, you must create account and person tokens using a live publishable key. In a sandbox, you can create account and person tokens with secret or publishable keys. Creating these tokens with a secret key in live mode fails with a `token_must_be_created_with_publishable_key` error. These key requirements apply whether you create or update an account or person.

> For Accounts v1, French platforms must use account tokens as an alternative to the agent model for platform [PSD2](https://stripe.com/connect/eu-guide) compliance. Tokens transfer information directly from the user to Stripe. For Accounts v2, see the [token requirements](https://docs.stripe.com/connect/account-tokens.md#accounts-v2).

## Use tokens with Accounts v2 

If you use [Accounts v2](https://docs.stripe.com/connect/accounts-v2.md), create tokens with the [create an account token](https://docs.stripe.com/api/v2/core/account-tokens/create.md) and [create a person token](https://docs.stripe.com/api/v2/core/person-tokens/create.md) endpoints. Pass the account token in the `account_token` parameter when you [create](https://docs.stripe.com/api/v2/core/accounts/create.md) or [update](https://docs.stripe.com/api/v2/core/accounts/update.md) an `Account`, and pass the person token in the `person_token` parameter when you [create](https://docs.stripe.com/api/v2/core/persons/create.md) or [update](https://docs.stripe.com/api/v2/core/persons/update.md) a `Person`.

Platforms based in France must use account tokens to create or update the following connected account properties when the `Account` has the `merchant` configuration or the request adds it:

- `identity`, including its nested properties, except `identity.country`
- `display_name`
- `contact_email`
- `contact_phone`

You can set `identity.country` directly in the request. If you pass any of the other listed parameters directly without a token, the request fails with an `account_token_required` error. If you also include an `account_token`, it fails with a `param_alongside_account_token` error instead.

To create or update a [Person](https://docs.stripe.com/api/v2/core/persons.md) associated with a connected account that has the `merchant` configuration, platforms based in France must use a person token. For platforms in other countries, account and person tokens are optional but recommended.

## Create and use tokens 

Tokens require both client-side and server-side code:

1. Create the HTML form that takes the user’s input.
2. Add JavaScript that sends the form data to Stripe, receives a token in return, and submits that token to your server.
3. Use the token in a server-side Stripe API call.

The following example shows how to use account tokens and person tokens. Both types are required when providing legal entity and person details for companies. If you onboard only individuals, you don’t need person tokens. Instead, create account tokens and pass the [individual](https://docs.stripe.com/api/accounts/object.md#account_object-individual) hash on the `Account` object to provide the required information.

## Create an HTML form

The first step is to create an HTML form that collects the required information for the account and the person. This includes acceptance of the Stripe Connected Account Agreement.

### Collect account and person details 

Create form elements to collect the required information, such as name, address, and anything else [required](https://docs.stripe.com/connect/required-verification-information.md) by the user’s country.

```html
<form class="my-form" action="/create-person" method="post">
  <input type="hidden" name="token-account" id="token-account">
  <input type="hidden" name="token-person" id="token-person">
  <label>
    <span>Business Name</span>
    <input class="inp-company-name">
  </label>
  <fieldset>
    <legend>Business Address</legend>
    <label>
      <span>Street Address Line 1</span>
      <input class="inp-company-street-address1">
    </label>
    <label>
      <span>City</span>
      <input class="inp-company-city">
    </label>
    <label>
      <span>State</span>
      <input class="inp-company-state">
    </label>
    <label>
      <span>Postal Code</span>
      <input class="inp-company-zip">
    </label>
  </fieldset>
  <label>
    <span>Representative First Name</span>
    <input class="inp-person-first-name">
  </label>
  <label>
    <span>Representative Last Name</span>
    <input class="inp-person-last-name">
  </label>
  <fieldset>
    <legend>Representative Address</legend>
    <label>
      <span>Street Address Line 1</span>
      <input class="inp-person-street-address1">
    </label>
    <label>
      <span>City</span>
      <input class="inp-person-city">
    </label>
    <label>
      <span>State</span>
      <input class="inp-person-state">
    </label>
    <label>
      <span>Postal Code</span>
      <input class="inp-person-zip">
    </label>
  </fieldset>
  <button>Submit</button>
</form>
```

### Present the Stripe Connected Account Agreement 

As the platform, you must make clear to your users that processing of payments is provided subject to the [Stripe Connected Account Agreement](https://stripe.com/connect-account/legal). Indicating acceptance of the Stripe Connected Account Agreement is a requirement for using an account token to create a new connected account.

> Only platforms that can [accept the service agreement through the API](https://docs.stripe.com/connect/service-agreement-types.md#accepting-the-correct-agreement) can create Account Tokens that specify [tos_shown_and_accepted](https://docs.stripe.com/api/tokens/create_account.md#create_account_token-account-tos_shown_and_accepted).

We recommend you include language like the following, including links to both our agreement and your terms of service.

#### English

```html
<p>By clicking, you agree to <a href="#">our terms</a> and the <a href="https://stripe.com/connect-account/legal">Stripe Connected Account Agreement</a>.</p>
```

## Add JavaScript

Next, the page needs JavaScript that:

1. Interrupts the form submission.
2. Calls the `stripe.createToken()` method to request account and person tokens.
3. Sends the IDs of the received tokens to your server.

For simplicity, data validation and error handling are omitted in the following code, but remember to add both to your actual integration.

Provide two arguments to the `stripe.createToken()` method:

- The value `account` or `person`, to specify the kind of token to create
- A generic object of information

The `JavaScript` object provided as the second argument needs to parallel the structure of the `Account` or `Person` object you’re tokenizing.

- Account tokens require a top-level [company](https://docs.stripe.com/api/accounts/object.md#account_object-company) or [individual](https://docs.stripe.com/api/accounts/object.md#account_object-individual) property, with an appropriate structure of child properties.
- For person tokens, pass the [Person](https://docs.stripe.com/api/persons/object.md) object’s properties directly. (If you have existing code that wraps them in a `person` property, you don’t have to update it.)

To represent the user’s acceptance of the Stripe Connected Account Agreement, provide a top-level `tos_shown_and_accepted` property with a value of `true` (only account tokens are used for this).

After your client creates the tokens, your server uses them in API calls to create or update the account and person. You can send the token IDs to your server using whatever approach makes sense for your application (for example, an XHR request). For simplicity, this code example stores the token ID in a hidden form input and then submits the form.

```javascript
// Assumes you've already included Stripe.js!
const stripe = Stripe('<<YOUR_PUBLISHABLE_KEY>>');
const myForm = document.querySelector('.my-form');
myForm.addEventListener('submit', handleForm);

async function handleForm(event) {
  event.preventDefault();

  const accountResult = await stripe.createToken('account', {
    business_type: 'company',
    company: {
      name: document.querySelector('.inp-company-name').value,
      address: {
        line1: document.querySelector('.inp-company-street-address1').value,
        city: document.querySelector('.inp-company-city').value,
        state: document.querySelector('.inp-company-state').value,
        postal_code: document.querySelector('.inp-company-zip').value,
      },
    },
    tos_shown_and_accepted: true,
  });

  const personResult = await stripe.createToken('person', {
    first_name: document.querySelector('.inp-person-first-name').value,
    last_name: document.querySelector('.inp-person-last-name').value,
    address: {
      line1: document.querySelector('.inp-person-street-address1').value,
      city: document.querySelector('.inp-person-city').value,
      state: document.querySelector('.inp-person-state').value,
      postal_code: document.querySelector('.inp-person-zip').value,
    },
  });

  if (accountResult.token && personResult.token) {
    document.querySelector('#token-account').value = accountResult.token.id;
    document.querySelector('#token-person').value = personResult.token.id;
    myForm.submit();
  }
}
```

Upon successfully receiving the tokens from Stripe, the JavaScript stores the token IDs in a hidden form input and then submits the form (to your server). The final steps are for your server-side code to use the tokens to create an account and a person.

## Create an account

Use the account token ID to create the account. The country and business type are provided outside the token.

#### With controller properties

```curl
curl https://api.stripe.com/v1/accounts \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "controller[stripe_dashboard][type]=none" \
  -d "controller[fees][payer]=application" \
  -d "controller[losses][payments]=application" \
  -d "controller[requirement_collection]=application" \
  -d country=US \
  -d "capabilities[card_payments][requested]=true" \
  -d "capabilities[transfers][requested]=true" \
  -d "account_token={{ACCOUNT_TOKEN_ID}}"
```

#### With account type

```curl
curl https://api.stripe.com/v1/accounts \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d country=US \
  -d type=custom \
  -d "capabilities[card_payments][requested]=true" \
  -d "capabilities[transfers][requested]=true" \
  -d "account_token={{ACCOUNT_TOKEN_ID}}"
```

When creating an account token, setting `tos_shown_and_accepted` to true automatically populates the `date`, `ip`, and `user_agent` attributes of the `Account` object’s [tos_acceptance](https://docs.stripe.com/api/accounts/object.md#account_object-tos_acceptance) attribute. If you create an account without using an account token, you must provide values for those attributes.

Make sure to note the account ID that’s returned so that you can use it to create `Person` objects for the account.

## Create a person

[Create a person](https://docs.stripe.com/api/persons/create.md) by providing the ID of the person token as the value for the `person_token` parameter (you also need the account ID the person is for). You can use the [requirements](https://docs.stripe.com/api/accounts/object.md#account_object-requirements) hash on the `Account` object to determine what information needs to be collected and from which persons.



```curl
curl https://api.stripe.com/v1/accounts/{{CONNECTED_ACCOUNT_ID}}/persons \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d first_name=Jane \
  -d last_name=Diaz \
  -d "person_token={{PERSON_ID}}"
```

## Create account tokens with the mobile SDKs 

You can also create an account token with our Android or iOS SDKs (mobile only supports account tokens). This is sufficient for creating an individual account, but you must use Stripe.js to create the person token that you need for a company account.

The React Native SDK doesn’t support account or person tokens. To create them from a React Native app, call the [Create an account token](https://docs.stripe.com/api/tokens/create_account.md) and [Create a person token](https://docs.stripe.com/api/tokens/create_person.md) endpoints from the app with your publishable key.

#### iOS

#### Swift

```swift
import UIKit
import StripePayments

let companyParams = STPConnectAccountCompanyParams()
companyParams.name = company.name
companyParams.address = STPConnectAccountAddress()
companyParams.address.line1 = company.address_line_1
companyParams.address.city = company.address_city
companyParams.address.state = company.address_state
companyParams.address.country = company.address_country
companyParams.address.postalCode = company.address_postal_code

guard let accountParams = STPConnectAccountParams(tosShownAndAccepted: true, company: companyParams) else {
  // The TOS was not accepted
  return
}

STPAPIClient.shared.createToken(withConnectAccount: accountParams) { (accountToken, error) in
    if let error = error {
        // display an error to your user
    }
    else {
        // use account token to create a Connect account server-side
    }
}
```

#### Android

#### Java

```java
import com.stripe.android.Stripe;
import com.stripe.android.model.AccountParams;
import com.stripe.android.ApiResultCallback;

Address address = new Address.Builder()
            .setLine1(address_line1)
            .setState(address_state)
            .setCity(address_city)
            .setCountry(address_country)
            .setPostalCode(address_postal_code)
            .build();

AccountParams accountParams = AccountParams.create(
        true,
        new AccountParams.BusinessTypeParams.Company.Builder()
                 .setAddress(address)
                .build()
);

stripe.createAccountToken(accountParams,
        new ApiResultCallback<Token>() {
            @Override
            public void onSuccess(Token token) {
                // use account token to create a Connect account server-side
            }

            @Override
            public void onError(@NotNull Exception e) {
                // display an error to your user
            }
});
```

## Handle a file upload 

When a connected account needs to provide Stripe with a [scan of an identity document](https://docs.stripe.com/connect/handling-api-verification.md#handle-identity-verification) (for example, a passport), include the uploaded [File](https://docs.stripe.com/api/files.md) ID in an account or person token, depending on where the verification requirement appears. The following account token example uploads an individual’s identity document as follows:

1. Interrupts the form submission.
2. If a file was uploaded, sends it to Stripe and receives a [File](https://docs.stripe.com/api/files.md) ID in return.
3. Adds the `File` ID to the individual data for the account token request.
4. Calls the `stripe.createToken()` method to request an account token.
5. Sends the ID of the received account token to your server.

To begin, add a file element to the form. The uploaded file needs to be a color image (smaller than 8,000 pixels by 8,000 pixels), in JPG, PNG, or PDF format, and less than 10MB in size.

```html
<input type="file" id="id-file" name="id-file" accept=".jpeg,.jpg,.png,.pdf">
```

Next, in your JavaScript that handles the form’s submission, send the uploaded file to Stripe. This needs to happen before creating the account token.

```javascript
const data = new FormData();
data.append('file', document.querySelector('#id-file').files[0]);
data.append('purpose', 'identity_document');
const fileResult = await fetch('https://uploads.stripe.com/v1/files', {
  method: 'POST',
  headers: {'Authorization': 'Bearer <<YOUR_PUBLISHABLE_KEY>>'},
  body: data,
});
const fileData = await fileResult.json();
```

Finally, include the returned file ID as the `verification.document.front` value in the generic object provided to the `createToken()` call:

```javascript
const result = await stripe.createToken('account', {
  business_type: 'individual',
  individual: {
    first_name: document.querySelector('.inp-first-name').value,
    last_name: document.querySelector('.inp-last-name').value,
    address: {
      line1: document.querySelector('.inp-street-address1').value,
      city: document.querySelector('.inp-city').value,
      state: document.querySelector('.inp-state').value,
      postal_code: document.querySelector('.inp-zip').value,
    },
    verification: {
      document: {
        front: fileData.id,
      },
    },
  },
  tos_shown_and_accepted: true,
});
```

## Update legal entity and person details 

You can use tokens to update an existing account’s legal entity and person information. In live mode, you must create account and person tokens using a live publishable key. In a sandbox, you can create account and person tokens with secret or publishable keys. Then perform an [update Account](https://docs.stripe.com/api/accounts/update.md) or [update Person](https://docs.stripe.com/api/persons/update.md) call providing the new token ID.

You must create and provide a new token when updating legal entity details previously set using an account token.

```curl
curl https://api.stripe.com/v1/accounts/{{CONNECTED_ACCOUNT_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "account_token={{ACCOUNT_TOKEN_ID}}"
```

### Retrieve legal entity and person details

You can retrieve legal entity and person details after the fact using a [retrieve account](https://docs.stripe.com/api.md#retrieve_account) or [retrieve person](https://docs.stripe.com/api/persons/retrieve.md) call.

When using tokens for updates:

- An existing value is replaced with a new value.
- If no new value is provided, the existing value remains.
- You can’t unset an existing value.
- You can optionally set `tos_shown_and_accepted` to `true` on an account token to record the `date`, `ip`, and `user_agent` attributes of the account’s [tos_acceptance](https://docs.stripe.com/api/accounts/object.md#account_object-tos_acceptance) attribute.
- You can’t directly set `tos_acceptance` details other than `tos_acceptance.service_agreement` (the type of agreement). To record new acceptance details, create an account token with `tos_shown_and_accepted` set to `true`, and use it in the update call.
- You can use an account or person token for an update whether or not a token was originally used when creating the account or person.
- If the account or person was originally created using an account token, you can only update values using another token.

For example, if an account is created with a token containing only a name and date of birth, you’d create a subsequent token containing only the address information, and then perform an update account call to add the address details to the account.

## Remove legal entity and person details 

To clear any legal entity or person details or to explicitly set a value as null, pass an empty string in an [update Account](https://docs.stripe.com/api/accounts/update.md) or [update Person](https://docs.stripe.com/api/persons/update.md) call. Use an update call, not a token, even if you originally used a token. You can assign empty strings only to optional attributes (for example, the second line of an address). You can’t assign them to any required attributes.

## See also

- [Identity verification for connected accounts](https://docs.stripe.com/connect/identity-verification.md)
- [Payouts to connected accounts](https://docs.stripe.com/connect/manage-connected-account-payouts.md)
