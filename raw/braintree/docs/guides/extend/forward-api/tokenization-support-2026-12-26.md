<!-- Source URL: https://developer.paypal.com/braintree/docs/guides/extend/forward-api/tokenization-support -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: llms.txt,sitemap.xml -->

---
title: Tokenization Support
slug: /docs/guides/extend/forward-api/tokenization-support/
createTime: '2025-04-01T22:51:39.054Z'
updateTime: '2026-12-18T15:32:25.151Z'
---



# Tokenization Support

**AVAILABILITY**
 **Use of the production**  [**Forward API**](/braintree/docs/reference/forward-api/overview/)  **is subject to eligibility.**   Contact your Account Manager for more information or [submit an inquiry to our Business Development team](https://www.braintreepayments.com/products/braintree-extend#contact).

 The Forward API supports forwarding network tokens (TPANs) for Visa, Mastercard, American Express and Discover cards.

Current restrictions:


- Discover TPANs are currently restricted to US-issued credit cards, PayPal accounts, and Venmo accounts.


- Mastercard TPANs are currently restricted to credit cards issued in the European Union or United Kingdom and PayPal accounts.



In production, tokenization requires approval and linked PayPal credentials.


## Capabilities

|  | Visa TPAN | Mastercard TPAN | American Express TPAN | Discover TPAN |
| --- | --- | --- | --- | --- |
| **Region restrictions** | Contact your Account Manager | European Union and United Kingdom | Contact your Account Manager | US only |
| **Supports amount restrictions** | Yes, via [max_amount](/braintree/docs/reference/forward-api/tokenization#tsp-max_amount) | Yes, via [max_amount](/braintree/docs/reference/forward-api/tokenization#tsp-max_amount) | Yes, via [max_amount](/braintree/docs/reference/forward-api/tokenization#tsp-max_amount) | Yes, via [max_amount](/braintree/docs/reference/forward-api/tokenization#tsp-max_amount) |
| **Supports cryptogram-based authorizations** | Yes, via [require_cryptogram](/braintree/docs/reference/forward-api/tokenization#tsp) | Yes, via [require_cryptogram](/braintree/docs/reference/forward-api/tokenization#tsp) | Yes, via [require_cryptogram](/braintree/docs/reference/forward-api/tokenization#tsp) | No, Discover always returns a dynamic CVV |
| **Supports CVV-based authorizations** | Yes, a dynamic CVV is returned in $cvv unless require_cryptogram is set | Yes, required for authorization unless [expire_at](/braintree/docs/reference/forward-api/tokenization#tsp-expire_at) is specified | Yes, a dynamic CVV is returned in $cvv unless require_cryptogram is set | Yes, required for authorization unless [expire_at](/braintree/docs/reference/forward-api/tokenization#tsp-expire_at) is specified |
| **Supports multiple authorizations** | Yes, if [expire_at](/braintree/docs/reference/forward-api/tokenization#tsp-expire_at) is specified | Yes, if [expire_at](/braintree/docs/reference/forward-api/tokenization#tsp-expire_at) is specified | Yes, if [expire_at](/braintree/docs/reference/forward-api/tokenization#tsp-expire_at) is specified | Yes, if [expire_at](/braintree/docs/reference/forward-api/tokenization#tsp-expire_at) is specified |
| **Supports PayPal** | Contact your Account Manager | Yes, currently only for channel-initiated billing agreements (CIBs) | Contact your Account Manager | Yes, currently only for channel-initiated billing agreements (CIBs) |
| **Supports TTL restrictions** | Yes, via [expire_at](/braintree/docs/reference/forward-api/tokenization#tsp-expire_at) | Yes, via [expire_at](/braintree/docs/reference/forward-api/tokenization#tsp-expire_at) | Yes, via [expire_at](/braintree/docs/reference/forward-api/tokenization#tsp-expire_at) | Yes, via [expire_at](/braintree/docs/reference/forward-api/tokenization#tsp-expire_at) |
| **Supports Venmo** | Contact your Account Manager | No | Contact your Account Manager | Yes |


## Usage

Configs using TPANs are nearly identical to CreditCard configs, with two key differences:


- The config [type](/braintree/docs/reference/forward-api/config/#types) is NetworkToken instead of CreditCard.


- Either a dynamic CVV or a cryptogram is available, depending on [require_cryptogram](/braintree/docs/reference/forward-api/tokenization#tsp) :


- By default, a dynamic CVV is available as the $cvv variable.


- If require_cryptogram is true in the request, a cryptogram is available as $cryptogram instead of $cvv.


- Discover does not support require_cryptogram and always returns a dynamic CVV.






- Tokenization will be attempted automatically if a config supports NetworkToken but not the original payment method type ( CreditCard, for example) of the specified payment_method_token or payment_method_nonce.


- If the config supports both NetworkToken and the original payment method type ( CreditCard, for example), set the [tokenize_on_forward](/braintree/docs/reference/forward-api/tokenization#tokenize_on_forward) parameter to true to send tokenized card information.


- To tokenize American Express cards, the customer in the Vault needs an [email address](/braintree/docs/reference/request/customer/create#email) or [phone number](/braintree/docs/reference/request/customer/create#phone).


- You can optionally pass [TSP Options](/braintree/docs/reference/forward-api/tokenization#tsp) when forwarding a specific payment method to a third party to limit what can be done with a TPAN. For example, if you passed max_amount as 10.00, and the third party tried to charge 900.00, the transaction would fail.




## Examples

In sandbox, CVVs and cryptograms are random values.


### Visa with CVV

### bash
```bash
curl https://forwarding.sandbox.braintreegateway.com/ \
  -H "Content-Type: application/json" \
  -X POST \
  -u "${BRAINTREE_PUBLIC_KEY}:${BRAINTREE_PRIVATE_KEY}" \
  -d '{
    "merchant_id": "'"$BRAINTREE_MERCHANT_ID"'",
    "payment_method_nonce": "fake-valid-visa-nonce",
    "debug_transformations": true,
    "tokenize_on_forward": true,
    "url": "https://httpbin.org/post",
    "method": "POST",
    "config": {
      "name": "inline_example_debug",
      "methods": ["POST"],
      "url": "^https://httpbin\\.org/post$",
      "request_format": {"/body": "json"},
      "types": ["NetworkToken"],
      "transformations": [{
        "path": "/body/number",
        "value": "$number"
      },
      {"path": "/body/cvv", "value": "$cvv"}]
    }
  }'
```
 Returns: 
### JSON
```json
{"number":"4012000033330521","cvv":"123"}
```


### Visa with cryptogram

Setting [require_cryptogram](/braintree/docs/reference/forward-api/tokenization#tsp) to true returns a cryptogram in $cryptogram instead of a CVV in $cvv. 
### bash
```bash
curl https://forwarding.sandbox.braintreegateway.com/ \
  -H "Content-Type: application/json" \
  -X POST \
  -u "${BRAINTREE_PUBLIC_KEY}:${BRAINTREE_PRIVATE_KEY}" \
  -d '{
    "merchant_id": "'"$BRAINTREE_MERCHANT_ID"'",
    "payment_method_nonce": "fake-valid-nonce",
    "debug_transformations": true,
    "tokenize_on_forward": true,
    "url": "https://httpbin.org/post",
    "tsp": {"require_cryptogram": true},
    "method": "POST",
    "config": {
      "name": "inline_example_debug",
      "methods": ["POST"],
      "url": "^https://httpbin\\.org/post$",
      "request_format": {"/body": "json"},
      "types": ["NetworkToken"],
      "transformations": [{
        "path": "/body/number",
        "value": "$number"
      },
      {"path": "/body/cryptogram", "value": "$cryptogram"}]
    }
  }'
```
 Returns: 
### JSON
```json
{"number":"4012000033330521","cryptogram":"vJuGyT1zwxD5akLeHOfiiz6rLK90"}
```


### Mastercard

### bash
```bash
curl https://forwarding.sandbox.braintreegateway.com/ \
  -H "Content-Type: application/json" \
  -X POST \
  -u "${BRAINTREE_PUBLIC_KEY}:${BRAINTREE_PRIVATE_KEY}" \
  -d '{
    "merchant_id": "'"$BRAINTREE_MERCHANT_ID"'",
    "payment_method_nonce": "fake-valid-mastercard-nonce",
    "debug_transformations": true,
    "tokenize_on_forward": true,
    "url": "https://httpbin.org/post",
    "method": "POST",
    "config": {
      "name": "inline_example_debug",
      "methods": ["POST"],
      "url": "^https://httpbin\\.org/post$",
      "request_format": {"/body": "json"},
      "types": ["NetworkToken"],
      "transformations": [{
        "path": "/body/number",
        "value": "$number"
      },
      {"path": "/body/cvv", "value": "$cvv"}]
    }
  }'
```
 Returns: 
### JSON
```json
{"number":"5555555555554444","cvv":"123"}
```


### American Express

### bash
```bash
curl https://forwarding.sandbox.braintreegateway.com/ \
  -H "Content-Type: application/json" \
  -X POST \
  -u "${BRAINTREE_PUBLIC_KEY}:${BRAINTREE_PRIVATE_KEY}" \
  -d '{
    "merchant_id": "'"$BRAINTREE_MERCHANT_ID"'",
    "payment_method_nonce": "fake-valid-amex-nonce",
    "debug_transformations": true,
    "tokenize_on_forward": true,
    "url": "https://httpbin.org/post",
    "method": "POST",
    "config": {
      "name": "inline_example_debug",
      "methods": ["POST"],
      "url": "^https://httpbin\\.org/post$",
      "request_format": {"/body": "json"},
      "types": ["NetworkToken"],
      "transformations": [{
        "path": "/body/number",
        "value": "$number"
      },
      {"path": "/body/cvv", "value": "$cvv"}]
    }
  }'
```
 Returns: 
### JSON
```json
{"number":"378282246310005","cvv":"482"}
```


### Discover

### bash
```bash
curl https://forwarding.sandbox.braintreegateway.com/ \
  -H "Content-Type: application/json" \
  -X POST \
  -u "${BRAINTREE_PUBLIC_KEY}:${BRAINTREE_PRIVATE_KEY}" \
  -d '{
    "merchant_id": "'"$BRAINTREE_MERCHANT_ID"'",
    "payment_method_nonce": "fake-valid-discover-nonce",
    "debug_transformations": true,
    "tokenize_on_forward": true,
    "url": "https://httpbin.org/post",
    "method": "POST",
    "config": {
      "name": "inline_example_debug",
      "methods": ["POST"],
      "url": "^https://httpbin\\.org/post$",
      "request_format": {"/body": "json"},
      "types": ["NetworkToken"],
      "transformations": [{
        "path": "/body/number",
        "value": "$number"
      },
      {"path": "/body/cvv", "value": "$cvv"}]
    }
  }'
```
 Returns: 
### JSON
```json
{"number":"6011000990139424","cvv":"123"}
```


## See also


- [Tokenization Reference](/braintree/docs/reference/forward-api/tokenization)





[Next Page:Hyperwallet Integration→](/braintree/docs/guides/extend/forward-api/hyperwallet)

