<!-- Source URL: https://docs.stripe.com/payments/checkout/metronome-contracts -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Sign up customers for Metronome contracts with Checkout

Collect the first payment for a Metronome contract and create the contract after the payment succeeds.

Let customers sign up for your usage-based pricing through [Stripe Checkout](https://docs.stripe.com/payments/checkout.md). You define the contract terms in a [Metronome package](https://docs.metronome.com/guides/implement-metronome/core-concepts/packages-overview), and Checkout calculates the invoice amount and included usage. If payment succeeds, Checkout creates the Metronome contract, and the Stripe subscription if you sell one. You don’t need to build a separate sign-up flow that keeps Stripe and Metronome in sync.

You can sell a Metronome contract on its own, or sell it with a Stripe subscription so that Stripe Billing bills your fixed fees and Metronome bills usage.

This integration uses the Checkout Sessions API.

### Get early access to Metronome contracts with Checkout

Enter your email to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/payments/checkout/metronome-contracts" \
  -d '{"email": "EMAIL", "preview": "metronome_checkout_preview"}'
```

## How Metronome contract sign-up works

A Metronome package is a reusable set of contract terms, such as a rate card, subscriptions, credits, commits, and a billing schedule, defined relative to the contract’s start date. Checkout uses a package as the template for the contract it creates. When you sell a contract with Checkout:

1. Checkout retrieves the package and asks Metronome to preview the contract, including the invoice due at the contract start and the next invoice.
2. Checkout shows the customer the amount due today, the date and total of the next invoice, and the credits included with the contract.
3. Checkout collects payment for the contract-start invoice. If nothing is due today, such as for a pay-as-you-go contract, Checkout saves the customer’s payment method instead, unless you set [payment_method_collection](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-payment_method_collection) to `if_required`.
4. If payment succeeds, Checkout creates the Stripe and Metronome customers if you didn’t pass existing customers, creates the contract, and marks the contract-start invoice as paid in Metronome.
5. Checkout returns the Metronome customer and contract IDs on the Checkout Session.

After sign-up, Metronome invoices the contract on its billing schedule through your [Stripe billing integration](https://docs.metronome.com/integrations/invoice-integrations/stripe).
![Checkout page for a Pro package showing a Team plan billed monthly, the usage included each month, the total due today, and the date and amount of the next payment](https://b.stripecdn.com/docs-statics-srv/assets/metronome-contracts-checkout.f2e1994258f393e2cf61d59cc090508a.png)

### Choose an integration

| Integration | Bills fixed fees | Bills usage | Checkout Session items |
| --- | --- | --- | --- |
| Metronome contract | Metronome | Metronome | One `metronome_contract` item |
| Metronome contract with a Stripe subscription | Stripe Billing | Metronome | One `metronome_contract` item and one `subscription` item |

Use a Metronome contract on its own when Metronome is your only billing system. Add a Stripe subscription when you bill recurring fees with [Stripe Billing subscriptions](https://docs.stripe.com/billing/subscriptions/build-subscriptions.md) and use Metronome to bill usage. To compare the integration patterns, see [How Metronome works with Stripe](https://docs.stripe.com/billing/how-metronome-works-with-stripe.md#integration-patterns).

## Before you begin

- Use [API version](https://docs.stripe.com/api/versioning.md) `2026-12-16.preview`. For direct HTTP requests, set the `Stripe-Version` header to `2026-12-16.preview`. With the Stripe CLI, add `--stripe-version 2026-12-16.preview` to the command.
- Review the private preview [limitations](https://docs.stripe.com/payments/checkout/metronome-contracts.md#limitations).
- [Configure your Metronome workspace](https://docs.metronome.com/guides/get-started/metronome-dashboard-quickstart), and connect it to the Stripe account that creates your Checkout Sessions. Connect only one Metronome account to your Stripe account in each mode.
- In Metronome, create the [billable metrics](https://docs.metronome.com/guides/implement-metronome/core-concepts/create-billable-metrics), products, and rate card that your package uses, and then [create the package](https://docs.metronome.com/api-reference/contracts/create-a-package). You don’t need to create the Metronome customer or contract. Checkout creates them for you during sign-up.
- Make sure your package meets the [package requirements](https://docs.stripe.com/payments/checkout/metronome-contracts.md#package-requirements).
- (Optional) By default, Stripe creates a product for each line on the contract-start invoice. To reuse existing Stripe products, [create product entity mappings](https://docs.metronome.com/integrations/invoice-integrations/stripe#create-optional-entity-mapping-rules).

## Prepare your Metronome package

To calculate how much to charge the customer and how much usage they’re entitled to, Checkout reads from a specified package in Metronome. When you create a Checkout Session, Checkout validates that the package meets certain requirements and returns an error if not.

Your package must meet these requirements:

- **Currency**: The rate card and any fiat credits must use the same currency as the Checkout Session.
- **Subscription billing**: Subscriptions must bill in advance (`collection_schedule` set to `ADVANCE`).
- **Commits**: Commits must be prepaid. Postpaid commits, which true up a minimum spend at the end of the term, aren’t supported.
- **Recurring credits and commits**: Use quantity or spend access.
- **Automatic recharge**: Checkout doesn’t support [threshold billing](https://docs.metronome.com/guides/customers-billing/optimize-customer-experience/prepaid-balance-thresholds) when it creates the contract. If you add it later to a contract with subscriptions, limit the recharge commit to specific products so subscription charges don’t use it up.
- **Contract-start invoice**: The package can bill at most one invoice at the contract start.

If the contract-start invoice is less than the [minimum charge amount](https://docs.stripe.com/currencies.md#minimum-and-maximum-charge-amounts) for its currency, Checkout doesn’t charge it. It adds the amount to the customer’s balance instead.

A package can include quantity-based or seat-based subscriptions and recurring credits and commits linked to them. It can also include one-time credits, commits, and scheduled charges billed at the contract start.

With a pay-as-you-go contract, the customer pays only for usage, which Metronome bills at the end of each billing period. Nothing is due at sign-up, so Checkout collects the customer’s payment method for those invoices. To skip collecting it, set [payment_method_collection](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-payment_method_collection) to `if_required`.

## Create a Checkout Session

This private preview supports only the full hosted page, which is the default when you omit `ui_mode`.

Checkout shows the package name, the amount due today, and the date and total of the next payment. It also lists the credits included with the contract and shows a notice when it prorates the first period.

### Metronome-only architecture 

Create a Checkout Session with one item whose type is `metronome_contract`. To choose the package that Checkout creates the contract from, pass either `package_details.metronome_package` (the package ID) or `package_details.metronome_package_alias`. If you use an alias, you can release new pricing by pointing the alias to a new package version without changing your integration.

The following request is an example for a company that sells a contract they call their “Pro” package. The package has a 20 USD monthly platform fee billed in advance, 2,500 AI credits each month, and usage rates for API requests. The request doesn’t include `customer`, so Checkout creates a Stripe customer and a linked Metronome customer, and sets your internal user ID as the Metronome customer’s ingest alias. Replace `{{CONTRACT_START}}` with the start of the current UTC hour, as a Unix timestamp.

```curl
curl https://api.stripe.com/v1/checkout/sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -d ui_mode=hosted_page \
  -d currency=usd \
  --data-urlencode "success_url=https://example.com/checkout/complete?session_id={CHECKOUT_SESSION_ID}" \
  -d "items[0][type]=metronome_contract" \
  -d "items[0][metronome_contract][package_details][metronome_package_alias]=pro-monthly" \
  -d "items[0][metronome_contract][starting_at]={{CONTRACT_START}}" \
  -d "items[0][metronome_contract][metronome_customer_data][ingest_aliases][0]=user_8812" \
  -d "items[0][metronome_contract][custom_fields][signup_source]=pricing_page"
```

The `metronome_contract` item accepts these parameters:

| Parameter | Description |
| --- | --- |
| `package_details.metronome_package` or `package_details.metronome_package_alias` | Required. The ID or alias of the Metronome package to create the contract from. Provide exactly one. |
| `starting_at` | Required. The contract start, as a Unix timestamp at the start of a UTC hour. See [Set the contract start date](https://docs.stripe.com/payments/checkout/metronome-contracts.md#starting-at). |
| `metronome_customer` | The ID of an existing Metronome customer. Required when you pass `customer`. See [Choose the customer](https://docs.stripe.com/payments/checkout/metronome-contracts.md#customer). |
| `metronome_customer_data.ingest_aliases` | Up to five [ingest aliases](https://docs.metronome.com/api-reference/customers/create-or-update-customer-ingest-aliases) for the Metronome customer that Checkout creates. Use an identifier you already send with usage events, such as your internal user ID. |
| `metronome_customer_data.custom_fields` | [Custom fields](https://docs.metronome.com/api-reference/custom-fields) to set on the Metronome customer that Checkout creates. |
| `custom_fields` | Custom fields to set on the Metronome contract. Each key must already exist as a custom field key for contracts in Metronome. |
| `package_customizations.modify_subscriptions` | Starting quantities or seats for the package’s subscriptions. See [Set starting quantities and seats](https://docs.stripe.com/payments/checkout/metronome-contracts.md#modify-subscriptions). |

You can’t change the `metronome_contract` item after you create the Checkout Session.

#### Set the contract start date 

Set `starting_at` to a Unix timestamp at the start of a UTC hour. The value:

- Can’t be in the future.
- Can’t be more than one billing period in the past.

If the contract prorates its subscriptions and starts part way through a billing period, Checkout charges the prorated amount for the first period and shows a proration notice.

#### Choose the customer 

Checkout creates the contract for one Metronome customer that’s linked to one Stripe customer. Pass both IDs or neither:

| Request | Result |
| --- | --- |
| Neither `customer` nor `metronome_customer` | Checkout creates a Stripe customer and a Metronome customer linked to it. |
| `customer` and `metronome_customer`, linked to each other | Checkout creates the contract for the existing Metronome customer. |
| Only `customer` or only `metronome_customer` | Checkout returns a `parameter_missing` error. |
| `customer` and `metronome_customer`, not linked to each other | Checkout returns an error. |

`metronome_customer_data` applies only when Checkout creates the Metronome customer, so you can’t use it with `metronome_customer`. An ingest alias that another Metronome customer already uses returns an error.

#### Set starting quantities and seats 

By default, the contract uses the quantities defined in the package. To sell a different quantity, such as the number of seats the customer selected on your pricing page, use `package_customizations.modify_subscriptions`. Checkout charges the amount Metronome calculates for the customized contract and shows credits that scale with the new quantity.

Each entry targets one subscription in the package, identified by `metronome_template_subscription` (the subscription ID in the package) or `metronome_template_subscription_alias`. You can include up to 20 entries, one for each subscription:

- **Quantity-based subscriptions**: Set `initial_quantity`.
- **Seat-based subscriptions**: Set `initial_seat_ids` (up to 1,000 seat IDs), `initial_unassigned_seats`, or both.

The following example starts a seat-based “Team” subscription with two assigned seats and three unassigned seats:

```json
"package_customizations": {
  "modify_subscriptions": [
    {
      "metronome_template_subscription_alias": "team-seats",
      "initial_seat_ids": ["user_8812", "user_8813"],
      "initial_unassigned_seats": 3
    }
  ]
}
```

To learn how Metronome bills and allocates credits for each type, see [Manage seats](https://docs.metronome.com/guides/pricing-packaging/subscription/manage-seats).

### Metronome with Stripe subscriptions 

To bill some fees with Stripe Billing and others with Metronome, add a `subscription` item to the Checkout Session with the `metronome_contract` item. Checkout charges the subscription’s first invoice and the contract-start invoice in one payment. After the payment succeeds, Stripe creates the subscription and Checkout creates the Metronome contract. After that, Stripe and Metronome each bill the customer’s saved payment method on their own schedule.

#### Prepare your package for a Stripe subscription

The package must meet the same [package requirements](https://docs.stripe.com/payments/checkout/metronome-contracts.md#package-requirements) as when you sell the contract on its own. A common setup bills fixed fees with the Stripe subscription and puts usage rates and credits, such as AI credits granted each month, in the package. The package can also include its own subscriptions, charges, and commits. To avoid charging the customer twice, bill each fee in only one system.

#### Align the next invoice dates

Checkout shows one next payment, with one date and one total. If the subscription and the contract bill at the same frequency, their next invoices must fall on the same UTC date. Checkout then shows the sum of both invoices as the next payment. If the dates differ, Checkout returns an error for `items` and doesn’t create the Checkout Session.

To compare frequencies, Checkout uses the interval of the subscription’s price and the frequency of the contract’s next invoice. That frequency is the shortest billing frequency among the package’s usage statements, subscriptions, and recurring commits.

To put both next invoices on the same UTC date, use one of these setups:

- **Bill on the contract start date**: Set the package’s usage statement day to the contract start. Set the subscription’s [backdate_start_date](https://docs.stripe.com/billing/subscriptions/backdating.md) to the same timestamp as `starting_at`, and omit `billing_cycle_anchor_config`. Both timestamps must be at the start of a UTC hour and can’t be in the future.
- **Bill on the first of the month (monthly billing)**: Set the package’s usage statement day to the first of the month. Set the subscription’s `billing_cycle_anchor_config.day_of_month` to `1`.

Keep these rules in mind:

- **Set a fixed date on the subscription**: Set `backdate_start_date` or `billing_cycle_anchor_config`. Otherwise, the subscription and the contract can bill on different dates. See [Next invoices on different dates](https://docs.stripe.com/payments/checkout/metronome-contracts.md#next-invoice-dates).
- **Free trials**: A trial follows the same rule. The trial must end on the UTC date of the contract’s next invoice. Use `trial_end` to set a fixed date, not `trial_period_days`. A `trial_period_days` trial starts when the customer pays, so it can end after the contract’s next invoice. You can’t set `backdate_start_date` on a subscription with a free trial or trial offer.
- **Different frequencies**: If the frequencies differ, such as an annual subscription with monthly usage statements, the dates don’t need to match. Checkout shows whichever invoice comes first as the next payment. If both invoices fall on the same UTC date, it shows their sum. You must [disclose](https://docs.stripe.com/payments/checkout/metronome-contracts.md#disclose-future-charges) the charge that the next payment doesn’t show.

The following request creates a Metronome customer and contract, and a Stripe customer and subscription that start at the same time. Replace both `{{CONTRACT_START}}` values with the contract start:

```curl
curl https://api.stripe.com/v1/checkout/sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -d ui_mode=hosted_page \
  -d currency=usd \
  --data-urlencode "success_url=https://example.com/checkout/complete?session_id={CHECKOUT_SESSION_ID}" \
  -d "items[0][type]=metronome_contract" \
  -d "items[0][metronome_contract][package_details][metronome_package_alias]=pro-usage" \
  -d "items[0][metronome_contract][starting_at]={{CONTRACT_START}}" \
  -d "items[0][metronome_contract][metronome_customer_data][ingest_aliases][0]=user_8812" \
  -d "items[1][type]=subscription" \
  -d "items[1][subscription][backdate_start_date]={{CONTRACT_START}}" \
  -d "items[1][subscription][items][0][price]={{PRICE_ID}}"
```

#### Grant access and manage the subscription

Grant access after Metronome sends `contract.create` and Stripe sends `customer.subscription.created`. The Checkout Session returns the contract on the `metronome_contract` item and the subscription on the `subscription` item.

Stripe and Metronome bill independently. When the customer cancels, [cancel the Stripe subscription](https://docs.stripe.com/billing/subscriptions/cancel.md) and [end the Metronome contract](https://docs.metronome.com/api-reference/contracts/update-the-contract-end-date).

## Redirect the customer to Checkout

When the customer selects a plan on your website, submit the selection to your server endpoint. The endpoint creates the Checkout Session and returns a `303` redirect to `session.url`. Keep the API call on your server and load your secret key from an environment variable or secrets manager.

```js
app.post('/create-checkout-session', async (req, res) => {
  const session = await stripe.checkout.sessions.create(
    buildMetronomeContractSessionParams(req),
    {apiVersion: '2026-12-16.preview'}
  );

  res.redirect(303, session.url);
});
```

In this example, `buildMetronomeContractSessionParams` returns the parameters from the generated request.

> #### Wait for the contract before granting access
> 
> Don’t grant access when you receive `checkout.session.completed`. Checkout creates the Metronome contract after the payment succeeds, so the contract might not exist yet. Wait for the `contract.create` webhook from Metronome.

## Grant access after contract creation

Use Metronome’s `contract.create` [webhook](https://docs.metronome.com/guides/platform-configuration/webhooks/webhook-types) as the signal to grant access, which includes the `checkout_session_id`. To match the contract to your user, use the ingest alias or custom fields you set on the Checkout Session.

After Checkout creates the contract, the Checkout Session’s `metronome_contract` item includes:

| Field | Description |
| --- | --- |
| `metronome_package` | The ID of the package, including when you passed an alias. |
| `metronome_customer` | The ID of the Metronome customer. |
| `metronome_contract` | The ID of the contract that Checkout created. |
| `starting_at` | The contract start. |
| `package_customizations` | The customizations you passed, if any. |

If Checkout can’t create the contract after the payment succeeds, Stripe refunds the payment. If you granted access before you received `contract.create`, listen for the [charge.refunded](https://docs.stripe.com/api/events/types.md#event_types-charge.refunded) event to revoke it.

### Charge later invoices 

When the customer pays, Checkout sets the payment method as the customer’s [default payment method for invoices](https://docs.stripe.com/api/customers/object.md#customer_object-invoice_settings-default_payment_method). Metronome charges this payment method for later invoices.

If the payment method uses a mandate, such as an India-based card, Checkout saves the mandate ID in the contract’s `stripe_mandate_id` custom field. Metronome attaches this mandate to the invoices it sends to Stripe. If the customer’s default payment method changes, update `stripe_mandate_id` to match the new payment method.

## Test your integration

Create the Checkout Session in a [sandbox](https://docs.stripe.com/sandboxes.md). Stripe routes the corresponding requests to your Metronome sandbox. You can’t use [Billing test clocks](https://docs.stripe.com/billing/testing.md) with Metronome contracts.

Test the following use cases:

- A card payment succeeds. Verify that the Metronome customer and contract exist, and that the contract’s start date, quantities, and custom fields match the Checkout Session.
- A Checkout Session with nothing due today, such as one for a pay-as-you-go contract, completes with a `payment_status` of `no_payment_required`, and Checkout saves the payment method.
- If payment fails, Metronome doesn’t create a contract.
- An existing Stripe customer and a linked Metronome customer sign up for a second contract.
- A Stripe subscription and a Metronome contract start on the same date, and the next payment that Checkout shows includes the subscription renewal.
- Your disclosures appear on the Checkout page for every contract that includes charges Checkout doesn’t show.

## Limitations

This private preview has the following limitations.

### Unsupported features

- More than one `metronome_contract` item in a Checkout Session, or combining a `metronome_contract` item with items other than one `subscription` item
- [Package customizations](https://docs.metronome.com/api-reference/contracts/create-a-contract#body-package-customizations) other than `modify_subscriptions`, such as added credits, commits, charges, subscriptions, rate overrides, and billing anchor dates
- Daily and semi-annual billing frequencies
- Trial offers that end on a different day than the contract’s first invoice
- Metronome [account hierarchies](https://docs.metronome.com/guides/pricing-packaging/billing-model-guides/model-hierarchical-customer-relationships)
- [Contract upgrades, downgrades, and add-ons](https://docs.metronome.com/guides/pricing-packaging/make-pricing-changes/edit-or-override-a-contract) after sign-up. To make these changes, use the Metronome contract APIs or the Stripe Subscriptions API directly.
- [Embedded page](https://docs.stripe.com/payments/checkout/how-checkout-works.md) (`ui_mode` set to `embedded_page`)
- Order summary in the embedded form (`ui_mode` set to `form`)
- [Billing test clocks](https://docs.stripe.com/billing/testing.md)
- [Discounts and promotion codes](https://docs.stripe.com/payments/checkout/discounts.md)
- [Cross-sells](https://docs.stripe.com/payments/checkout/cross-sells.md) and [optional items](https://docs.stripe.com/payments/checkout/optional-items.md)
- [Abandoned cart recovery](https://docs.stripe.com/payments/checkout/abandoned-carts.md)
- Applying the Checkout Session’s tax settings to later invoices. Metronome calculates tax on later invoices using its own [tax settings](https://docs.metronome.com/integrations/tax-integrations/stripe-tax).
- Canceling the contract automatically after a [dispute](https://docs.stripe.com/disputes.md) or refund. Stripe subscriptions cancel after a dispute only if you [turn on automatic cancellation](https://docs.stripe.com/billing/subscriptions/cancel.md#dispute-cancel).
- [Connect](https://docs.stripe.com/connect/charges.md) settings, such as `on_behalf_of` and `transfer_data`

### Next invoices on different dates 

Checkout checks the next invoice dates only when you create the Checkout Session. If the `subscription` item has no `backdate_start_date`, `billing_cycle_anchor_config`, or `trial_end`, the subscription starts when the customer pays. If the customer pays on a later UTC date than the session creation, the subscription and the contract bill on different dates. This applies to every later invoice, not only the next one. The gap is usually 1 day, but it can be longer at the end of a month. For example, a monthly contract that starts on February 28 bills on March 28. If the customer pays on March 1, the subscription bills on April 1.

Checkout first shows the next payment that it calculated when you created the Checkout Session. If the session changes before the customer pays, for example when the customer enters a billing address, Checkout calculates the next payment again. If the dates are different by then, the next payment shows only the earlier invoice.

To prevent this, set `backdate_start_date`, `billing_cycle_anchor_config`, or `trial_end` on the `subscription` item.

### Unsupported payment methods

Checkout filters out [asynchronous payment methods](https://docs.stripe.com/payments/payment-methods.md#payment-notification), such as ACH Direct Debit, from Checkout Sessions with a `metronome_contract` item.

### Pix 

You can accept [Pix](https://docs.stripe.com/payments/pix.md) in a Checkout Session with a `metronome_contract` item. However, Metronome can’t automatically charge Pix for later invoices. Pix works best when a Stripe subscription bills everything that’s due off session.

#### Requirements 

- The Checkout Session currency must be BRL.
- In your [payment method settings](https://dashboard.stripe.com/settings/payment_methods), turn on Pix and turn on recurring payments for Pix.
- A Pix payment can’t be more than 3,000 USD, converted to BRL at the current exchange rate.
- To offer Pix through [Adaptive Pricing](https://docs.stripe.com/payments/currencies/localize-prices/adaptive-pricing.md), [contact us](https://support.stripe.com/contact) to turn it on for your account.

If the session doesn’t meet a requirement, Checkout doesn’t show Pix and doesn’t return an error. Checkout also doesn’t show Pix if you set `payment_method_options[pix]` on the session.

#### Later Metronome invoices 

- Metronome can’t automatically charge Pix for invoices it bills off session, such as usage in arrears, overages, or automatic recharges. Pix rejects these charges, or they use up the payment that the subscription’s [Pix Automático](https://docs.stripe.com/payments/pix/pix-automatico.md) mandate allows for the period.
- Don’t create a second Pix mandate for the same payment method. Stripe attaches mandates to the payment method, not to the subscription or the contract. If the payment method has more than one active Pix mandate, Stripe subscription renewals fail.

#### Recommended setup 

- Use Pix with a contract that bills only at the contract start, or with a Stripe subscription that bills the fixed fees.
- If the contract can bill later invoices, such as usage or overages, set `stripe_collection_method` to `send_invoice` in the customer’s [Stripe billing provider configuration](https://docs.metronome.com/integrations/invoice-integrations/stripe) in Metronome. Stripe then emails each invoice, and the customer pays it on session.
- Before you go live, test a renewal and a later Metronome invoice with Pix in live mode. Sandboxes usually don’t check the Pix mandate schedule.

### Disclose future charges 

Checkout shows the amount due today and the date and total of the customer’s next invoice. It doesn’t itemize the next invoice or show estimated usage. It also doesn’t show charges that start after the next invoice, such as:

- A subscription that starts after the next invoice.
- A scheduled charge billed after the next invoice.
- A price increase when a promotional rate or override ends.

You’re responsible for clearly showing on the Checkout page any material future charges that Checkout doesn’t automatically show for you. This applies even if nothing is due today. For each recurring charge, explain what it covers, the first charge date and amount, and how often it renews. If a trial converts automatically or a promotional price ends, show when the paid or higher price starts and what the customer will pay. For a known one-time fee or installment, show the amount and when it’s due. For usage-based charges, explain what’s billed, the applicable rates or how the amount is calculated, and when you bill.

You can use [custom text](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-custom_text) to display these required terms in Checkout. A link to your pricing page can provide more detail, but it doesn’t replace showing the key recurring terms in Checkout. Test the disclosure on each payment path you offer, and update it whenever the offer changes, including when a package alias points to a new version.

## See also

- [Sell prepaid usage credits with Checkout](https://docs.stripe.com/payments/checkout/metronome-credit-purchases.md)
- [Create a Checkout Session](https://docs.stripe.com/api/checkout/sessions/create.md)
