<!-- Source URL: https://developer.paypal.com/braintree/docs/reference/forward-api/transformation-errors -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: llms.txt,sitemap.xml -->

---
title: Transformation Errors
slug: /docs/reference/forward-api/transformation-errors/
createTime: '2025-04-02T01:46:34.331Z'
updateTime: '2026-12-09T11:47:35.432Z'
---



# Transformation Errors


**AVAILABILITY**
 **Use of the production** [Forward API](/braintree/docs/reference/forward-api/overview/) is subject to eligibility. 

 Contact your Account Manager for more information or [submit an inquiry to our Business Development team](https://www.braintreepayments.com/products/braintree-extend#contact) .

Transformation errors are returned in the response body to your application. The body is a JSON structure with a format resembling this example:
### json
```json
{
    "error": "Received invalid transformation. Does not type check",
    "message": {
        "transformation_error?": true,
        "expression": ["not_a_real_function", 1],
        "type_errors": ["Function \"not_a_real_function\" does not exist"]
    },
    "request-uuid": "a-unique-identifier-for-the-request"
}
```
| Error | Explanation | Additional `message` fields |
| --- | --- | --- |
| Received invalid transformation. Does not type check | One or more[type errors](#type-errors)were found. | type_errors: An array of type errors |
| Transformations must return one of boolean, nil, number, string | All Forward API functions must return a type that can be serialized. | return_type: The type currently returned by the transformation |
| Invalid expiration year | The year argument passed to theformat_expirationfunction was a valid string but not a valid year. | expiration_year: The invalid value passed for the year |
| Invalid expiration month | The month argument passed to theformat_expirationfunction was a valid string but not a valid month (01 - 12). | expiration_month: The invalid value passed for the month |
| encodereceived an unsupported charset | The first argument (charset) was not a valid[character encoding](https://en.wikipedia.org/wiki/Character_encoding#Common_character_encodings). | charset: The provided charset |
| integerreceived a non-numeric string | The argument was a valid string but could not be parsed as an integer. | None |
| slice index range out of bounds for value length | The provided substring start and end index are out of bounds for the given string value. | slice-start: The given start index (inclusive) slice-stop: The given end index (exclusive) value-string: The given string value value-length: The given string length |
| AES keys must be either 16, 24, or 32 bytes in length | The key used by[aes-cbc-pkcs7](/braintree/docs/reference/forward-api/functions#aes-cbc-pkcs7),[aes-gcm](/braintree/docs/reference/forward-api/functions#aes-gcm)or[aes-ccm](/braintree/docs/reference/forward-api/functions#aes-ccm)decodes to a length other than 16, 24 or 32 bytes. | keyid: The position of the key in the config's[keys](/braintree/docs/reference/forward-api/config#keys)array length: The length of the key, in bytes |
| the key does not exist | Thekeyidpassed to a cryptographic function does not match an entry in the config's[keys](/braintree/docs/reference/forward-api/config#keys)array. | keyid: The key position that was used |
| key must be a hex string | The key at thekeyidposition in the config's[keys](/braintree/docs/reference/forward-api/config#keys)array is not a hex-encoded string. | keyid: The key position that was used |
| Invalid RSA private key | The key used by[rsa-pkcs15-sha256](/braintree/docs/reference/forward-api/functions#rsa-pkcs15-sha256)is not a valid[PKCS #8](https://en.wikipedia.org/wiki/PKCS_8)private key. | None |
| Invalid RSA public key | The key passed to[rsa-public-key](/braintree/docs/reference/forward-api/functions#rsa-public-key)is not a valid PEM-encoded[X.509](https://en.wikipedia.org/wiki/X.509#Certificates)public key. | None |
| Invalid jwe-encrypt arguments | One or more arguments to[jwe-encrypt](/braintree/docs/reference/forward-api/functions#jwe-encrypt)do not meet its requirements. | validation_errors: A list of the requirements that were not met |
| JWE encryption failed | [jwe-encrypt](/braintree/docs/reference/forward-api/functions#jwe-encrypt)could not encrypt the content with the key provided. | None |
| drop_last_n_bytes requires non-negative n | Thenargument of[drop_last_n_bytes](/braintree/docs/reference/forward-api/functions#drop_last_n_bytes)is negative. | n: The value passed |
| Index out of bounds | Thepathof the transformation uses an array index past the end of the array. See[Numerical indices](/braintree/docs/guides/extend/forward-api/transformations#numerical-indices). | expression: The transformation that caused the error |
| Received invalid transformation. Not allowed to write to chosen path | Thepathof the transformation must start with/body,/header,/urlparamor/var. See[Path](/braintree/docs/guides/extend/forward-api/transformations#path). | path_prefix: The first segment of the path that was used |


## Type errors

Before the Forward API performs a transformation, it first type checks the transformation to ensure correctness.

All type errors haveReceived invalid transformation. Does not type checkas theerrorfield. In themessagethey all include"transformation_error?": trueand the triggering transformation as theexpression, so those fields aren't listed below.

Thetype_errorsfield contains a list of errors detected by the type checker. There are three categories of type error:| Type error category | Example type error | Explanation |
| --- | --- | --- |
| Invalid arity | Function "join" expects 2 arguments but received 1 of them. | The[function](/braintree/docs/reference/forward-api/functions)was given an unexpected number of arguments. |
| Invalid argument type | "join" arg 0: expected string but received number | A[function](/braintree/docs/reference/forward-api/functions)was called with an incorrect argument type. Arguments are 0-indexed. |
| Invalid function name | Function "not_a_real_function" does not exist | A[function](/braintree/docs/reference/forward-api/functions)that doesn't exist was called. |

A transformation may return multiple type errors if multiple arguments have invalid types or if both arity and argument type(s) are invalid.