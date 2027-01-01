<!-- Source URL: https://docs.stripe.com/signals/growth-signals/user-affinity -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# User affinity

Find and convert customers who are likely to buy from you.

The `user_affinity` signal estimates how favorably a US-based Link customer views the products and services your business offers (their “affinity” for it).

## Request an evaluation

Include `user_affinity` in `requested_signals` when you create an evaluation with the [Account Evaluations API](https://docs.stripe.com/api/v2/signals/account-evaluations.md?api-version=2026-11-18.preview). Identify the customer by account ID, customer ID, or email address. See the [Growth signals walkthrough](https://docs.stripe.com/signals/growth-signals.md#how-it-works) for a complete example.

You can retrieve account signals for up to 90 days after creation. List requests omit older signals.

## Affinity levels 

> The API returns a score only for eligible customers with a score of 40 or higher. For ineligible customers and customers with a score below 40, the API returns a `level` of `unknown` and a `null` `score`.

The level is a categorical score that indicates the likelihood of a customer purchasing from your business. Each signal returns a level with one of the following values.

| Level | Score range | Description | Example marketing action |
| --- | --- | --- | --- |
| `very_strong` | 80 ≤ `score` ≤ 100 | The customer has a very strong affinity for your business. | Offer a more powerful model to very strong affinity users, as a way to attract the most valuable customers. |
| `strong` | 60 ≤ `score` < 80 | The customer has a strong affinity for your business. | Offer extra initial usage credits to users with a strong or very strong affinity level to increase the stickiness of your product. |
| `standard` | 40 ≤ `score` < 60 | The customer has a standard affinity for your business. | Offer a longer free trial to users with standard affinity to give them more time to decide if they like your product. |
| `unknown` | `null` | The customer’s affinity is unknown. | N/A |

## Test in a sandbox 

To test a result, add its suffix just before the `@` in the sandbox email address. For example, use `customer_user_affinity.very_strong@example.com` to get `very_strong`. Without a matching suffix, `level` is `unknown`.

| Suffix | Level | Score |
| --- | --- | --- |
| `_user_affinity.very_strong` | `very_strong` | `"94.0"` |
| `_user_affinity.strong` | `strong` | `"73.0"` |
| `_user_affinity.standard` | `standard` | `"48.0"` |
| `_user_affinity.unknown` | `unknown` | `null` |

## Permitted uses 

You can use the signal to help you improve the effectiveness of your growth strategies and more selectively identify customers to receive particular product recommendations, benefits, or offers. For example, you can use affinity signals to tailor how you present or recommend features, by offering or extending free trials, providing additional credits, or recommending better AI models. The data may not be used to tailor prices based on an individual’s characteristics or inferred willingness to pay.

The `user_affinity` signal pilot described in this Documentation is considered a Preview Service and the `user_affinity` scores are Stripe Output Data that’s subject to your [Stripe agreement](https://stripe.com/legal/ssa).
