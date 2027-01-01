<!-- Source URL: https://docs.stripe.com/payments/machine/mpp/tax -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Use Stripe Tax with machine payments

Learn how to collect customer addresses and record taxes for machine payments.

Stripe Tax helps you manage tax obligations for machine payments and track them alongside your other transactions. This guide shows you how to collect the required customer information, calculate tax, and record transactions with Stripe Tax.

Consult your tax advisor to determine your tax obligations.

## Before you begin

Before you begin, [set up a machine-payable endpoint](https://docs.stripe.com/payments/machine/mpp.md).

Also [set up Stripe Tax](https://docs.stripe.com/tax/set-up.md) and [add your tax registrations](https://docs.stripe.com/tax/registering.md#track-your-registrations-in-the-tax-dashboard). Stripe Tax only calculates tax in jurisdictions where you have an active registration.

## Collect customer addresses

Stripe Tax typically requires a customer address to calculate tax. The minimum required address information [varies by country](https://docs.stripe.com/tax/customer-locations.md#supported-formats):

- **United States**: Provide at least the customer’s postal code. For the most accurate calculation, provide the full address.
- **Canada and India**: Provide the customer’s postal code or province.
- **Other countries**: Provide the customer’s country code.

You can require the agent to include this information in the request body or retrieve it from the payment credential. See [Collect customer information](https://docs.stripe.com/payments/machine/mpp/collect-customer-information.md).

The following example requires the agent to provide the address in the request body:

```javascript
const invalidAddress = {
  error: 'A JSON request body containing address is required.',
  example: {
    address: {
      line1: '510 Townsend St',
      city: 'San Francisco',
      state: 'CA',
      postal_code: '94103',
      country: 'US',
    },
  },
  requirements: {
    US: 'address.postal_code is required.',
    CA: 'address.postal_code or address.state is required.',
    IN: 'address.postal_code or address.state is required.',
    other: 'address.country is required.',
  },
};

async function parseAddress(request) {
  const body = await request.clone().json().catch(() => null);
  if (!body?.address || typeof body.address !== 'object' || Array.isArray(body.address)) {
    return Response.json(invalidAddress, { status: 400 });
  }

  const input = body.address;
  const field = (name) => typeof input[name] === 'string' ? input[name].trim() : '';
  const country = field('country').toUpperCase();
  const postalCode = field('postal_code');
  const state = field('state');

  if (!/^[A-Z]{2}$/.test(country)) {
    return Response.json(
      { error: 'address.country must be a two-letter country code.' },
      { status: 400 }
    );
  }
  if (country === 'US' && !postalCode) {
    return Response.json(
      { error: 'United States addresses must include address.postal_code.' },
      { status: 400 }
    );
  }
  if (country === 'CA' && !postalCode && !state) {
    return Response.json(
      { error: 'Canadian addresses must include address.postal_code or address.state.' },
      { status: 400 }
    );
  }
  if (country === 'IN' && !postalCode && !state) {
    return Response.json(
      { error: 'Indian addresses must include address.postal_code or address.state.' },
      { status: 400 }
    );
  }

  return {
    country,
    ...(field('line1') && { line1: field('line1') }),
    ...(field('line2') && { line2: field('line2') }),
    ...(field('city') && { city: field('city') }),
    ...(state && { state }),
    ...(postalCode && { postal_code: postalCode }),
  };
}
```

## Create a tax calculation

Machine payments use a `PaymentIntent` to record a successful payment. To record tax, [create a Tax Calculation](https://docs.stripe.com/api/tax/calculations/create.md) and attach it to the `PaymentIntent`.

Your pricing model determines when to create the Tax Calculation:

- **Tax-exclusive pricing**: Create the Tax Calculation before returning the payment challenge so you know how much tax to include in the final total.
- **Tax-inclusive pricing**: You can defer the Tax Calculation until the request provides a payment credential.

Pass the Tax Calculation ID to the `PaymentIntent` through [hooks.inputs.tax.calculation](https://docs.stripe.com/api/payment_intents/create.md#create_payment_intent-hooks-inputs-tax-calculation). When the `PaymentIntent` succeeds, Stripe Tax records the transaction in the Dashboard.

If you use `stripe.defaultMethods` or charge through an SPT, set this parameter through the `paymentIntentOptions` charge argument. Otherwise, set it wherever your integration creates the `PaymentIntent`.

> #### Wait for a payment credential before calculating tax
> 
> If you use tax-inclusive pricing, don’t create a Tax Calculation before the request provides a payment credential. Pass a resolver function to `paymentIntentOptions`. When possible, `mppx` invokes the resolver after validating the credential. Otherwise, it invokes the resolver immediately before the final payment operation.

```javascript
import { Errors } from 'mppx';

function calculationParameters(address) {
  return {
    currency: 'usd',
    customer_details: {
      address,
      address_source: 'billing',
    },
    line_items: [{
      amount: paymentAmountMinor,
      quantity: 1,
      reference: 'mpp-payment',
      tax_behavior: 'inclusive',
      tax_code: 'txcd_10105001', // Replace with your product's tax code.
    }],
  };
}

function taxPaymentIntentOptions(address) {
  return async ({ challenge }) => {
    try {
      const calculation = await stripeClient.tax.calculations.create(
        calculationParameters(address),
        { idempotencyKey: `mpp_tax_${challenge.id}` }
      );

      return {
        hooks: {
          inputs: {
            tax: { calculation: calculation.id },
          },
        },
      };
    } catch (error) {
      if (
        error?.code === 'customer_tax_location_invalid' ||
        (typeof error?.param === 'string' &&
          error.param.startsWith('customer_details[address]'))
      ) {
        throw new Errors.BadRequestError({
          reason: 'Stripe Tax could not determine a tax location. Check the billing address',
        });
      }

      throw error;
    }
  };
}

// Update the paid endpoint.

export async function handler(request) {
  const address = await parseAddress(request);
  if (address instanceof Response) return address;
  const paymentIntentOptions = taxPaymentIntentOptions(address);

  const response = await mppx.charge(
    { amount: paymentAmount, paymentIntentOptions }
  )(request);

  if (response.status === 402) return response.challenge;

  return response.withReceipt(
    Response.json({ message: 'Payment accepted.' })
  );
}
```

## Handle micropayments

Stripe Tax rounds the calculated tax to the nearest minor currency unit. For small payments, the tax can round down to zero. Also review [Stripe Tax pricing](https://stripe.com/tax/pricing), because Stripe Tax fees can affect the economics of low-value payments.

> #### Interested in using Stripe Tax with machine payments and micropayments?
> 
> For more information on integrating machine payments and micropayments with Stripe Tax, email [machine-payments@stripe.com](mailto:machine-payments@stripe.com). Include your Stripe account ID and your use case.
