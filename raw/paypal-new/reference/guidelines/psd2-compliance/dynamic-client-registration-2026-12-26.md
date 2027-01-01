<!-- Source URL: https://developer.paypal.com/reference/guidelines/psd2-compliance/dynamic-client-registration.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Register an application with dynamic client registration
description: Register a third-party provider application with PayPal
  programmatically and retrieve its registration details.
---

# Register an application with dynamic client registration (/reference/guidelines/psd2-compliance/dynamic-client-registration)



Register your application with PayPal programmatically using dynamic client registration (DCR).

The UK Open Banking regulations and the Financial Conduct Authority (FCA) require Account Servicing Payment Service Providers (ASPSPs), such as PayPal, to provide secure API access to regulated third-party providers (TPPs). The [DCR specification](https://openbankinguk.github.io/dcr-docs-pub/v3.3/dynamic-client-registration.html) is a key part of this regulatory framework and is the standard method for creating OAuth clients in the Open Banking ecosystem.

> **Note:** **Note**: While the Payment Services Directive (PSD2) does not require DCR, ASPSPs can use DCR to onboard TPP applications.

With DCR, TPPs can register their applications with PayPal programmatically through an automated, secure process and obtain OAuth client credentials to access Open Banking APIs. This process replaces manual onboarding and limits interaction with sensitive financial data to authorized, certified TPPs. It also supports compliance with regulatory and security requirements.

> **Note:** **Note**: TPPs can also [manually register their applications](https://www.paypal.com/partnerexp/tppLanding) with PayPal.

## Key terms [#key-terms]

**Financial Conduct Authority (FCA)**: The UK regulatory authority responsible for authorizing TPPs, supervising ASPSPs, and enforcing compliance with Open Banking rules.

**Mutual TLS (mTLS)**: A communication protocol in which both the client and the server authenticate each other using digital certificates before data exchange.

**Open Banking Website Authentication Certificate (OBWAC)**: A digital certificate issued by the Open Banking Directory, which is managed by the Open Banking Implementation Entity (OBIE). TPPs use OBWAC to secure web-based authentication and authorization flows in UK Open Banking. The certificate verifies that redirects to TPP websites are secure and trusted.

**Software Statement Assertion (SSA)**: A digitally signed JSON Web Token (JWT) issued by the Open Banking Directory. It contains details about the TPP's identity and its application, represented as claims within the JWT payload.

## Prerequisites [#prerequisites]

Before you register your TPP application with PayPal, obtain the following from OBIE:

* OBWAC
* SSA

## Onboard your application [#onboard-your-application]

[Register your application](#register-your-application) to obtain the OAuth client credentials. After application registration, you can [retrieve your application registration details](#retrieve-your-application-registration-details) to verify the registration.

All API requests to PayPal need to use the mTLS connection established with your OBWAC.

### Register your application [#register-your-application]

To register your application:

1. Prepare the registration request:

   1\. Pass the OBWAC in the `pp_client_cert` header parameter.

   2\. Include the signed JWT in the request body. The JWT must contain your SSA and the required claims. For more information about the JWT metadata, see [Request JWT metadata](#request-jwt-metadata).

2. Send a `POST` request to the `/v1/oauth2/applications` endpoint.

PayPal verifies your request and registers the application if all claims are valid.

On successful registration, PayPal returns a `201 created` success response with the `client_id` and `client_secret` generated for the application. TPPs use these API credentials to securely access PayPal's Open Banking APIs for Account Information Services (AIS) and Payment Initiation Services (PIS).

> **Note:** **Important**: PayPal provides the `client_id` and `client_secret` only one time, in the `POST` response. Store these credentials securely. If you lose them, submit a new `POST` request to register the application again.

#### Sample request

```text lineNumbers
curl -X POST https://openbanking-uk.paypal.com/v1/oauth2/applications \

-H 'Content-Type: application/jwt' \
-H 'Accept: application/json' \
-d 'pp_client_cert: <OBWAC-CERTIFICATE>' \
-d 'eyJraWQiOiJraWQzIiwidHlwIjoiSldUIiwiYWxnIjoiUFMyNTYifQ.eyJhdWQiOiJodHRwczovL3d3dy5hcGkucGF5cGFsLmNvbS92MS9vYXV0aDIvYXBwbGljYXRpb25zIiwic29mdHdhcmVfaWQiOiI3VzhkUXM4M1NCRlpGUXpDRXE0ZWJJMTIzMzMzIiwic29mdHdhcmVfc3RhdGVtZW50IjoiZXlKcmFXUWlPaUpyYVdReklpd2lkSGx3SWpvaVNsZFVJaXdpWVd4bklqb2lVRk15TlRZaWZRLmV5SnpiMlowZDJGeVpWOXRiMlJsSWpvaVZHVnpkQ0lzSW05eVoxOXFkMnR6WDJWdVpIQnZhVzUwSWpvaWFIUjBjSE02THk5MFpTMWtZM0l1Y1dFdWNHRjVjR0ZzTG1OdmJUbzRORFF6TDNZeEwybGtaVzUwYVhSNUwzUmxjM1F2YW5kMEwycDNhM01pTENKemIyWjBkMkZ5WlY5eVpXUnBjbVZqZEY5MWNtbHpJanBiSW1oMGRIQnpPaTh2ZDNkM0xtRmlZM1JsYzNRdVkyOXRMMkZ3YVM5Mk1TOWpjbVZrWlc1MGFXRnNjeTkwYUdseVpDMXdZWEowZVM5allXeHNZbUZqYXlKZExDSnpiMlowZDJGeVpWOWpiR2xsYm5SZmJtRnRaU0k2SW5WcklHOXdaVzRnWW1GdWEybHVaeUIwWlhOMElISmxZV1FnYzI5bWRIZGhjbVVnTVNJc0ltOXlaMTl6ZEdGMGRYTWlPaUpCWTNScGRtVWlMQ0pwYzNNaU9pSlBjR1Z1UW1GdWEybHVaeUJNZEdRaUxDSnpiMlowZDJGeVpWOTBiM05mZFhKcElqb2lhSFIwY0hNNkx5OTNkM2N1Y0dGNWNHRnNMbU52YlM5MWF5OTNaV0poY0hCekwyMXdjQzkxWVM5c1pXZGhiR2gxWWkxbWRXeHNJaXdpYzI5bWRIZGhjbVZmY0c5c2FXTjVYM1Z5YVNJNkltaDBkSEJ6T2k4dmQzZDNMbkJoZVhCaGJDNWpiMjB2ZFdzdmQyVmlZWEJ3Y3k5dGNIQXZkV0V2YkdWbllXeG9kV0l0Wm5Wc2JDSXNJbk52Wm5SM1lYSmxYMmxrSWpvaU4xYzRaRkZ6T0ROVFFrWmFSbEY2UTBWeE5HVmlTVEV5TXpNek15SXNJbk52Wm5SM1lYSmxYMlZ1ZG1seWIyNXRaVzUwSWpvaWMyRnVaR0p2ZUNJc0luTnZablIzWVhKbFgzWmxjbk5wYjI0aU9pSXhMakVpTENKbGVIQWlPakUzTlRRME5UVXhOeklzSW05eVoxOXVZVzFsSWpvaVZHVnpkQ0JWU3lCTVZFUWlMQ0pwWVhRaU9qRTNOVFEwTlRRNE56SXNJbXAwYVNJNkltRm1ZbVkxTUdNeUxURXlOell0TkRoaFppMDRObUk0TFRNNU5HSmtOVEEzTURjeE9DSXNJbk52Wm5SM1lYSmxYMk5zYVdWdWRGOWtaWE5qY21sd2RHbHZiaUk2SW5WcklHOXdaVzRnWW1GdWEybHVaeUIwWlhOMElISmxZV1FnYzI5bWRIZGhjbVVnTVNJc0luTnZablIzWVhKbFgycDNhM05mWlc1a2NHOXBiblFpT2lKb2RIUndjem92TDNSbExXUmpjaTV4WVM1d1lYbHdZV3d1WTI5dE9qZzBORE12ZGpFdmFXUmxiblJwZEhrdmRHVnpkQzlxZDNRdmFuZHJjeUlzSW5OdlpuUjNZWEpsWDJOc2FXVnVkRjkxY21raU9pSm9kSFJ3Y3pvdkwzZDNkeTVoWW1NdVkyOXRMMk5zYVdWdWRIVnlhVEVpTENKemIyWjBkMkZ5WlY5dmJsOWlaV2hoYkdaZmIyWmZiM0puSWpvaVZHbHVNVEl6SWl3aWMyOW1kSGRoY21WZmJHOW5iMTkxY21raU9pSm9kSFJ3Y3pvdkwzZDNkeTV3WVhsd1lXd3hNaTVqYjIwdmRXc3ZkMlZpWVhCd2N5OXRjSEF2Ykc5bmJ5MWpaVzUwWlhJaUxDSnZjbWRmYVdRaU9pSXhNak0wTURBeFNGRlJkRkJCUVZnaUxDSnpiMlowZDJGeVpWOXFkMnR6WDNKbGRtOXJaV1JmWlc1a2NHOXBiblFpT2lKb2RIUndjem92TDJ0bGVYTjBiM0psTG05d1pXNWlZVzVyYVc1bkxtOXlaeTUxYXk4d01ERTFPREF3TURBeFNGRlJkRkJCUVZndmNtVjJiMnRsWkM4M1Z6aGtVWE00TTFOQ1JscEdVWHBEUlhFMFpXSkpMbXAzYTNNaUxDSnpiMlowZDJGeVpWOXliMnhsY3lJNld5SkJTVk5RSWl3aVVFbFRVQ0pkTENKdmNtZGZhbmRyYzE5eVpYWnZhMlZrWDJWdVpIQnZhVzUwSWpvaWFIUjBjSE02THk5clpYbHpkRzl5WlM1dmNHVnVZbUZ1YTJsdVp5NXZjbWN1ZFdzdk1EQXhOVGd3TURBd01VaFJVWFJRUVVGWUwzSmxkbTlyWldRdk1EQXhOVGd3TURBd01VaFJVWFJRUVVGWUxtcDNhM01pTENKdmNtZGhibWx6WVhScGIyNWZZMjl0Y0dWMFpXNTBYMkYxZEdodmNtbDBlVjlqYkdGcGJYTWlPbnNpWVhWMGFHOXlhWE5oZEdsdmJuTWlPbHQ3SW0xbGJXSmxjbDl6ZEdGMFpTSTZJa2RDSWl3aWNtOXNaWE1pT2xzaVVFbFRVQ0lzSWtGSlUxQWlYWDBzZXlKdFpXMWlaWEpmYzNSaGRHVWlPaUpKVWlJc0luSnZiR1Z6SWpwYklsQkpVMUFpWFgxZExDSnlaV2RwYzNSeVlYUnBiMjVmYVdRaU9pSTVPVFEzT1RBaUxDSmhkWFJvYjNKcGRIbGZhV1FpT2lKR1EwRkhRbElpTENKemRHRjBkWE1pT2lKQlkzUnBkbVVpZlgwLldybVdVZ0RGOUxRZDFDaEsxMGJkTXEybFlzUzhPYXh3ZU5oRTdCZV8yLXRkcEphVkZyeGtYMHJ2RVJIMDkyOXRxbTVVQ3o5VktaMng3U3lPYUxyWlNCTkQzeWxvU0o1OUR5WjhoVGZQLXBvbmxFNVhlUnN0UFloQXUxOW9iaE5xdWdYM21ObVlhRTdDQng2THVzQnpvWUsySVZVV21VWUdfbktGS0V3Z2huTlMyNnB3djgwcUE4X0N0UUFtUWJhQTZSbTFQQTI4Z1YxbkRxQlRWX0dURnBuY0MyV0V6TVhBYzVLcVFHRlFYeDhxekEzS3RsbUgyQjkzdzNhVXd1LXlTd1VvRmNVb1BlNDRxdmpIbUZUZHd1Y0RSc1Y4RzRjbnZzWXNpQjExbjdCM0hpakdHdGY2djZtSXJEbVNvSmhLOFVQZXY5VE53SklZNFpma1JTRENxQSIsImdyYW50X3R5cGVzIjpbImNsaWVudF9jcmVkZW50aWFscyIsImF1dGhvcml6YXRpb25fY29kZSIsInJlZnJlc2hfdG9rZW4iXSwiYXBwbGljYXRpb25fdHlwZSI6IndlYiIsImlzcyI6IjdXOGRRczgzU0JGWkZRekNFcTRlYkkxMjMzMzMiLCJyZWRpcmVjdF91cmlzIjpbImh0dHBzOi8vd3d3LmFiY3Rlc3QuY29tL2FwaS92MS9jcmVkZW50aWFscy90aGlyZC1wYXJ0eS9jYWxsYmFjayJdLCJleHAiOjE3NTQ0NTUxNzcsImlhdCI6MTc1NDQ1NDg3NywianRpIjoiZGZhODAxMTYtZDZkMS00NDNiLTliZDQtMzgxODc5ZTIyNTI0IiwidG9rZW5fZW5kcG9pbnRfYXV0aF9tZXRob2QiOiJjbGllbnRfc2VjcmV0X2Jhc2ljIiwicmVzcG9uc2VfdHlwZXMiOlsiY29kZSJdfQ.GuM4XdUIPQP8srimJ_lC4F9SAF-PMsS0fA3ROTeF-Bltn-6_-k_zxsrBlrv5Ht6G8v0pNC6Y249cyH76vMW3f30KE3Y6wGJoZrts6ojOH6nHmfoin5-_gNkiTnyNNsfNRoq6LMu2bxyy3FH0fDPWNJ13k9WmlJX3ACRmkXI0QDJTIfKBbOdHwfxR0sRe0L72vDeaDmjDGUON9RNI_H6Pud1dp43gxEtHL1YdXawwyWqe0NUccJvqHvnFhv0-Nh-nd3duXJ42zz5O8thnVdY2zYb81C1n2FEFEsxs7BwTcEUdHDFku_ffVWFMBzA3VLT-oxIW8yxSvXtbMIXem84I1g'
```

#### Sample response

```json lineNumbers
{
    "client_id": "<generated-client-id>",
    "client_secret": "<generated-client-secret>",
    "client_id_issued_at": 1754454893,
    "client_name": "Acme corporation",
    "inactive": false,
    "application_type": "web",
    "redirect_uris": [
        "https://www.example.com/api/v1/credentials/third-party/callback",
        "https://www.example.com/myaccount/money/balances/withdraw/"
    ],
    "token_endpoint_auth_method": "client_secret_basic",
    "logo_uri": "https://www.example.com/uk/webapps/mpp/logo-center",
    "client_uri": "https://www.example.com/clienturi1",
    "jwks_uri": "https://www.example.com/v1/identity/test/jwt/jwks",
    "policy_uri": "https://www.example.com/uk/webapps/mpp/ua/legalhub-full",
    "tos_uri": "https://www.example.com/uk/webapps/mpp/ua/legalhub-full",
    "default_max_age": 0,
    "require_auth_time": false,
    "response_types": [
        "code"
    ],
    "grant_types": [
        "client_credentials",
        "authorization_code",
        "refresh_token"
    ],
    "scope": [
	"openid",
        "accounts",
        "transactions"
    ],
    "software_id": "7W8dQs83S4ebI123333",
    "software_statement": "<SSA>",
    "require_signed_request_object": false,
    "require_pushed_authorization_requests": false,
    "tls_client_certificate_bound_access_tokens": false,
    "authorization_signed_response_alg": "RS256",
    "authorization_encrypted_response_enc": "A128CBC-HS256",
    "links": [
        {
            "href": " https://openbanking-uk.paypal.com/v1/oauth2/applications/<client_id>",
            "rel": "self",
            "method": "GET",
            "encType": "application/json"
        },
        {
            "href": " https://openbanking-uk.paypal.com/v1/oauth2/applications/<client_id>",
            "rel": "edit",
            "method": "PUT",
            "encType": "application/jwt"
        }
    ]
}
```

#### Request JWT metadata [#request-jwt-metadata]

| **Claim name**<br />                                            | **Description**<br />                                                                                                                                                                                                                                  |
| --------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `iss`<br /> Required, string<br />                              | Identifier for the TPP. It must match the `software_id` in the SSA.<br />                                                                                                                                                                              |
| `iat`<br /> Required, integer<br />                             | Time at which the request was issued by TPP (seconds since epoch).<br />                                                                                                                                                                               |
| `exp`<br /> Required, integer<br />                             | Expiration time for the request (seconds since epoch).<br />                                                                                                                                                                                           |
| `aud`<br /> string<br />                                        | Audience for the request (PayPal API endpoint).<br />                                                                                                                                                                                                  |
| `jti`<br /> string<br />                                        | Unique identifier for the JWT.<br />                                                                                                                                                                                                                   |
| `software_statement`<br /> Required, JWS<br />                  | Signed JWT issued by Open Banking Directory.<br />                                                                                                                                                                                                     |
| `redirect_uris`<br /> Required, array<br />                     | Registered URIs the TPP will use to interact with the ASPSP.<br />                                                                                                                                                                                     |
| `grant_types`<br /> Required, array<br />                       | JSON array specifying what the TPP can request to be supplied to the token endpoint as exchange for an access token.<br />                  **Possible values**:<br />                  `client_credentials``authorization_code``refresh_token`        |
| `token_endpoint_auth_method`<br /> Required, string<br />       | Authentication method for token endpoint preferred by the TPP.<br />                  &#x2A;*Possible value:** `client_secret_basic`<br />                                                                                                             |
| `scope`<br /> array<br />                                       | Scopes requested for the TPP application.<br />                                                                                                                                                                                                        |
| `response_types`<br /> array<br />                              | JSON array specifying what the TPP can request to be returned from the ASPSP authorization endpoint.<br />                  **Possible values**:<br />                  `code``code id_token`                 **Default value**: `code id_token`<br /> |
| `application_type`<br /> string<br />                           | Type of application being registered.<br />                  **Possible value**: `web`<br />                                                                                                                                                           |
| `id_token_signed_response_alg`<br /> Conditional,  string<br /> | Algorithm which the TPP expects to sign the id\_token, if it is returned. This field is required if `response_types` contains `code id_token`.<br />                  **Possible values**:<br />                  `RS256``PS256`                       |
| `request_object_signing_alg`<br /> string<br />                 | Algorithm which the TPP expects to sign the request object, if it is returned.<br />                  **Possible values**:<br />                  `RS256``PS256`                                                                                       |
| `token_endpoint_auth_signing_alg`<br /> string<br />            | Algorithm used by the TPP to authenticate with the token endpoint if `private_key_jwt` or `client_secret_jwt` is used in `token_endpoint_auth_method`.<br />                                                                                           |
| `software_id`<br /> string<br />                                | Identifier for the TPP software. It must match the `software_id` specified in SSA.<br />                                                                                                                                                               |

For more information about the claims, see the [Data dictionary for DCR](https://openbankinguk.github.io/dcr-docs-pub/v3.3/dynamic-client-registration.html#data-dictionary).

### Retrieve your application registration details [#retrieve-your-application-registration-details]

To retrieve the details of a registered application, send a `GET` request to the `/v1/oauth2/applications/<client_id>` endpoint.

* Replace the `<client_id>` in the path parameter with the `client_id` that the `POST` response returned.
* Pass the OBWAC in the `pp_client_cert` header parameter.
* Include the access token in the `Authorization` header parameter as `Bearer <ACCESS-TOKEN>`. For information about how to get an `access_token` in exchange for the `client_id` and `client_secret`, see [Get an access token](/api/rest/authentication).

A successful request returns a `200 OK` response that contains your registered application details.

#### Sample request

```text lineNumbers
curl -X GET https://openbanking-uk.paypal.com/v1/oauth2/applications/<client_id> \
-H 'Accept: application/json' \
-d 'pp_client_cert: <OBWAC-CERTIFICATE>' \
-H 'Authorization: Bearer <ACCESS-TOKEN>'
```

#### Sample response

```json lineNumbers
{
    "client_id": "generated-client-id",
    "client_id_issued_at": 1754454893,
    "client_name": "Acme corporation",
    "inactive": false,
    "application_type": "web",
    "redirect_uris": [
        "https://www.example.com/api/v1/credentials/third-party/callback",
        "https://www.example.com/myaccount/money/balances/withdraw/"
    ],
    "token_endpoint_auth_method": "client_secret_basic",
    "logo_uri": "https://www.example.com/uk/webapps/mpp/logo-center",
    "client_uri": "https://www.example.com/clienturi1",
    "jwks_uri": "https://www.example.com/v1/identity/test/jwt/jwks",
    "default_max_age": 0,
    "require_auth_time": false,
    "response_types": [
        "code"
    ],
    "grant_types": [
        "client_credentials",
        "authorization_code",
        "refresh_token"
    ],
    "scope": [
        "openid",
        "accounts",
        "transactions"
    ],
    "software_id": "7W8dQs83S4ebI123333",
    "software_statement": "<SSA>",
    "require_signed_request_object": false,
    "require_pushed_authorization_requests": false,
    "tls_client_certificate_bound_access_tokens": false,
    "authorization_signed_response_alg": "RS256",
    "authorization_encrypted_response_enc": "A128CBC-HS256"
}
```
