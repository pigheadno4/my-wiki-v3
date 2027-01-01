<!-- Source URL: https://docs.metronome.com/guides/pricing-packaging/make-pricing-changes/use-currency-custompricingunits.md -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: llms.txt,sitemap.xml -->

---
agent:
  instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown.
  endpoint: https://docs.metronome.com/.well-known/search?q={query}
  method: GET
  documentation: https://developers.cloudflare.com/ai-search/how-to/search-for-agents/
---

> ## Documentation Index
> Fetch the complete documentation index at: https://docs.metronome.com/llms.txt
> Use this file to discover all available pages before exploring further.

# Set currencies and custom pricing units

You can create custom pricing units and use different currencies when building a rate card in Metronome. Doing so ensures that billing aligns with the unique needs of your products and services, no matter where your customers are located.

Pricing using custom units can decouple pricing from currency fluctuations and provide a standardized unit of value that's understandable across all markets. This approach simplifies pricing logic for customers to understand how their usage translates into cost.

## Supported currencies​

Use different currencies to provide a localized billing experience for your global customers. Metering on local currency eliminates confusion around conversion rates and provides a customer-centric billing approach for international customers. Metronome supports these currencies:

| USD | AUD | BRL | CAD |
| - | - | - | - |
| CHF | CZK | EUR | GBP |
| INR | MXN | NGN | NOK |
| PLN | SEK | TRY | ZAR |
| NZD | SGD | DKK | CNY |
| AED | HKD | RON | PHP |
| ILS | THB | PKR | MYR |
| COP | TWD | | |

> [!NOTE]
>
> **Private Preview**
>
> Metronome supports JPY in private preview. Reach out through the support portal to enable this currency.

### Currency denomination

All monetary values in the Metronome API are expressed in the **smallest denomination** (minor unit) of the currency. For USD, this means values are in **cents** — so \$1.00 is represented as `100`. This applies to all API fields that represent monetary amounts, including `total`, `unit_price`, `amount`, and `threshold`.

> [!WARNING]
>
> **USD uses cents, but most other currencies use whole units**
>
> USD is the only currency in Metronome that uses cents (minor units) by default. All other supported fiat currencies — such as EUR, GBP, and CAD — use **whole currency units**. For example, €10.00 EUR is represented as `10`, not `1000`.
>
> When working with multiple currencies, make sure your integration accounts for this difference. Do not assume that dividing by 100 applies to all currencies.

The denomination for each currency is reflected in the pricing unit name returned by the API. For example, USD returns as `"USD (cents)"`, indicating values are in cents. Other currencies return their standard code (for example, `"EUR"`) without a denomination qualifier, indicating values are in whole units.

## Use custom pricing units​

To use custom pricing units:

