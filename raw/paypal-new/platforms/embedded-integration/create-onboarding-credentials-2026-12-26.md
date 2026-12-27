<!-- Source URL: https://developer.paypal.com/platforms/embedded-integration/create-onboarding-credentials.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Create a partner referral URL and client token
description: Call the Partner Referrals and OAuth APIs to get the credentials
  the Partner SDK needs.
---

# Create a partner referral URL and client token (/platforms/embedded-integration/create-onboarding-credentials)



Create the partner referral URL and client token that initialize the Partner SDK before you embed PayPal's merchant onboarding flow.

## Create partner referral URL [#create-partner-referral-url]

Use a valid access token to send a `POST` request to `/v2/customer/partner-referrals`. Include the required request parameters, including `operations`, `products`, `legal_consents`, and `tracking_id`. PayPal returns a URL for merchant onboarding. Use this URL to initialize the SDK.

#### Sample request

```text lineNumbers
curl --location --request POST 'https://api-m.sandbox.paypal.com/v2/customer/partner-referrals' \
--header 'Authorization: Bearer ACCESS_TOKEN' \
--header 'Content-Type: application/json' \
--data-raw '{
    "operations": [
        {
            "operation": "API_INTEGRATION",
            "api_integration_preference": {
                "rest_api_integration": {
                    "integration_method": "SDK",
                    "integration_type": "THIRD_PARTY",
                    "third_party_details": {
                        "signup_mode": "VERIFY_WITH_PAYPAL",
                        "organization": "ORGANIZATION"
                    }
                }
            }
        }
    ],
    "products": [
        "PPCP"
    ],
    "legal_consents": [
        {
            "type": "SHARE_DATA_CONSENT",
            "granted": true
        }
    ],
    "legal_country_code": "US",
    "tracking_id": "TRACKING_ID"
}'
```

#### Sample response

```json lineNumbers
{
  "links": [
    {
      "href": "https://api-m.sandbox.paypal.com/v2/customer/partner-referrals/NDZlMjQ1YTItMGQwNi00ZjlkLWJjNmYtYjcwODNiMWEzOTk0c203SWFJeU9NQ3gvcDEvbUVaS21rWFAvSWdlV1JKWktGRGxPUFA1MEZtUT12Mg==",
      "rel": "self",
      "method": "GET",
      "description": "Read referral data shared by the caller."
    },
    {
      "href": "https://www.sandbox.paypal.com/partnerexp/appEntry?referralToken=ZGY2M2NjN2YtMjFhZi00NzBjLTlmMzMtNGU3NWNjNWM0ZjE4SlVTSEFJRG9vSmQ4QVpQVDFxaFUzbjhNWlBjemhHLy96VWFwNHp3amJkST12Mg==",
      "rel": "action_url",
      "method": "GET",
      "description": "Target WEB REDIRECT URL for the next action. Customer should be redirected to this URL in the browser."
    }
  ]
}
```

## Request and response parameters [#request-and-response-parameters]

Select a tab to view either the required request parameters or the expected response parameters for partner referral creation.

#### Request body parameters

| Parameter name                                                   | Description                                                                                                                                                                            |
| ---------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `operations`<br />                 Required, array               | Operations to perform for the customer while they share their data.<br /><br />                 For embedded integration, set to `API_INTEGRATION` and use the SDK integration method. |
| `operations.operation`<br />                 Required, string    | The operation to enable for the customer. Set to `API_INTEGRATION` to enable the API permissions that integration requires.                                                            |
| `operations.api_integration_preference`<br />object              | The integration details for the partner and customer relationship. Required when operation is `API_INTEGRATION`. Replace `ORGANIZATION` with the value provided by PayPal.             |
| `products`<br />                 Required, array                 | An array of PayPal products to which the partner wants to onboard the customer. Set to `PPCP` for PayPal Complete Payments.                                                            |
| `legal_consents`<br />                 Required, array           | An array of all consents that the partner has received from this merchant. If `SHARE_DATA_CONSENT` is not granted, PayPal does not store customer data.                                |
| `legal_country_code                     string                 ` | The legal country code. For example, `US`.                                                                                                                                             |
| `tracking_id`<br />string                                        | The partner's unique identifier for this merchant in their system.                                                                                                                     |

