<!-- Source URL: https://developer.paypal.com/api/nvp-soap/NVPAPIOverview.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: PayPal NVP API basics
badges:
  - type: neutral
    text: API
---

# PayPal NVP API basics (/api/nvp-soap/NVPAPIOverview)



> **Note:** **Deprecation notice**: PayPal's NVP APIs are legacy APIs, but PayPal continues to support them. To access the most current features and security:
>
> * For new integrations, [start with the latest tools](/).
> * For existing integrations, [visit the Upgrade Hub](/upgrade/).

The
[Name-Value Pair (NVP) API](/api/nvp-soap/)
provides parameter-based association between the request and response fields
of a message and their values. The request message is sent from your website
by the API, and a response message is returned by PayPal using a client-server
model in which your site is a client of the PayPal server. NVP describes the
format of the request and response messages that you send to and receive from
the PayPal API. An example of a name-value pair is
`<FieldName>=<Value>`, where
`<FieldName>` is the name of the PayPal API field and
`<Value>` is the information that you pass to or receive from
the PayPal API, such as, `VERSION=200`.

> **Note:** **Note:** The
> [PayFlow API](/api/nvp-soap/payflow/)
> also uses name-value pairs to provide parameter-based association between
> request and response fields of a message and their values; however, the
> PayFlow API is not the same as the NVP API; for more information about the
> PayFlow API, see the
> [Payflow Gateway Developer Guide and Reference](/api/nvp-soap/payflow/integration-guide/).

## PayPal API client-server architecture [#paypal-api-client-server-architecture]

The PayPal API uses a client-server model. Your website is a client of the
PayPal server.

A page on your website initiates an action on a PayPal API server by sending a
request to the server. The PayPal server responds with a confirmation that the
requested action was taken or indicates that an error occurred. The response
might also contain additional information related to the request. The
following diagram shows the basic request-response mechanism.

<img src="https://www.paypalobjects.com/webstatic/en_US/developer/docs/api/RequestResponse.gif" />

For example, you might want to get the customer's shipping address from
PayPal. You can initiate an API request to get customer details. The response
from the PayPal API server contains information about whether the request was
successful. If the operation succeeds, the response contains the requested
information. In this case, the response contains the customer's shipping
address. If the operation fails, the response contains one or more error
messages.

### PayPal Name-Value Pair API requests and responses [#paypal-name-value-pair-api-requests-and-responses]

To complete a PayPal NVP API operation, send an NVP-formatted request to a
PayPal NVP server and interpret the response.

In this diagram, your website generates a request. The request runs on a
PayPal server and the response is returned to your site.

<img src="https://www.paypalobjects.com/webstatic/en_US/developer/docs/api/NVPRequestResponse.gif" />

The request identifies:

* The name of the             [API operation](/api/nvp-soap/), specified by `METHOD=API-Operation-Name`, to be performed and its version.

  > **Note:** **Note:** After the `METHOD` parameter, you can                 specify the other parameters in any order.
* [API Credentials](/api/nvp-soap/apiCredentials/)             that identify the PayPal account making the request.
* Request-specific information that controls the API operation to be             performed.

A PayPal API server completes the operation and returns a response.

The response contains:

* An acknowledgment (`ACK`) status that indicates whether the         operation succeeded or failed and whether any warning messages were         returned.
* Information that can be used by PayPal to track execution of the API         operation, such as the transaction ID.
* Response-specific information required to fulfill the request.

### UTF-8 character encoding [#utf-8-character-encoding]

The PayPal API assumes that all request data is in Universal Coded Character
Set (UCS) Transformation Format – 8-bit encoding form (UTF-8).

The API always returns data in UTF-8.

### Multiple API operations [#multiple-api-operations]

Some features, such as Express Checkout, require that you to call multiple
[API operations](/api/nvp-soap/).

Typically, these features require you to:

1. Invoke an API operation, such as `SetExpressCheckout`. This API         operation sets up the return URL to which PayPal redirects your customer'         browser after the buyer completes the payment on the PayPal website. Other         setup actions also can be performed by this API operation.
2. Invoke additional API operations after receiving the customer's permission         on PayPal, for example, `GetExpressCheckoutDetails` or         `DoExpressCheckoutPayment`.

The following diagram shows the execution flow between your website and
PayPal:

<img src="https://www.paypalobjects.com/webstatic/en_US/developer/docs/api/MultipleOpsUX.gif" />

