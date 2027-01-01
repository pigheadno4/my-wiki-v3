<!-- Source URL: https://developer.paypal.com/braintree/docs/guides/extend/forward-api/cryptography -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: llms.txt,sitemap.xml -->

---
title: Cryptography
slug: /docs/guides/extend/forward-api/cryptography/
createTime: '2025-04-02T01:57:47.516Z'
updateTime: '2026-12-17T10:01:54.102Z'
---



# Cryptography

**AVAILABILITY**
 **Use of the production**  [**Forward API**](/braintree/docs/reference/forward-api/overview/)  **is subject to eligibility.**   Contact your Account Manager for more information or [submit an inquiry to our Business Development team](https://www.braintreepayments.com/products/braintree-extend#contact).


## Overview

The Forward API contains a cryptographic toolkit that allows you to encrypt or sign parts of the outgoing request.     All card data emitted by the Forward API is already encrypted by industry-standard [TLS](https://en.wikipedia.org/wiki/Transport_Layer_Security) so it is fully secured without using these cryptographic functions. However some destination APIs may require further security, necessitating the use of the below features.


## AES

**IMPORTANT**
 **AES keys are sensitive information and should always be transmitted securely.**   You should use the Forward API's [PGP public key](/braintree/docs/guides/extend/forward-api/pgp-key) to encrypt these keys before submitting them for use with Forward API configs.

 The Forward API supports encrypting data using AES in Galois Counter Mode (GCM). Taking advantage of this support requires using two functions, [aes-gcm](/braintree/docs/reference/forward-api/functions#aes-gcm) and [aes-gcm-nonce](/braintree/docs/reference/forward-api/functions#aes-gcm-nonce), and adding an array of keys to the config under [keys](/braintree/docs/reference/forward-api/config#keys).


### Steps


- Generate an AES nonce to encrypt with, usingaes-gcm-nonce. You will probably want to save it in a local variable ($/var/aes-noncein this example).
- Encrypt your data usingaes-gcm.
- Include the nonce somewhere in the request (so that the destination endpoint can decrypt).

Each key in the keys array is a hex-encoded string. An AES key must decode to 16, 24 or 32 bytes, which is 32, 48 or 64 hex characters. In ["aes-gcm", 0,...], the 0 is the position of the key in the keys array, starting at 0, so 0 uses the first key.


### Example partial config

### JSON
```json
{
    "keys": [
        "0e42519c0eda67c22c52b605ff41fde395880ebf6ed40a560b5f5ecc8183d26a"
    ],
    "transformations": [
        {
            "path": "/var/aes-nonce",
            "value": ["aes-gcm-nonce"]
        },
        {
            "path": "/body/aes-nonce",
            "value": ["hex", "$/var/aes-nonce"]
        },
        {
            "path": "/body/payment_method/encrypted-pan",
            "value": ["hex", ["aes-gcm", 0, "$/var/aes-nonce", "$number"]]
        }
    ]
}
```


## RSA

The Forward API supports RSA public key encryption. Taking advantage of this support requires using two functions: [rsa-public-key](/braintree/docs/reference/forward-api/functions#rsa-public-key) and any one amongst [rsa-pkcs1](/braintree/docs/reference/forward-api/functions#rsa-pkcs1), [rsa-oaep-sha1](/braintree/docs/reference/forward-api/functions#rsa-oaep-sha1) or [rsa-oaep-sha256](/braintree/docs/reference/forward-api/functions#rsa-oaep-sha256).


### Steps


- Send a[PEM-encoded](https://en.wikipedia.org/wiki/Privacy-enhanced_Electronic_Mail)RSA public key on the request.
- Encrypt your data usingrsa-pkcs1,rsa-oaep-sha1orrsa-oaep-sha256.


### Example

### bash
```bash
curl -i https://forwarding.sandbox.braintreegateway.com/ \
  -H "Content-Type: application/json" \
  -X POST \
  -u "${BRAINTREE_PUBLIC_KEY}:${BRAINTREE_PRIVATE_KEY}" \
  -d '{
    "merchant_id": "'"$BRAINTREE_MERCHANT_ID"'",
    "payment_method_nonce": "fake-valid-nonce",
    "debug_transformations": true,
    "url": "https://httpbin.org/post",
    "method": "POST",
    "data": {"public_key": "-----BEGIN PUBLIC KEY-----\nMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEA4c/yKBAkD8wbX7nNfDXL\nhL9pMKwBZhEnbPprRjeAX/lelso424gFSZtq4X3LFamrDN59cN2RHqj7so/aK7rW\nJJzj9y+lYxocJaNbyFXlZ9ctC0OcoqyqaTlKT0VmAa7EyQXtOsUy0r3nT1emdKTs\nvpz/3sFZPyWVIQ2oG/ea+QjzQvUTt8njp3l7D1txGJ+XdtGKrxJ0EuhLJNirDjlY\net33agZOQJTnUzhYA2TJsZNo9zCj9b6DyIfNVeCN0o00r/Hm5d6zlKemKbOKWtSS\ndY0wGqSZB+sew+tMZaWfSzij1FzGsfkVaG/VEeMgxZq7fYu+hCcFDDQlElwf1SwJ\nqwIDAQAB\n-----END PUBLIC KEY-----"},
    "config": {
      "name": "rsa_example",
      "methods": ["POST"],
      "url": "^https://httpbin\\.org/post$",
      "request_format": {"/body": "json"},
      "types": ["CreditCard"],
      "transformations": [
        {"path": "/body/card/encrypted_number", "value": ["hex", ["rsa-pkcs1", ["rsa-public-key", "$public_key"], "$number"]]}
      ]
    }
  }'
```
 Note that the result of RSA encryption is non-deterministic.


## TLS mutual authentication

**IMPORTANT**
 **Mutual TLS private keys are sensitive information and should always be transmitted securely.**   You should use the Forward API's [PGP public key](/braintree/docs/guides/extend/forward-api/pgp-key) to encrypt these certificates before submitting them for use with Forward API configs.

 The Forward API supports certificate-based TLS [mutual authentication](https://en.wikipedia.org/wiki/Mutual_authentication), commonly referred to as "client certificate authentication". In sandbox, a PEM-encoded [client_cert](/braintree/docs/reference/forward-api/forward#client_cert) and [client_key](/braintree/docs/reference/forward-api/forward#client_key) may be passed per-request. In production, a certificate and key will be loaded with the config if necessary.


### Example

### bash
```bash
curl -i https://forwarding.sandbox.braintreegateway.com/ \
  -H "Content-Type: application/json" \
  -X POST \
  -u "${BRAINTREE_PUBLIC_KEY}:${BRAINTREE_PRIVATE_KEY}" \
  -d '{
    "merchant_id": "'"$BRAINTREE_MERCHANT_ID"'",
    "payment_method_nonce": "fake-valid-nonce",
    "url": "https://httpbin.org/post",
    "method": "POST",
    "client_cert": "-----BEGIN CERTIFICATE-----\nMIIDnzCCAoegAwIBAgIUDVrlttvt2t7K/pinqmNyB1h1+skwDQYJKoZIhvcNAQEL\nBQAwXjELMAkGA1UEBhMCVVMxEzARBgNVBAgMCkNhbGlmb3JuaWExFjAUBgNVBAcM\nDVNhbiBGcmFuY2lzY28xEDAOBgNVBAoMB0V4YW1wbGUxEDAOBgNVBAMMB0V4YW1w\nbGUwIBcNMjYxMjE2MjEyMTA2WhgPMjEyNjExMjIyMTIxMDZaMF4xCzAJBgNVBAYT\nAlVTMRMwEQYDVQQIDApDYWxpZm9ybmlhMRYwFAYDVQQHDA1TYW4gRnJhbmNpc2Nv\nMRAwDgYDVQQKDAdFeGFtcGxlMRAwDgYDVQQDDAdFeGFtcGxlMIIBIjANBgkqhkiG\n9w0BAQEFAAOCAQ8AMIIBCgKCAQEAq13TWgi2VkC/wxwhNirzWA0Wampx6gtJbYg0\ndMutl/xqd9bCvAboPR0iE88XAFPx4B3G6+NA+A4QdiVvq001HgxGtoNpSEcNXpeW\nM5f+U9pS8QB93lMIUqkfvVAlVlG2njEdO8KymOE6fbVpYjDZiZIU7BPtTp1kwutE\n8tN2P81wrBfnpJ4ELfd/5e43X3WzAPZG8C0iP1SeHJkrVUCXN2TB8YTPrO7Mky3y\nEvFssFaZnd6YKo5hqRBi9+hnKRYYmUHblj80Zvqc/68Bm1R6uPvYVqzF3F5eqZ7M\nwGjHx5Rp5nVFojG7YPKXqD2vzD210fLoFQ1aoFfXGuM3Q/yiLwIDAQABo1MwUTAd\nBgNVHQ4EFgQUPDa/VULB4L/VUau0ukhlDpOmv8EwHwYDVR0jBBgwFoAUPDa/VULB\n4L/VUau0ukhlDpOmv8EwDwYDVR0TAQH/BAUwAwEB/zANBgkqhkiG9w0BAQsFAAOC\nAQEAQ/dMrW1FD6l1lp7VxS6lpiM525n9ipcgutkl+XFVz83CgiYL4eTkQVeBl9HF\nQkAtJuaiaGbSKOnNyfn4/JfwJulbNjPbcnjPv4+qxtx43LN7T9olWXhy4dz1qz0K\nj7gqLvEawUxWBpCAM/OHWqWm3qV/qxM451TPYMhEPJ+1fDQbLtrbuBRUXE/YZlPm\naAwXFT4/uvT6fDfnNpjDgRPNppbAd1J5+R5SoqPn8QRV9iOjS44YJtdUNmTi4F+D\nop9s9KZqnGAsZ2RhR9sdCpYIxZ9SuU3/JCxya4qGJxxXR9uknCUneaW5BZClUR/A\nQ9dhOdHLp7pXpJGKmJe3shN6sA==\n-----END CERTIFICATE-----",
    "client_key": "-----BEGIN PRIVATE KEY-----\nMIIEvQIBADANBgkqhkiG9w0BAQEFAASCBKcwggSjAgEAAoIBAQCrXdNaCLZWQL/D\nHCE2KvNYDRZqanHqC0ltiDR0y62X/Gp31sK8Bug9HSITzxcAU/HgHcbr40D4DhB2\nJW+rTTUeDEa2g2lIRw1el5Yzl/5T2lLxAH3eUwhSqR+9UCVWUbaeMR07wrKY4Tp9\ntWliMNmJkhTsE+1OnWTC60Ty03Y/zXCsF+ekngQt93/l7jdfdbMA9kbwLSI/VJ4c\nmStVQJc3ZMHxhM+s7syTLfIS8WywVpmd3pgqjmGpEGL36GcpFhiZQduWPzRm+pz/\nrwGbVHq4+9hWrMXcXl6pnszAaMfHlGnmdUWiMbtg8peoPa/MPbXR8ugVDVqgV9ca\n4zdD/KIvAgMBAAECggEAUzkEQQfVIWtdlbAuEuPl/R+SAMlEHEEx/k81Bnm6CwNL\nY3q5ZN5H4BIrcApVJdQetdRQPFPHxA/0f6QrqLocr0SP/Ogx86eJ/yPIDrNkkK2J\nNUCjYBrcAmTfJK3tDBAwC4BXraOe368WHGHDVavaobx/i60bxN+cRStD91ep6E6c\n2ZzlpJQzgL8S7rVuoUUEPUzGmViVmQg4O7EWyScAbQbDQBze1tyJuPpqdoZHsGWJ\nLLhM4gA01MNdPOtgJtqmOaD8dwpcg7HCiCYaR5QCRhgC9xL9h4pzSPHhYG02wCSv\ngkP7Beod1bVrhh+gnIKHEARTtbArS5JbrxXF9ISB+QKBgQDsW96qrMlgokJVSbe4\nF2uboO1pq1VYCFWYm4vxUuHmyxFLnmMWFdfDQ20nXEF/ROJbvR8RXPSrRnqkl5Sw\nhLMKZINE0wqUmPBnugXYxp9Pg+7IWZ1Xlaoyjtke/N/js+zNePsTreb0hAj/mndr\n3wcijb9LM8cEVSddXZPI1Pm9GQKBgQC5m1rH6tRsz6QqVZ8WFrdjsSba1K9S/87i\nRmB1nuQuHMqx2cGo1HpWyPgrvLOiOZhyxNytzIajk3FX6u3jUjar7hcFV6e6cKJY\nrgGVsTjbGDSK9W53W10DBypIUpCltrffnT0m2eu6/xIQ9xphgky77/LE+uLCrAjA\nWTwzCwx6hwKBgEftjU2TV5U4y8b4sBgtyGmMB7PomAg6QRI4A9ZkyqpZkeHZSX4n\nF4osssMPqD76z4frfdDi4PJeeGQuXOl6+KFpBSmkr8uY31AxpCXcDA8+ryP5YZCN\n00WfgyOTAO9iieXds0rB2U7//10JvN3u+VTinhxcnWwMHfajy52KcpXBAoGAUaBn\nHkDCR1BSLGQXYMmAwZEpO1gJ+wCRZaX5ygCk7TqwUeMobi1z2DLuIZ4Niiy2RNMb\nEjw+gjXXxQiGslB3xskgyrKwCyh53XI5NDIKhSByCyLBADDoCOrfx4q4Hojq+KbY\nO/ve1hBTS67ApV1+jbCLHeIQU/kAqEcWWIRlaoUCgYEAjtRDyUGZlHSaFZrNsd93\nBdQ1MbmYzBjL3gTNKx0DcfOtCMZFNium7HwsuGOXWTV7KskBo9b3JFxo31/rilim\nQS6U3GgrAkoFGYeQk5Wbnri/BRA1ifaIukuP4ZJffgVuQyijBpQplANopFJgXO2p\nULv3jBX1Pil6sboyngoTbjo=\n-----END PRIVATE KEY-----",
    "config": {
      "name": "tls_mutual_auth_example",
      "methods": ["POST"],
      "url": "^https://httpbin\\.org/post$",
      "request_format": {"/body": "json"},
      "types": ["CreditCard"],
      "transformations": []
    }
  }'
```


## Additional Features

You can find additional signing and encryption features in the [functions](/braintree/docs/reference/forward-api/functions) reference.



[Next Page:PGP Public Key→](/braintree/docs/guides/extend/forward-api/pgp-key)

