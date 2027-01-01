<!-- Source URL: https://docs.stripe.com/signals/growth-signals/user-buyer-classification -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# User buyer classification

Find likely business buyers among your customers.

The `user_buyer_classification` signal estimates the likelihood that a user is purchasing for a business entity rather than as an individual. It is based on signals such as an association with a known business or observed spend patterns.

## Request an evaluation

Include `user_buyer_classification` in `requested_signals` when you create an evaluation with the [Account Evaluations API](https://docs.stripe.com/api/v2/signals/account-evaluations.md?api-version=2026-11-18.preview). Identify the customer by account ID, customer ID, or email address. See the [Growth signals walkthrough](https://docs.stripe.com/signals/growth-signals.md#how-it-works) for a complete example.

You can retrieve account signals for up to 90 days after creation. List requests omit older signals.

## Buyer types 

> The API returns a `buyer_type_score` only for eligible customers that are estimated to be buying on behalf of a business. For ineligible customers and those not estimated to be associated with a business, the API returns a `buyer_type` of `unknown` and a `null` `buyer_type_score`.

Each signal returns a `buyer_type` with one of the following values.

| Buyer type | Description | Example marketing action |
| --- | --- | --- |
| `business` | The customer has a very high likelihood of buying on behalf of a business. | Steer towards enterprise plans or follow up with a personalized email from a salesperson. |
| `unknown` | The customer’s buyer classification is unknown. | N/A |

## Test in a sandbox 

To test a result, add its suffix just before the `@` in the sandbox email address. For example, use `customer_user_buyer_classification.business@example.com` to get `business`. Without a matching suffix, `buyer_type` is `unknown`.

| Suffix | Buyer type | Score |
| --- | --- | --- |
| `_user_buyer_classification.business` | `business` | `"94.0"` |
| `_user_buyer_classification.unknown` | `unknown` | `null` |

## Permitted uses 

You can use the signal to help you improve the effectiveness of your growth strategies and more selectively identify customers to receive particular product recommendations, benefits, or offers. For example, you can use buyer classification signals to tailor how you present or recommend features, by offering or extending free trials, providing additional credits, or recommending better AI models. The data may not be used to tailor prices based on an individual’s characteristics or inferred willingness to pay.

The `user_buyer_classification` signal pilot described in this Documentation is considered a Preview Service and the `user_buyer_classification` scores are Stripe Output Data that’s subject to your [Stripe agreement](https://stripe.com/legal/ssa).
