<!-- Source URL: https://docs.stripe.com/agentic-commerce/agents/link-agent-wallet/ucp-checkout -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Enable in-agent shopping with Link CLI and Universal Commerce Protocol gateway

Let customers find products and complete checkout within your agent.

Use Link CLI to connect your agent to the Stripe UCP gateway. Your agent can use the Universal Commerce Protocol (UCP) to find products and complete purchases from participating sellers that [share their catalogs with Stripe](https://docs.stripe.com/agentic-commerce/sellers/use-cases/retail/catalog.md) and support UCP checkout.

> #### Invite-only access
> 
> The Stripe UCP gateway is in private preview and available by invitation only.

## Before you begin

- By using this service, you agree to the [Stripe Agentic Commerce Agent Services](https://stripe.com/legal/ssa-service-terms#stripe-agentic-commerce-agent-services-preview) terms.
- [Install Link CLI](https://github.com/stripe/link-cli#installation) version 1.7.1 or later.
- Connect your agent to the customer’s Link account. Run `link-cli auth login`, then ask the customer to approve the connection in Link.
- (Optional) To show your app’s name and logo on the approval prompt, [register your own OAuth client](https://docs.stripe.com/agentic-commerce/agents/link-agent-wallet/oauth.md#register-an-oauth-client).

## How it works 

Use Link CLI to complete these steps in your agent:

1. [Find a product](https://docs.stripe.com/agentic-commerce/agents/link-agent-wallet/ucp-checkout.md#find-a-product): Search the catalogs that [sellers share with Stripe](https://docs.stripe.com/agentic-commerce/sellers/use-cases/retail/catalog.md). Each result includes the seller’s profile ID and a SKU for every product variant.
2. [Create a checkout](https://docs.stripe.com/agentic-commerce/agents/link-agent-wallet/ucp-checkout.md#create-a-checkout): Link uses the customer’s saved contact details and, when available, their complete default shipping address. Update the checkout if you need to change the address or select a shipping option.
3. [Request payment approval](https://docs.stripe.com/agentic-commerce/agents/link-agent-wallet/ucp-checkout.md#request-payment-approval): When the checkout is `ready_for_complete`, create a spend request for the final total, then show the customer the approval link.
4. [Complete the checkout](https://docs.stripe.com/agentic-commerce/agents/link-agent-wallet/ucp-checkout.md#complete-the-checkout): After the customer approves the spend request, complete the checkout.

Your agent finds a product, sets up checkout, and completes the purchase after the customer approves payment. (See full diagram at https://docs.stripe.com/agentic-commerce/agents/link-agent-wallet/ucp-checkout)

```text
[Agent] -- Search for products --> [Link]
[Link] -- Return the seller profile ID and SKU --> [Agent]
[Agent] -- Create or update checkout --> [Link]
[Link] -- Send checkout details --> [Stripe UCP]
[Stripe UCP] -- Return fulfillment options and totals --> [Link]
[Link] -- Return checkout details --> [Agent]
[Agent] -- Create a spend request for the final total --> [Link]
[Agent] -- Show the approval link --> [Customer]
[Customer] -- Approve the spend request --> [Link]
[Agent] -- Poll until the customer approves --> [Link]
[Agent] -- Complete checkout with the approved spend request ID --> [Link]
[Link] -- Submit a shared payment token --> [Stripe UCP]
[Stripe UCP] -- Return the checkout result --> [Link]
[Link] -- Return the checkout result --> [Agent]
```

## Find a product 

Search for products with `link-cli ucp catalog search`. To search for sample products, add `--test`. Checkout commands use live mode.

```bash
link-cli ucp catalog search --query "wool socks" --format json
```

The CLI returns the search results as JSON. Each product includes its purchasable `variants`, such as sizes or colors.

```json
{
  "data": [
    {
      "id": "prod_001",
      "brand": "Example Wool",
      "first_option_sale_price": null,
      "first_variant_color": "Grey",
      "first_variant_image": "https://example.com/socks.jpg",
      "first_variant_price": {
        "amount": 2400,
        "currency": "usd"
      },
      "first_variant_size": "M",
      "name": "Wool Socks (2-Pack)",
      "options": [
        {
          "name": "Color",
          "values": [
            { "available": true, "exists": true, "label": "Grey" }
          ]
        },
        {
          "name": "Size",
          "values": [
            { "available": true, "exists": true, "label": "M" },
            { "available": true, "exists": true, "label": "L" }
          ]
        },
        {
          "name": "Condition",
          "values": [
            { "available": true, "exists": true, "label": "new" }
          ]
        }
      ],
      "product_category": null,
      "url": "https://example.com/socks",
      "variants": [
        {
          "availability": { "status": "in_stock" },
          "brand": "Example Wool",
          "color": "Grey",
          "condition": "new",
          "description": "Two pairs of soft wool socks.",
          "image_link": "https://example.com/socks.jpg",
          "item_group_id": "prod_001",
          "link": "https://example.com/socks",
          "merchant_name": "Example Goods",
          "merchant_sku": "sock-m",
          "price": { "amount": 2400, "currency": "usd" },
          "profile_id": "profile_001",
          "selected_options": [
            { "label": "Grey", "name": "Color" },
            { "label": "M", "name": "Size" },
            { "label": "new", "name": "Condition" }
          ],
          "size": "M",
          "title": "Wool Socks (2-Pack), M"
        },
        {
          "availability": { "status": "in_stock" },
          "brand": "Example Wool",
          "color": "Grey",
          "condition": "new",
          "description": "Two pairs of soft wool socks.",
          "image_link": "https://example.com/socks.jpg",
          "item_group_id": "prod_001",
          "link": "https://example.com/socks",
          "merchant_name": "Example Goods",
          "merchant_sku": "sock-l",
          "price": { "amount": 2400, "currency": "usd" },
          "profile_id": "profile_001",
          "selected_options": [
            { "label": "Grey", "name": "Color" },
            { "label": "L", "name": "Size" },
            { "label": "new", "name": "Condition" }
          ],
          "size": "L",
          "title": "Wool Socks (2-Pack), L"
        }
      ]
    }
  ],
  "has_more": true
}
```

## Create a checkout 

Create a checkout for the selected variant:

- Set `--business` to the variant’s `profile_id`.
- Set `id` in `--line-item` to the variant’s `merchant_sku`.

If you omit `--buyer` and `--fulfillment`, Link uses the customer’s contact details and shipping address.

```bash
link-cli ucp checkout create \
  --business profile_001 \
  --line-item 'id:sock-m,quantity:1' \
  --format json
```

Save the checkout `id` from the response. Check `messages` for seller feedback, such as an invalid address or an unavailable item. Review `fulfillment` for the selected destination and shipping option for each group of items.

In this example, the seller offers Standard shipping but hasn’t selected it. The response shows only the fields you need for the next step.

```json
{
  "id": "rcs_example",
  "status": "incomplete",
  "currency": "USD",
  "line_items": [
    {
      "id": "li_example",
      "item": {
        "id": "sock-m",
        "title": "Wool Socks (2-Pack), M",
        "price": 2400
      },
      "quantity": 1
    }
  ],
  "fulfillment": {
    "methods": [
      {
        "id": "method_001",
        "type": "shipping",
        "selected_destination_id": "dest_001",
        "groups": [
          {
            "id": "group_001",
            "line_item_ids": ["li_example"],
            "options": [
              {
                "id": "shr_example",
                "title": "Standard",
                "totals": [{ "amount": 500, "type": "total" }]
              }
            ],
            "selected_option_id": null
          }
        ]
      }
    ]
  },
  "messages": [
    { "type": "error", "content": "Select a fulfillment option to continue." }
  ]
}
```

If `messages` reports an invalid address or the customer wants to change the shipping address, update the checkout with `link-cli ucp checkout update`. The response includes updated shipping options and totals. Include the items and quantities you want to keep in every checkout update.

```bash
link-cli ucp checkout update rcs_example \
  --business profile_001 \
  --line-item 'id:sock-m,quantity:1' \
  --fulfillment '{
    "methods": [
      {
        "type": "shipping",
        "destinations": [
          {
            "first_name": "Jamie",
            "last_name": "Example",
            "phone_number": "+12025550101",
            "street_address": "456 Example Ave",
            "address_locality": "Portland",
            "address_region": "OR",
            "postal_code": "97201",
            "address_country": "US"
          }
        ]
      }
    ]
  }' \
  --format json
```

If a group needs a shipping option, use the latest checkout response to select one:

1. Find the shipping method in `fulfillment.methods` and copy its `id` and `type`.
2. Find the group in that method’s `groups` and copy its `id`.
3. Set `selected_option_id` to the `id` of the customer’s choice in the group’s `options`.

For example, select Standard shipping for the group shown above:

```bash
link-cli ucp checkout update rcs_example \
  --business profile_001 \
  --line-item 'id:sock-m,quantity:1' \
  --fulfillment '{
    "methods": [{
      "id": "method_001",
      "type": "shipping",
      "groups": [{ "id": "group_001", "selected_option_id": "shr_example" }]
    }]
  }' \
  --format json
```

Review the updated fulfillment options and totals in the response. When the checkout’s `status` is `ready_for_complete`, request payment approval.

```json
{
  "id": "rcs_example",
  "status": "ready_for_complete",
  "currency": "USD",
  "totals": [{ "amount": 3140, "type": "total" }]
}
```

## Request payment approval 

Create a spend request using these checkout details:

- Use the `currency` and the amount in minor units from the `totals` entry with `type: "total"` in the latest `ready_for_complete` checkout response. This example assumes the checkout total is still `3140`.
- Set `--network-id` to the seller’s `profile_id`.
- Describe the purchase in `--context` using at least 100 characters.

```bash
link-cli spend-request create \
  --credential-type shared_payment_token \
  --network-id profile_001 \
  --amount 3140 \
  --currency usd \
  --context "Buying one Wool Socks (2-Pack), size M, with Standard shipping and taxes included in the 31.40 USD total for checkout rcs_example." \
  --request-approval \
  --format json
```

Show the customer the `approval_url`. [Poll the spend request](https://docs.stripe.com/agentic-commerce/agents/link-agent-wallet/use-link-wallet-pay-online.md#spend-request-statuses) until the customer approves it.

## Complete the checkout 

Complete the checkout using the approved spend request ID and the same checkout ID and business you used to create the checkout. Link submits the shared payment token for you.

```bash
link-cli ucp checkout complete rcs_example \
  --spend-request-id '<spend_request_id>' \
  --business profile_001 \
  --format json
```

Check the final checkout status.

```bash
link-cli ucp checkout retrieve rcs_example --business profile_001
```