#### Response parameters

A successful request returns `HTTP 201 Created` with referral data and action links. The response includes:

| Parameter name     | Description                                                                                                                                                                                                                                                                 |
| ------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `links.self`       | A Hypermedia as the Engine of Application State ([HATEOAS](/api/rest/responses#hateoas-links)) self-link. Send a `GET` request to this link to retrieve the referral data and to reinitialize the `action_url`.                                                             |
| `links.action_url` | A HATEOAS self-link. Save this link because you need it to initialize the Partner SDK. The `action_url` expires after one use. To refresh the link, send a `GET` request using either the Partner Payer ID or the `tracking_id` from the original Partner Referral request. |

> **Info:** **Note**: The tables list only a subset of the request and response parameters. For the complete list of request parameters, see the [Partner Referrals v2 API reference](/api/partner-referrals/v2#partner-referrals_create).

> **Info:** **Note**: If you send a `GET` request to `/v2/customer/partner-referrals/{partner_referral_id}`, the response returns the data you submitted for the merchant. The response doesn't include any data that the merchant entered during the [PayPal](https://www.paypal.com/home) onboarding process.

## Create client token [#create-client-token]

The client token is a browser-safe token that authorizes your app to use the Partner SDK. To obtain this token, call PayPal's OAuth API from your server and use the `access_token` from the response to initialize the SDK.

For the server-side call to the `/v1/oauth2/token` endpoint:

* Encode your app credentials (Client ID and Secret) in Base64 format and include them in the Authorization header.
* Include the following data parameters:

  * `grant_type`: Set to `client_credentials` to specify that the app is requesting to exchange the client ID and secret for an access token.
  * `response_type`: Set to `client_token` to request a client-side access token.
  * `domains[]`: Specify the root domains where you use the Partner SDK. Do not include subdomains, wildcards, or protocols.
  * `intent`: Set to `sdk_init` to specify that the request is for Partner SDK initialization.

  Replace `CLIENT_ID` with your client ID and `CLIENT_SECRET` with your client secret in the Authorization header. To get your client ID and secret, see [Get your client credentials](/api/rest).

**Response**: Contains the browser-safe client token in the `access_token` parameter.

#### Request

```text lineNumbers
curl --location --request POST 'https://api-m.sandbox.paypal.com/v1/oauth2/token' \
--header 'Authorization: Basic base64encode(CLIENT_ID:CLIENT_SECRET)' \
--header 'Content-Type: application/x-www-form-urlencoded' \
--data-urlencode 'grant_type=client_credentials' \
--data-urlencode 'response_type=client_token' \
--data-urlencode 'domains[]=example.com' \
--data-urlencode 'intent=sdk_init'
```

#### Response

```text lineNumbers
{
    "scope": "https://www.paypal.com/partner-sdk ..."
    "access_token": "eyJraW...",
    "token_type": "Bearer",
    "app_id": "APP-...",
    "expires_in": 32400,
    "nonce": "2025-..."
}
```

### Important information [#important-information]

**Security and usage:**

* Use a server-side call to generate a `CLIENT_TOKEN`, then pass the token into the Partner SDK.

> **Note:** **Note**: The client token is different from a standard access token. Client tokens are safe for client-side use. Keep access tokens on the server.

**Validation:**

* An HTTP 200 status code indicates a successful request.
* Confirm that the `access_token` value starts with `eyJraW…`, which indicates a client token. If the value starts with `A21_A...`, it is an access token. Don't pass an access token to the client side.

**Token properties:**

* Client tokens expire after 9 hours (`expires_in`: 32400 seconds).
* Use the `access_token` value from the response as the `CLIENT_TOKEN` when initializing the Partner SDK.
