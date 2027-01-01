<!-- Source URL: https://docs.stripe.com/agentic-commerce/concepts/agentic-tokens -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Agentic tokens

The Stripe vault for agents provisions agentic tokens and single-use cryptograms for agent-initiated purchases.

Agentic tokens are network tokens bound to your agent platform instead of a specific business. Provisioning agentic tokens is a multi-step process completed with separate API calls to Stripe. The first call registers the card and creates a purchase mandate by creating a [SharedPaymentIssuedToken](https://docs.stripe.com/api/shared-payment/issued-token.md) (SPT). Each later call resolves the SPT to retrieve the agentic token and a single-use cryptogram for a specific amount.

Stripe integrates with Visa Intelligent Commerce and Mastercard Agent Pay on your behalf.

## Before you begin

Agentic tokens are available to select users in private preview. Contact your Stripe representative or [Stripe support](https://support.stripe.com/contact) for access.

- By using agentic tokens, you agree to the [Stripe Agentic Commerce Agent Services](https://stripe.com/legal/ssa-service-terms#stripe-agentic-commerce-agent-services-preview) and [Stripe Orchestrated Services](https://stripe.com/legal/ssa-service-terms#stripe-orchestrated-services) terms.
- If you don’t already have a Stripe account, [create one](https://stripe.com/register).
- Create your [Stripe profile](https://docs.stripe.com/get-started/account/profile.md) in the Dashboard.
- Complete [agent enrollment](https://docs.stripe.com/agentic-commerce/concepts/agentic-tokens.md#agent-enrollment) with Stripe and obtain your token requestor IDs (TRIDs).

## How agentic tokens work

An agentic token is bound to the agent platform that requested it. Stripe enrolls the card on its first use by your agent. For later SPTs using the same card, Stripe reuses the enrollment.

The integration has two steps:

1. Enroll the card and provide mandate details for the approved purchase.
2. Resolve the SPT to retrieve the agentic token number and a cryptogram for the amount of each purchase.

Each cryptogram is single-use. You can resolve the same SPT more than once until the amounts you reserve reach its `usage_limits[max_amount]`.

Issued token resolve flow (See full diagram at https://docs.stripe.com/agentic-commerce/concepts/agentic-tokens)

```text
[Customer] -- Select a card and approve the purchase --> [Agent platform]
[Agent platform] -- Create an SPT with purchase limits --> [Stripe]
[Stripe] -- Enroll the card --> [Card network]
[Stripe] -- Return the SPT --> [Agent platform]
[Agent platform] -- Resolve the SPT for the purchase --> [Stripe]
[Stripe] -- Request a single-use payment credential --> [Card network]
[Stripe] -- Return the agentic token and cryptogram --> [Agent platform]
```

### Agent enrollment and token requestor ID 

Each card network needs a token requestor ID (TRID) for your agent platform before it can issue agentic tokens. During onboarding, Stripe enrolls your platform with each network and provisions your TRIDs.

## Choose a funding source

To initiate the agentic token flow, provide a Stripe [Issuing card](https://docs.stripe.com/api/issuing/cards/create.md) or card `PaymentMethod` ID.

#### Stripe Issuing card

Use a card you issued with Stripe Issuing.

1. [Create an Issuing card](https://docs.stripe.com/api/issuing/cards/create.md) for your customer or use an existing one.
2. Pass the Issuing card ID as `issuing_card` when you create the SPT.

#### Card you collect

If you don’t already have a valid `PaymentMethod` on file for your customer, first collect and save new card details. You can then pass the resulting `PaymentMethod` ID as `payment_method` when you create the SPT.

If you want to send raw card details directly through the API, contact your account representative or [Stripe support](https://support.stripe.com/contact) to provide your [PCI Attestation of Compliance](https://stripe.com/guides/pci-compliance).

### Collect the customer’s payment details 

Agentic tokens support only Visa and Mastercard cards. Choose a collection guide for your integration:

- [Checkout Sessions](https://docs.stripe.com/agentic-commerce/agents/checkout.md?payment-ui=embedded-components), with instructions for embedded form and Elements.
- [Elements with the Intents APIs](https://docs.stripe.com/agentic-commerce/agents/elements.md), using a SetupIntent to save a card without charging it.

Both guides cover payment method restrictions, card brand filtering, and retrieving the saved `PaymentMethod`. After collection, use its ID to [enroll the card and provide mandate details](https://docs.stripe.com/agentic-commerce/concepts/agentic-tokens.md#enroll-the-card).

#### Saved payment method

1. Use a card `PaymentMethod` already stored on your Stripe account.
2. Pass its ID as `payment_method` when you create the SPT. If the card is already enrolled for your agent platform, Stripe reuses the agentic token.

## Enroll the card and provide mandate details

Use the first call to start registering a purchase mandate, which describes the approved purchase, business, and spending limits. The request creates a `SharedPaymentIssuedToken` (SPT) that you use to retrieve credentials.

If this is the card’s first use with your agent platform’s TRID, Stripe enrolls the card with the network. The network might require the customer to perform an identity-verification step-up during enrollment.

Set `payment_method` or `issuing_card` based on your funding source. Set `usage_limits[expires_at]` to a future Unix timestamp for the approved purchase window. The `return_url` lets the customer return to your application after identity verification if it’s required.

You must provide `seller_details`, `customer_details`, and `device_details` when creating the SPT or when retrieving a credential. These parameters provide card network mandate details for the approved purchase:

- `seller_details`: The seller’s name and URL, with the purchased product names in `line_items`.
- `customer_details`: The cardholder on whose behalf your agent completes the approved purchase. Supply their email, preferred language as a lowercase two-letter ISO 639-1 code in `preferred_language`, and two-letter ISO 3166-1 country code in `address[country]`.
- `device_details`: The customer’s device and session in your agent application. Supply the session’s IP address and user agent string, device identifier, client application name, and device type, brand, and model. Provide `screen_height` and `screen_width` together as integers in pixels.

```curl
curl https://api.stripe.com/v1/shared_payment/issued_tokens \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -d "payment_method={{PAYMENT_METHOD_ID}}" \
  --data-urlencode "return_url=https://example.com/agent-checkout/return" \
  -d "seller_details[name]=Flower Stickers Emporium" \
  --data-urlencode "seller_details[url]=https://example.com" \
  -d "seller_details[line_items][0][product_name]=Flower sticker pack" \
  --data-urlencode "customer_details[email]=agentic-token-test@example.com" \
  -d "customer_details[preferred_language]=en" \
  -d "customer_details[address][country]=US" \
  -d "device_details[ip_address]=192.168.1.1" \
  --data-urlencode "device_details[user_agent]=Mozilla/5.0" \
  -d "device_details[device_id]=42324421abcd47ab8597f451d5b8abc6" \
  -d "device_details[screen_height]=1400" \
  -d "device_details[screen_width]=1600" \
  -d "device_details[application_name]=Agentic Tokens App" \
  -d "device_details[type]=mobile" \
  -d "device_details[brand]=Apple" \
  -d "device_details[model]=iPhone 16 Pro Max" \
  -d "usage_limits[currency]=usd" \
  -d "usage_limits[max_amount]=5000" \
  -d "usage_limits[expires_at]={{EXPIRES_AT}}"
```

Save the ID of the returned SPT for subsequent requests.

```json
{
  "id": "{{SHARED_PAYMENT_TOKEN_ID}}",
  "object": "shared_payment.issued_token",
  "livemode": false,
  "status": "active",
  "next_action": null,
  "usage_limits": {
    "currency": "usd",
    "max_amount": 5000,
    "expires_at": 1798588800
  },
  "usage_details": {
    "amount_captured": {
      "value": 0,
      "currency": "usd"
    }
  }
}
```

### API parameters 

For supported request parameters, see [Create a SharedPaymentIssuedToken](https://docs.stripe.com/api/shared-payment/issued-token/create.md). Select the preview API version enabled for your account.

### Handle identity verification 

Card enrollment can require the customer to verify their identity. When SPT response has `status: requires_action` with a `next_action` type of `redirect_to_url`, redirect the customer to `next_action.redirect_to_url.url`. After they return to your `return_url`, retrieve the SPT to confirm its current status. A redirect alone doesn’t confirm successful verification. You can also use the `shared_payment.issued_token.active` webhook as a signal to retrieve the current SPT.

```json
{
  "id": "{{SHARED_PAYMENT_TOKEN_ID}}",
  "object": "shared_payment.issued_token",
  "status": "requires_action",
  "next_action": {
    "type": "redirect_to_url",
    "redirect_to_url": {
      "url": "https://hooks.stripe.com/...",
      "return_url": "https://example.com/agent-checkout/return"
    }
  }
}
```

Hosted identity verification flow: the agent platform creates an SPT, redirects the customer to Stripe for verification, and confirms that the SPT is active before continuing. (See full diagram at https://docs.stripe.com/agentic-commerce/concepts/agentic-tokens)

```text
[Agent platform] -- Create SPT with return_url --> [Stripe]
[Stripe] -- Return requires_action and hosted verification URL --> [Agent platform]
[Agent platform] -- Direct customer to next_action.redirect_to_url.url --> [Customer]
[Customer] -- Complete hosted verification --> [Stripe]
[Stripe] -- Redirect to return_url --> [Customer]
[Customer] -- Return to your application --> [Agent platform]
[Agent platform] -- Retrieve SPT and confirm status is active --> [Stripe]
```

You can’t resolve an SPT while its status is `requires_action`. The SPT becomes usable once enrollment verification completes and the SPT status is `active`.

## Retrieve the agentic token and cryptogram

Retrieve payment credentials using the issued token resolve endpoint. If the SPT is in `requires_action` and awaiting verification, follow [Handle identity verification](https://docs.stripe.com/agentic-commerce/concepts/agentic-tokens.md#handle-id-and-v).

Set `amount_reserved` to the purchase amount, as a positive integer in the smallest currency unit. Stripe uses the currency from the SPT’s `usage_limits[currency]`. For example, on an SPT created with `usd`, an `amount_reserved` of `2000` reserves 20.00 USD. If you omit `amount_reserved`, Stripe reserves the full remaining amount.

```curl
curl https://api.stripe.com/v1/shared_payment/issued_tokens/{{SHARED_PAYMENT_TOKEN_ID}}/resolve \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -d amount_reserved=2000
```

```json
{
  "id": "{{SHARED_PAYMENT_TOKEN_ID}}",
  "object": "shared_payment.issued_token",
  "payment_method_details": {
    "type": "card",
    "card": {
      "brand": "visa",
      "last4": "5627",
      "credentials": {
        "type": "agentic_token",
        "agentic_token": {
          "number": "4343434343434343",
          "exp_month": "12",
          "exp_year": "2030",
          "cryptogram": {
            "type": "DTVV",
            "value": "555"
          }
        }
      }
    }
  },
  "usage_details": {
    "amount_captured": {
      "value": 0,
      "currency": "usd"
    }
  }
}
```

Use the returned `number`, `exp_month`, `exp_year`, and single-use cryptogram for the purchase. Treat these values as sensitive payment credentials. Don’t log them or expose them outside the payment flow.

### Resolve an SPT more than once 

To pay for more than one purchase under the same mandate, resolve the SPT again with the next purchase’s `amount_reserved`. Each resolve returns a new single-use cryptogram for its amount. For example, after you reserve 2000 (20.00 USD) from a `max_amount` of 5000 (50.00 USD), you can reserve up to 3000 (30.00 USD) more.

The SPT stays `active` while part of its `max_amount` remains. When the reserved total reaches `max_amount`, Stripe deactivates the SPT.

## Check status and usage

Retrieve the SPT to check its `status` and usage. The response doesn’t include credentials.

```curl
curl https://api.stripe.com/v1/shared_payment/issued_tokens/{{SHARED_PAYMENT_TOKEN_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview"
```

| Status | Meaning |
| --- | --- |
| `active` | You can resolve the SPT. |
| `requires_action` | The customer must complete the action in `next_action` before you continue. |
| `deactivated` | You can’t resolve the SPT. Inspect `deactivated_reason` for the reason. This status is terminal. |

## Revoke an SPT

Revoke the SPT to stop future credential resolution. Revocation doesn’t cancel credentials already returned or revoke the underlying agentic token for the card. Don’t treat a successful revoke as confirmation that outstanding payment credentials are unusable.

```curl
curl -X POST https://api.stripe.com/v1/shared_payment/issued_tokens/{{SHARED_PAYMENT_TOKEN_ID}}/revoke \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview"
```

## Handle errors

The API returns an HTTP `400` error for the conditions below, including network credential failures and challenges:

- The `amount_reserved` is greater than the amount remaining on the SPT.
- The SPT has a `deactivated` status, for example because you already reserved its full `usage_limits[max_amount]`.
- Stripe can’t resolve the payment method into a usable credential.
- Your account can’t use the requested private preview parameters or API mode.

## Listen for webhooks

Listen for SPT status changes and retrieve the SPT to determine your next action. [Verify webhook signatures](https://docs.stripe.com/webhooks.md#verify-events) to confirm that events come from Stripe.

| Event | Meaning |
| --- | --- |
| `shared_payment.issued_token.active` | The SPT is ready to resolve, including after the customer completes required verification. |
| `shared_payment.issued_token.requires_action` | The customer must complete a step-up. Handle `next_action` on the SPT. |
| `shared_payment.issued_token.deactivated` | The SPT has a terminal status after revocation, consumption, expiration, or reservation of its full `max_amount`. |

## Test your integration 

In test mode, requests don’t reach the networks. Instead, Stripe simulates the response and returns a simulated agentic token credential that you can’t charge.

Use a test secret key and follow these steps:

1. [Create an SPT](https://docs.stripe.com/agentic-commerce/concepts/agentic-tokens.md#enroll-the-card) with `payment_method` set to one of the test payment methods below. The SPT is `active` immediately.
2. [Resolve the SPT](https://docs.stripe.com/agentic-commerce/concepts/agentic-tokens.md#resolve-multiple-times) with an `amount_reserved`. The response contains a test agentic token and a newly created cryptogram.
3. Resolve again for the next purchase. You get the same token number with a new cryptogram value. Limits apply in the same manner as live mode—when the reserved total reaches `usage_limits[max_amount]`, Stripe deactivates the SPT and the next resolve returns an error.

### Choose a test payment method 

#### pm_card_visa

This test simulates enrolling and retrieving a Visa credential. Every resolve returns the same agentic token with a `DTVV` cryptogram.

- Agentic token `number`: ends in `1638`
- Cryptogram `type`: `DTVV`
- Card `brand` and `last4`: `visa` and `4242`

#### pm_card_mastercard

This test simulates enrolling and retrieving a Mastercard credential. Every resolve returns the same agentic token with a `DTVC` cryptogram.

- Agentic token `number`: ends in `0103`
- Cryptogram `type`: `DTVC`
- Card `brand` and `last4`: `mastercard` and `4444`

Each test card always maps to the same test agentic token, so `number` won’t change between resolves. The cryptogram is a random 3-digit code and changes between resolves. In test mode, Stripe doesn’t validate `seller_details`, `customer_details`, or `device_details`, but send these fields anyway so your test mode requests match live mode.

Test agentic tokens and cryptograms aren’t real payment credentials and you can’t use them in a charge. Use live mode to test an authorization with a card network.

Only `pm_card_visa` and `pm_card_mastercard` simulate an agentic token. Other test cards, including other Visa and Mastercard test numbers, don’t return a simulated agentic token.

## See also

- [Shared payment issued token API reference](https://docs.stripe.com/api/shared-payment/issued-token.md)
- [Create a PaymentMethod from an Issuing card](https://docs.stripe.com/issuing/cards/create-payment-method.md)