#### Token usage [#token-usage]

Typically, the
[API operation](/api/nvp-soap/)
that sets up a redirection to PayPal (`SetExpressCheckout`) returns
a token. This token is passed as a parameter in the redirect to PayPal. The
token also might be required in related API operations.

## NVP format [#nvp-format]

NVP specifies names and values in a string. NVP is the informal name for the
query in the URI specification. The NVP string is appended to the URL.

An NVP string conforms to these guidelines:

* The name is separated from the value by an equal sign (`=`). For         example: `FIRSTNAME=Robert`
* Name-value pairs are separated by an ampersand (`&`). For         example:         `FIRSTNAME=Robert&MIDDLENAME=Herbert&LASTNAME=Moore`
* Each value in an NVP string is URL-encoded.

## Create an NVP request [#create-an-nvp-request]

The Name-Value Pair request format specifies the API operation to perform,
credentials that authorize PayPal to access your account, and fields
containing additional information to be used in the request.

### Specify the PayPal API operation [#specify-the-paypal-api-operation]

For the NVP version of the PayPal API, you must specify the name of the PayPal
API operation to execute in each request along with the version of the API
operation.

The following diagram shows the API operation part of an NVP request:

<img src="https://www.paypalobjects.com/webstatic/en_US/developer/docs/api/NVPOperationRequest.gif" />

A *method* specifies the PayPal operation you want to execute, and each
method is associated with a *version*. Together, the method and version
define the exact behavior of the API operation. Typically, the behavior of an
API operation does not change between versions; however, you should carefully
retest your code whenever you change a version.

To specify a method and version number:

1. Choose the PayPal API operation you want to use.         `METHOD=API-Operation-Name`
2. Choose the appropriate version. In most cases, you should use         the latest version of the API operation.         `VERSION=API-Version-Number`

### Use API signature credentials [#use-api-signature-credentials]

You must specify
[API credentials](/api/nvp-soap/apiCredentials/)
in each request to execute a PayPal API operation. You can use either a
signature or a certificate, but not both.

When you execute a PayPal API operation, you use credentials, such as a
signature, to authenticate that you are requesting the API operation. The
following diagram shows the API credentials part of an NVP request:

<img src="https://www.paypalobjects.com/webstatic/en_US/developer/docs/api/NVPCredentialsRequest.gif" />

> **Note:** **Important:** You must protect the values for
> `USER`, `PWD`, and `SIGNATURE` in your
> implementation. Consider storing these values in a secure location other
> than your web server document root and setting the file permissions so that
> only the system user that executes your ecommerce application can access it.

To enable PayPal to authenticate your request:

1. Specify the API username associated with your account.             `USER=API-Username`
2. Specify the password associated with the API user name.             `PWD=API-Password`
3. If you are using an API signature and not an API certificate, specify the             API signature associated with the API username.             `SIGNATURE=API-Signature`
4. If you're calling the API on behalf of a third-party merchant, you must             specify the email address on file with PayPal of the third-party merchant             or the merchant's account ID (sometimes called Payer ID).             `SUBJECT=Authorizing-Merchant-Email Or Authorizing-Merchant-Account-ID`

   > **Note:** **Note:** Third-party merchants can look up their merchant                 ID by logging into                 [https://www.paypal.com](https://www.paypal.com), clicking                 the profile icon on the top right side of the page and then selecting                 **Profile and settings** in the                 **Business Profile** menu. (If you do not see a profile                 icon at the top of the page, click **Profile**, which                 appears in the top menu when the **My Account** tab i                 selected.) Click **My business info** on the left, and the                 **Merchant account ID** is displayed in the list of profile                 items on the right.

   Typically, a merchant grants third-party permissions to a shopping cart,             so the shopping cart can call the API on the merchant's behalf. The             merchant must have previously             [granted you permission](/api/nvp-soap)             to execute the API operation.

#### Specify credentials with cURL [#specify-credentials-with-curl]

The following example shows one way to specify a signature using cURL:

<div className="pl-[1.625rem]" />

```html lineNumbers
curl https://api-3t.sandbox.paypal.com/nvp \
    --insecure \
    -d METHOD=name \
    -d VERSION=XX.0 \
    -d USER=<var>API-Username</var> \
    -d PWD=<var>API-Password</var> \
    -d SIGNATURE=<var>API-Signature</var> \
    -d ...
```

> **Note:** **Note:** Because this example does not establish a secure
> connection, do not use it in the live environment.

### URL encoding [#url-encoding]

You must URL-encode all HTTP requests to execute PayPal API operations. The
encoding ensures that you can transmit:

* Special characters.
* Characters that are not allowed in a URL.
* Characters that have special meaning in a URL, such as the equal sign and         ampersand.

The PayPal NVP API uses the HTTP protocol to send requests to and receive
responses from a PayPal API server.

You must encode all data sent using the HTTP protocol because data that is not
encoded can be misinterpreted as part of the HTTP protocol instead of part of
the request.

Most programming languages provide a way to encode strings in this way. You
should consistently URL-encode the complete API request. Otherwise, you might
find that unanticipated data causes an error.

> **Note:** **Note:** Most browsers automatically URL-encode HTTP forms.

For example, this NVP string:

```text lineNumbers
NAME=Robert Moore&COMPANY=R. H. Moore & Associates

```

Is encoded, as follows:

```text lineNumbers
NAME=Robert+Moore&COMPANY=R.+H.+Moore+%26+Associates

```

### Encode and decode methods for URLs [#encode-and-decode-methods-for-urls]

Use these methods to URL-encode or URL-decode your NVP strings:

| Language   | Encode or decode | Method                                                       |
| ---------- | ---------------- | ------------------------------------------------------------ |
| ASP.NET    | Encode           | `System.Web.HttpUtility.UrlEncode(buffer, Encoding.Default)` |
|            | Decode           | `System.Web.HttpUtility.UrlDecode(buffer, Encoding.Default)` |
| Java       | Encode           | `java.net.URLEncoder.encode`                                 |
|            | Decode           | `java.net.URLDecoder.decode`                                 |
| PHP        | Encode           | `urlencode()`                                                |
|            | Decode           | `urldecode()`                                                |
| ColdFusion | Encode           | `URLEncodedFormatstring [, charset]`                         |
|            | Decode           | `URLDecodeurlEncodedString[, charset])`                      |

### List syntax for name-value pairs [#list-syntax-for-name-value-pairs]

The PayPal API uses a special syntax for NVP fields defined as lists.

The NVP interface to the PayPal API requires a unique name for each field. In
the API, lists are prefixed by `L_`.

> **Note:** **Note:** Not all lists follow the `L_` prefix
> convention. However, all lists begin at 0 for the first element.

To identify an element within the list, use the offset from the beginning of
the list, starting with `0` as the first element. For example,
since in some cases you can submit more than one payment in a single request,
`PAYMENTREQUEST_0_DESC` is the description of the first payment in
a request, `PAYMENTREQUEST_1_DESC`, is the description of the
second payment in the request, and so on.

Additionally, you can pass lists within lists, which also use an offset that
starts with `0` as the first element. For example,
`L_PAYMENTREQUEST_0_DESC0` is the description of the first item in
the first payment.

## Execute NVP API operations [#execute-nvp-api-operations]

You execute a PayPal NVP API operation by submitting an HTTPS POST request to
a PayPal API server, or by using cURL or another mechanism to provide secure
access between the buyer's browser and the PayPal API server. For example, you
might implement a system in which the buyer's browser remains a client of your
server and your server becomes a client of the PayPal API server.

### Specify a PayPal server [#specify-a-paypal-server]

You execute a PayPal API operation by submitting the request to a PayPal API
server.

To execute a PayPal NVP API operation, submit the request to one of the
following endpoints:

| Server endpoint                         | Description                                                                                 |
| --------------------------------------- | ------------------------------------------------------------------------------------------- |
| `https://api-3t.sandbox.paypal.com/nvp` | The sandbox, or test, server for use with API signature credentials.                        |
| `https://api-3t.paypal.com/nvp`         | The PayPal live production server for use with API signature                 credentials.   |
| `https://api.sandbox.paypal.com/nvp`    | The sandbox, or test, server for use with API certificate credentials.                      |
| `https://api.paypal.com/nvp`            | The PayPal live production server for use with API certificate                 credentials. |

> **Note:** **Note:** You must use different
> [API credentials](/api/nvp-soap/apiCredentials/)
> for each server endpoint. Typically, you obtain API credentials when you
> test in the sandbox and then obtain another set of credentials for the
> production server. You must change each API request to use the new
> credentials when you go live.

### Log API operations [#log-api-operations]

You must log basic information from the request and response messages of each
PayPal API operation you execute. You must log the
`CorrelationID` returned in the response message, which identifies
the PayPal application that processed the request and must be provided to
[Merchant Technical Support](https://www.paypal.com/mts) if you
need their assistance with a specific transaction.

All responses to PayPal API operations contain information that may be useful
for debugging purposes. In addition to logging the Correlation ID from the
response message, you can log other information, such as the transaction ID
and timestamp, to enable you to review a transaction on the PayPal website or
through the API. You could implement a scheme that logs the entire request and
response in a "verbose" mode; however, you should never log the password from
a request.

## Respond to an NVP response [#respond-to-an-nvp-response]

The Name-Value Pair response consists of the answer to the request as well as
common fields that identify the API operation and how it was executed.

The following diagram shows fields in the response to a PayPal NVP API
operation:

<img src="https://www.paypalobjects.com/webstatic/en_US/developer/docs/api/NVPResponse.gif" />

### Common response fields [#common-response-fields]

The PayPal API always returns common fields in addition to fields that are
specific to the requested PayPal API operation.

A PayPal API response includes the following fields:

| Field           | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `ACK`           | Acknowledgment status, which is one of the following values:                 `Success` — A successful operation.`SuccessWithWarning` — A successful operation; however,                         there are messages returned in the response that you should examine.`Failure` — The operation failed; the response also                         contains one or more error messages explaining the failure.`FailureWithWarning` — The operation failed and there are                         messages returned in the response that you should examine. |
| `CORRELATIONID` | Correlation ID, which uniquely identifies the transaction to PayPal.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `TIMESTAMP`     | The date and time that the requested API operation was performed in                 UTC/GMT format.                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `VERSION`       | The version of the API.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `BUILD`         | The sub-version of the API.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |

### Error responses [#error-responses]

If the `ACK` value is not `Success`, the payment or
desired action might fail.

The value of the `ACK` response is:

* `Success`. The request was successful.
* `SuccessWithWarning`. The request was successful but a warning         error code was also returned.
* `Failure`. The API request failed. See error messages for         details.
* `FailureWithWarning`. The API request failed and additional         warning messages were returned.

### Error response format [#error-response-format]

An error response has this format:

| Language                 | Encode or decode                                                                                                                                                                                                                                      | Method                                                                                                                                                                                                     |
| ------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Response fields on error | `ACK=Failure&TIMESTAMP=Date-And-Time-Of-Response& CORRELATIONID=debuggingToken&VERSION=API-Version& BUILD=buildNumber&L_ERRORCODE0=Error-Code& L_SHORTMESSAGE0=Short-Error-Message& L_LONGMESSAGE0=Long-Error-Message& L_SEVERITYCODE0=Severity-Code` | Multiple errors can be returned. Each set of errors has a different                     numeric suffix in the field name, starting with 0 and incremented by                     one for each error.<br /> |

Additional pass-through information can appear in the
`L_ERRORPARAMIDn` and
`L_ERRORPARAMVALUEn` fields.

In this error response:

```text lineNumbers
TIMESTAMP=2011%2d11%2d15T20%3a27%3a02Z&CORRELATIONID=5be53331d9700&ACK=Failure &VERSION=78%2e0&BUILD=000000&L_ERRORCODE0=15005&L_SHORTMESSAGE0=Processor%20Decline &L_LONGMESSAGE0=This%20transaction%20cannot%20be%20processed%2e&L_SEVERITYCODE0=Error &L_ERRORPARAMID0=ProcessorResponse&L_ERRORPARAMVALUE0=0051&AMT=10%2e40 &CURRENCYCODE=USD&AVSCODE=X&CVV2MATCH=M
```

The parameter ID is `ProcessorResponse`, which indicates an error
response by a credit or debit card processor.

The value contains the processor-specific error.

PayPal does not set these values. Instead, these values are passed through
from the source.

> **Note:** **Note:** PayPal only passes selected values in the
> `L_ERRORPARAMIDn` and
> `L_ERRORPARAMVALUEn` fields.

### URL decoding [#url-decoding]

You must URL-decode all responses to HTTP `POST` operations from
the PayPal NVP API

The PayPal NVP API uses the HTTP protocol to send requests and receive
responses from a PayPal API server. You must decode all data returned through
the HTTP protocol so that it can be displayed properly. Most programming
languages provide a way to URL-decode strings.
