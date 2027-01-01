<!-- Source URL: https://docs.stripe.com/payments/vault -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Stripe Vault

Store payment credentials for payments processed on Stripe, on other processors, or made by AI agents.

When a customer saves a card with Stripe Payments, Stripe Vault securely stores the card details. You get a Stripe `PaymentMethod` ID that you can use to make future payments without handling the card number, and Stripe replaces the card details with a [token](https://docs.stripe.com/security.md#dedicated-card-technology). Stripe can also update eligible saved cards when they expire or the issuer replaces them, so customers don’t have to enter their details again.

With the Vault and Forward API, you can use saved cards to process payments through another provider while Stripe keeps the card details secure. For AI purchases, agentic tokens let agents pay on a customer’s behalf without seeing or storing the card number.

## What you can do with Stripe Vault 

With Stripe Vault, you can:

- **Protect card data**: Stripe is certified as a [PCI Service Provider Level 1](https://docs.stripe.com/security.md). Stripe encrypts card numbers with AES-256 and keeps the keys that decrypt them separate from the card numbers themselves. Keeping card numbers off your servers reduces the scope of your PCI DSS assessment.

- **Keep saved cards up to date**: When a card issuer replaces a card, [Card account updater](https://docs.stripe.com/payments/cards/overview.md#automatic-card-updates) can retrieve the new card number or expiration date from participating issuers. This can help prevent failed renewals, including for cards you send to another processor.

- **Use network tokens for payment acceptance**: Stripe provisions and manages [network tokens](https://stripe.com/guides/understanding-benefits-of-network-tokens) on your behalf. For eligible payments, Stripe can send a token issued by the card network instead of the card number, without a separate integration with each network. Lifecycle updates from card networks can help keep tokens current when the underlying card number or expiration date changes.

## How it works 

A customer agrees to let you save their card for future payments, such as when a subscription renews or when they want to check out without providing their payment credentials again. When they enter their card details in [Checkout](https://docs.stripe.com/payments/checkout.md) or the [Payment Element](https://docs.stripe.com/payments/payment-element.md), the card number goes directly to Stripe.

Stripe saves the card as a [PaymentMethod](https://docs.stripe.com/api/payment_methods.md) associated with your `Customer`. For each later payment, your integration uses the same `PaymentMethod` ID, even when Stripe uses a network token to process the payment.

### Use saved credentials with other processors 

With the [Vault and Forward API](https://docs.stripe.com/payments/vault-and-forward.md), you can send saved card details directly to a supported processor or an eligible PCI-compliant backup vault. You must have a dedicated Stripe account team. Contact them to request access.

### Vault for agents with agentic tokens 

Agentic tokens are available in private preview. If you build an agent platform, you can use an eligible card saved on your Stripe account or collect a new one. When a customer approves a purchase, your agent can pay with an agentic token and a single-use code for the approved amount instead of the card number. To review enrollment requirements and start using agentic tokens, see [Agentic tokens](https://docs.stripe.com/agentic-commerce/concepts/agentic-tokens.md).

### Store cards without processing payments on Stripe 

### Register interest

Enter your email to hear about availability.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/payments/vault" \
  -d '{"email": "EMAIL", "preview": "vault_independent_storage_preview"}'
```

## See also

- [Import card data](https://docs.stripe.com/get-started/data-migrations/pan-import.md)
- [Export card data](https://docs.stripe.com/get-started/data-migrations/pan-export.md)
- [Card data security](https://docs.stripe.com/security.md#dedicated-card-technology)
- [PCI compliance](https://docs.stripe.com/security/guide.md)
