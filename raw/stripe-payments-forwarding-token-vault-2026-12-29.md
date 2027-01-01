<!-- Source URL: https://docs.stripe.com/payments/forwarding-token-vault -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Forward card details to your own token vault

Update your in-house vault with card details stored on Stripe.

Create a [PaymentMethod](https://docs.stripe.com/api/payment_methods.md) and [forward](https://docs.stripe.com/api/forwarding/request.md) the payment method to your token vault.

> #### Request access
> 
> To use the Vault and Forward API, you must have a dedicated Stripe account team. Contact your account team to request access.

Forward card details to your own token vault (See full diagram at https://docs.stripe.com/payments/forwarding-token-vault)

```text
[Server] -- Create a PaymentMethod --> [Stripe]
[Stripe] -- Stripe returns a PaymentMethod object --> [Server]
[Server] -- Call the Vault and Forward API with the PaymentMethod you provide --> [Stripe]
[Stripe] -- Stripe forwards the request with card data --> [Token vault]
[Token vault] -- Token vault endpoint returns a response --> [Stripe]
[Stripe] -- Stripe redacts identified PCI sensitive data and relays the response --> [Server]
```

## Vault destination examples

Your token vault can run on your own infrastructure, or a vault provider can operate it for you. Stripe supports the following vault destination URL formats and other destinations that meet the [vault API requirements](https://docs.stripe.com/payments/forwarding-token-vault.md#configuring-in-house-vault):

- **Basis Theory**:
  - `api.basistheory.com/connections/stripe-forward/tokenize`
- **Evervault**:
  - `[prefix].relay.evervault.app`
- **PCI Vault**:
  - `api.pcivault.io/v1/capture/stripe`
- **TokenEx**:
  - `tgapi.tokenex.com/Tokenize/Proxy/[ProfileID]`
- **VGS (Very Good Security)**:
  - `[prefix].live.verygoodproxy.com/cards`

Use the full HTTPS destination URL, including any required path and account-specific values. Follow the [vault setup requirements](https://docs.stripe.com/payments/forwarding-token-vault.md#configuring-in-house-vault). If Dashboard onboarding isn’t available for your integration, contact your account team to configure your vault.

## Create a PaymentMethod

To collect card details and send them to Stripe for use with the Vault and Forward API, use the Payment Element to create [a PaymentMethod](https://docs.stripe.com/payments/finalize-payments-on-the-server-legacy.md?type=payment#create-pm). After you create a PaymentMethod, we automatically store card details in Stripe’s PCI compliant vault. If you have your own front end, you can still use the Vault and Forward API by [creating a PaymentMethod directly](https://docs.stripe.com/api/payment_methods/create.md).

## Create a ForwardingRequest

Pass the PaymentMethod ID to the Request endpoint on your server. Stripe provides a test endpoint (`https://forwarding-api-demo.stripedemos.com/tokens`) and a test payment method (`pm_card_visa`) to verify that you can successfully retrieve card credentials from Stripe’s vault. Send the card details to this test endpoint before you connect your integration with your in-house vault.

```curl
curl https://api.stripe.com/v1/forwarding/requests \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d payment_method=pm_card_visa \
  --data-urlencode "url=https://forwarding-api-demo.stripedemos.com/tokens" \
  -d "request[headers][0][name]=Authorization" \
  -d "request[headers][0][value]=Bearer eyJhbGciOiJIUzI1NiJ9.Zm9yd2FyZGluZy1hcGktZGVtbw.2qoK37CNBmMjMDRERSYUSE-YrjsTgGhHnxMeqOxjrAg" \
  --data-urlencode "request[body]={\"metadata\":{\"reference\":\"Your Token Reference\"},\"card\":{\"number\":\"\",\"exp_month\":\"\",\"exp_year\":\"\",\"cvc\":\"\",\"name\":\"\"}}" \
  -d "replacements[0]=card_number" \
  -d "replacements[1]=card_expiry" \
  -d "replacements[2]=card_cvc" \
  -d "replacements[3]=cardholder_name"
```

## Configure your in-house token vault endpoint

To receive Primary Account Numbers (PANs) from the Vault and Forward API, your token vault must comply with the following specifications.

### PCI compliance

Verify that your vault is PCI compliant and provide your Stripe account team with a valid PCI Attestation of Compliance. You must renew the attestation annually.

### API Requirements

Your vault must contain HTTPS-based APIs that accept JSON and return JSON responses; other formats, such as XML or ISO 8583, aren’t supported.

Make sure that the API contains a single, static URL. Configure this in the Vault and Forward API for security measures. Don’t change it between requests.

### Authentication

Use the Vault and Forward API to authenticate with your vault using HTTP header based authentication schemes, including bearer tokens.

Make sure that every forwarded API call includes the authentication header to authenticate with your vault.

We don’t support client certificate authentication.

### Request headers

You can include additional headers in requests forwarded to your vault only if your vault configuration explicitly supports them. Before you start your integration, ask your Stripe account team to confirm that the required additional headers are properly configured. Additionally, make sure that the headers don’t include any sensitive information, except for the bearer token.

### Request body

Make sure that your vault receives a JSON object with the following shape.

```json
{
  "card": {
    "number": "4242424242424242",
    "exp_month": "12",
    "exp_year": "2023",
    "name": "John Doe",
    "cvc": "123"
  },
  "metadata": {
    // Put your additional fields here
  }
}
```

You can include additional fields as needed under the metadata key in this request. We pass them through without any additional processing.

The Vault and Forward API places the decrypted data into the following fields:

| Field name | Type | Description |
| --- | --- | --- |
| `number` | String | The 15- or 16- digit PAN of the card. |
| `exp_month` | String | Two-digit number representing the card’s expiration month. |
| `exp_year` | String | Four-digit number representing the card’s expiration year. |
| `name` | String | The cardholder name. |
| `cvc` | String | The card verification value. This only becomes available for the first API request to Stripe after tokenization. We remove this information from our system after a short time period. Don’t store this value. |

You don’t need to support all of these fields in your vault. The Vault and Forward API places values into the request only if they’re present in the request body that you send to the Vault and Forward API. Additionally, you can include additional fields in the request body, which the Vault and Forward API passes to the receiving endpoint.

### Response body

The Vault and Forward API doesn’t require any response body from your vault. If you provide a body, we return it to the caller of the Vault and Forward API. Don’t include any sensitive fields in your response.

### Response codes

The Vault and Forward API treats any response as a “success” and returns the same response code sent by the token vault endpoint back to the caller through Stripe. For example, when the upstream returns a status code of `400` to Stripe, the Vault and Forward API responds with a status code of `200`. The response body includes the upstream’s `400` response and error message.

## Verify your integration with your token vault

To confirm the correct functionality of your integration with the vault endpoint, replace Stripe’s endpoint with your vault configuration. Then, initiate a ForwardingRequest using the PaymentMethod you created.

There is a 15-second timeout for this request.

## Update your token vault with the latest credentials

Listen to Stripe webhooks to [learn if a card has been updated](https://docs.stripe.com/payments/cards/overview.md#automatic-card-updates). Call the Vault and Forward API to forward the updated PaymentMethod to your token vault.