1. Create a custom pricing unit in the [Metronome app](https://app.metronome.com/).

               

               \<ul>* Go to **Offering → Pricing units → Custom pricing units →** and click **Add**.
   \* Name your new pricing unit as you want it to appear on Metronome invoices.</ul>
           
2. [Create a rate card](https://docs.metronome.com/guides/get-started/core-concepts/create-manage-rate-cards.md) and set the rate card’s fiat currency. Each rate card is associated with one fiat currency.

               

               \<ul>* Add rates to the rate card in either the chosen fiat currency or custom pricing units.
   \* If the rate is a custom pricing unit, define a conversion rate from the underlying fiat currency.</ul>
           

> [!NOTE]
>
> **NOTE**
>
> Once the rate is saved in one pricing unit for a given product, you cannot
> change the pricing unit for that rate afterwards.
>
> You also can't change or remove a conversion rate after you add it to a rate card. To use a different conversion rate on a single contract, see [Override the conversion rate on a contract](#override-the-conversion-rate-on-a-contract).

![Rate card CPU example](https://mintcdn.com/metronome-b35a6a36/RmXuQ2v0AyTvK_BJ/images/docs/pricing-packaging/make-pricing-changes/set-currencies/rate-card-cpus-3edd3d4d6741cc8ba3a7bcdaf820c8cc.png?fit=max\&auto=format\&n=RmXuQ2v0AyTvK_BJ\&q=85\&s=0dc931705d0dda1fe27cddf3d8eb8f15)

3. Click **Save**.

## Example: Use custom pricing units and currencies in commits or credits​

Credits and prepaid commits, on a contract or at the customer level, can have access schedules in custom pricing units and select currencies. For example, you can have a prepaid commit, paid for in CHF, that gives access to 100 Cloud Compute Tokens.

![Commit CPU example](https://mintcdn.com/metronome-b35a6a36/RmXuQ2v0AyTvK_BJ/images/docs/pricing-packaging/make-pricing-changes/set-currencies/commit-cpus-bdc5717f85aae1f063279ae38bb37e9f.png?fit=max\&auto=format\&n=RmXuQ2v0AyTvK_BJ\&q=85\&s=39a650056100ff806df4998c0e1d86c8)

## Example: Invoice with custom pricing units and currencies​

Usage of a product with custom pricing unit rates burns down credits and prepaid commits with access schedules in that custom pricing unit. For example, 100 Cloud Compute Tokens was burned down by the AI Model Training usage.

If there are no applicable credits or prepaid commits with access schedules in that custom pricing unit, a conversion line item is added to calculate the cost in the specified fiat currency set on the rate card.

For Acme’s invoice, after burning down all prepaid commits, the remaining total of 350 Cloud Compute tokens is converted to the fiat currency and is the total due.

![Invoice CPU example](https://mintcdn.com/metronome-b35a6a36/RmXuQ2v0AyTvK_BJ/images/docs/pricing-packaging/make-pricing-changes/set-currencies/invoice-cpus-854f8264660559e94a2b881ac1449af2.png?fit=max\&auto=format\&n=RmXuQ2v0AyTvK_BJ\&q=85\&s=e4c73bc52ad77b5e408e19d9d602be0f)

## Example: Subscription priced in a custom pricing unit

You can price a [subscription](https://docs.metronome.com/guides/pricing-packaging/subscription/subscription-overview.md) in a custom pricing unit. Add a rate for the subscription product to the rate card with a `billing_frequency` and the `credit_type_id` set to the custom pricing unit, then add the subscription to a contract. See [Define subscription pricing](https://docs.metronome.com/guides/pricing-packaging/subscription/define-subscription-pricing.md#add-a-subscription-product-to-a-rate-card%E2%80%8B).

For example, a customer has 10 seats of a plan priced at 50 Cloud Compute Tokens per seat per month, and a prepaid commit with an access schedule of 1,000 Cloud Compute Tokens that covers the month. The invoice for the month has these line items:

| Line item | Quantity | Unit price | Total |
| - | - | - | - |
| Pro plan seats (subscription) | 10 | 50 Cloud Compute Tokens | 500 Cloud Compute Tokens |
| Commit applied | | | -500 Cloud Compute Tokens |
| Total due | | | \$0.00 |

The commit balance drops from 1,000 to 500 Cloud Compute Tokens.

* A commit or credit with an access schedule in the same custom pricing unit applies against the subscription line item. If it covers only part of the charge, Metronome adds a conversion line item that converts the remainder to the rate card's fiat currency.
* In the API, the subscription line item, the conversion line item, and any applied commit or credit line item include the `subscription_id` of the subscription that generated them.

> [!NOTE]
>
> **NOT SUPPORTED**
>
> Scheduled charges and postpaid commits can't be priced in a custom pricing unit.

## Override the conversion rate on a contract

A rate card has one conversion rate for each custom pricing unit, and every contract that uses the rate card converts at that rate. An override sets a different conversion rate on one contract for a period you choose. Use it when a customer negotiates a different conversion rate and you don't want to keep a separate rate card for them.

An override changes only how the custom pricing unit converts to fiat currency. It doesn't change the rates on the rate card or the number of custom pricing units a product charges.

For example, the rate card converts 1 Cloud Compute Token to \$0.10, and a contract has an override of \$0.08 per token starting November 15. The customer uses 100 tokens before November 15 and 100 tokens after. If no commit or credit covers the usage, the invoice has one usage line item for 200 tokens and two conversion line items:

| Line item | Quantity | Conversion rate | Total |
| - | - | - | - |
| Conversion, before November 15 | 100 Cloud Compute Tokens | \$0.10 | \$10.00 |
| Conversion, from November 15 | 100 Cloud Compute Tokens | \$0.08 | \$8.00 |
| Total due | | | \$18.00 |

![Invoice with two conversion line items at different rates](https://mintcdn.com/metronome-b35a6a36/Hg7ZTpu4qZk_fOoM/images/docs/pricing-packaging/make-pricing-changes/set-currencies/invoice-conversion-override.png?fit=max\&auto=format\&n=Hg7ZTpu4qZk_fOoM\&q=85\&s=72b70310f9b8a955a6c3f9915cd44e68)

### How overrides work

* An override applies to one custom pricing unit. The unit must have a conversion rate on the contract's rate card.
* An override has a start and an optional end. If you leave out the end, the override has no end.
* Starts and ends must be on the hour. The start can also match the contract's start time.
* The conversion rate can't be negative. A rate of `0` converts the usage to \$0.00.
* If overrides overlap, the one you added last applies to the overlapping time. The earlier override still applies to the time the later one doesn't cover.
* You can't delete an override. To change the rate for a period, add an override that covers it. To return to the rate card's conversion rate for a period, turn on **Use rate card default** in the Metronome app, or add an override with a `null` rate in the API.

### Add an override in the Metronome app

1. Create or edit the contract.
2. In the contract form, under **Rates**, click the conversion rate. The **Edit overrides** panel opens.
3. Under **Conversion rate change**, enter a start, an optional end, and a conversion rate. To use the rate card's conversion rate for that period instead, turn on **Use rate card default**.
4. Click **Save** to return to the contract form, then save the contract.

![Edit overrides panel with Use rate card default turned on and the conversion rate schedule](https://mintcdn.com/metronome-b35a6a36/vv2GFzjLqtEN80gT/images/docs/pricing-packaging/make-pricing-changes/set-currencies/add-conversion-override.png?fit=max\&auto=format\&n=vv2GFzjLqtEN80gT\&q=85\&s=d2806e6c1c742bc757100c06678942c6)

The schedule in the panel includes overrides you've already added in the form, so you can check the result before you save the contract. Rows labeled **Rate card default** use the rate card's conversion rate. Rows labeled **Contract override** use an override.

After you save the contract, click the conversion rate under **Rates** on the contract page to see its schedule.

![Conversion rates panel for a custom pricing unit](https://mintcdn.com/metronome-b35a6a36/vv2GFzjLqtEN80gT/images/docs/pricing-packaging/make-pricing-changes/set-currencies/contract-conversion-rate-schedule.png?fit=max\&auto=format\&n=vv2GFzjLqtEN80gT\&q=85\&s=e81ac591ab7ec51ebe5af09b39344c7d)

### Add overrides to a package

You can also set overrides on a [package](https://docs.metronome.com/guides/implement-metronome/core-concepts/packages-overview.md), so every contract created from it starts with them. Package overrides use dates relative to the contract start, not calendar dates.

1. In the package form, under **CPU conversions**, click the conversion rate. The **Edit overrides** panel opens.
2. Enter a conversion rate and how long after the contract start the override starts. You can use days, weeks, months, or years. Optionally, enter how long the override lasts. If you leave out the duration, the override has no end.
3. Click **Save**, then save the package.

![Edit overrides panel in the package form, with a start offset and a duration](https://mintcdn.com/metronome-b35a6a36/vv2GFzjLqtEN80gT/images/docs/pricing-packaging/make-pricing-changes/set-currencies/package-conversion-override.png?fit=max\&auto=format\&n=vv2GFzjLqtEN80gT\&q=85\&s=625f9a5261170d6fe2da3ce1d80150ca)

For example, a package has an override of \$0.09 that starts at the contract start with no end, and an override of \$0.12 that starts 15 days in and lasts 5 days. A contract created from this package with a start of January 1 converts at \$0.09 until January 16, at \$0.12 from January 16 until January 21, and at \$0.09 from January 21 onward. If package overrides overlap, the one you added last applies.

Packages can't be edited after you create them. To change a conversion rate on a contract created from a package, edit the contract.

### Use the API

You can add overrides with the API too. See [create a contract](https://docs.metronome.com/api-reference/contracts/create-a-contract.md), [edit a contract](https://docs.metronome.com/api-reference/contracts/edit-a-contract.md), and [create a package](https://docs.metronome.com/api-reference/contracts/create-a-package.md). To see the resulting conversion rate schedule, see [get a contract](https://docs.metronome.com/api-reference/contracts/get-a-contract-v2.md).
