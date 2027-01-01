<!-- Source URL: https://docs.stripe.com/issuing/integration-guides/fleet -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Fleet integration guide

Build a Fleet financial services integration with Issuing.

Check out our introductory guide to using [embedded finance for SaaS Platforms](https://stripe.com/guides/introduction-to-embedded-finance).

Build a fleet offering by using Stripe [Issuing](https://docs.stripe.com/issuing.md) to create cards and process transactions for your customers’ business.

By the end of this guide, you’ll know how to:

- Create verified connected accounts representing your business customers.
- Create cards for your business customers and use these cards to spend funds.
- Understand the additional fleet specific fields collected at the pump or point of sale.

## Before you begin

1. Sign up for a [Stripe account](https://dashboard.stripe.com/register).
2. [Activate Issuing](https://dashboard.stripe.com/issuing/activate) in a *sandbox* (A sandbox is an isolated test environment that allows you to test Stripe functionality in your account without affecting your live integration. Use sandboxes to safely experiment with new features and changes) environment from the Dashboard.
3. Configure your [Connect platform branding settings](https://dashboard.stripe.com/settings/connect/stripe-dashboard/branding) for your business and add an icon.

## Overview 

Stripe Issuing enables fleet management platforms and operators to create and manage customized fleet card programs with physical or virtual payment cards. Issuing allows users to efficiently control, manage, and reconcile expenses related to their clients’ electric or traditional fuel vehicle fleets.

The Stripe platform provides advanced capabilities with open-loop cards accepted anywhere, real-time spend controls at the point of purchase, advanced fraud protection that uses fraud tools and authorization signals from Stripe, and the ability to define card benefits unique to your program, such as 1% cashback on fuel spend. Fleet providers can also issue cards tied to individual or groups of vehicles, facilitating precise expense tracking (including odometer readings) and limiting spend to authorized drivers, merchants, or certain purchase categories.

The Stripe platform provides data access to identify insights in spend patterns, mileage, maintenance, and transaction details, allowing businesses to customize their fleet program. This approach provides greater operational efficiency with realized cost savings, as well as an oversight of card-based expenditure across fuel, repairs, food, accommodation, and more.

## Create connected accounts

> #### Accounts v2 API compatibility
> 
> The Accounts v2 API doesn’t support Issuing and Treasury workflows. If you have accounts created with Accounts v2, you can use Accounts v1 to manage the `treasury` and `card_issuing` capabilities. For details, see [Use Accounts as customers](https://docs.stripe.com/accounts-v2/use-accounts-as-customers.md).

### Create a connected account 

Create a connected account to represent a business customer of your platform. For your platform, each fleet operator would be represented as a connected account.

> #### Connect account types
> 
> Issuing only supports connected accounts that don’t use a Stripe-hosted Dashboard, and where your platform is responsible for requirements collection and loss liability, also known as a Custom connected account. Learn how to [create connected accounts](https://docs.stripe.com/connect/interactive-platform-guide.md?connect-charge-type=direct&connect-loss-liability-owner=platform) that work with Issuing. If your existing accounts don’t match this configuration, you must recreate them.

The following request creates a US-based connected account with the correct configuration and requests the requisite capabilities:

```curl
curl https://api.stripe.com/v1/accounts \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d country=US \
  -d "controller[stripe_dashboard][type]=none" \
  -d "controller[fees][payer]=application" \
  -d "controller[losses][payments]=application" \
  -d "controller[requirement_collection]=application" \
  -d "capabilities[transfers][requested]=true" \
  -d "capabilities[card_issuing][requested]=true" \
  -d "capabilities[us_bank_account_ach_payments][requested]=true"
```

The user’s account information appears in the response:

```json
{
    ...
    "id":   "{{CONNECTED_ACCOUNT_ID}}",
    "controller": {
      "stripe_dashboard": {
        "type": "none"
      },
      "fees": {
        "payer": "application"
      },
      "losses": {
        "payments": "application"
      },
      "is_controller": true,
      "type": "application",
      "requirement_collection": "application"
    },
    ...
}
```

Note the connected account’s `id`. You’ll provide this value to [authenticate](https://docs.stripe.com/connect/authentication.md) as the connected account by passing it into requests in the `Stripe-Account` header.

If a connected account already exists, you can add the requisite capabilities by specifying the connected account `id` in the request:

```curl
curl https://api.stripe.com/v1/accounts/{{CONNECTED_ACCOUNT_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "controller[stripe_dashboard][type]=none" \
  -d "controller[fees][payer]=application" \
  -d "controller[losses][payments]=application" \
  -d "controller[requirement_collection]=application" \
  -d country=US \
  --data-urlencode "email=jenny.rosen@example.com" \
  -d "capabilities[transfers][requested]=true" \
  -d "capabilities[card_issuing][requested]=true"
```

### Verify the connected account 

Choose one of the following onboarding options:

#### Stripe-hosted onboarding

[Stripe-hosted onboarding](https://docs.stripe.com/connect/hosted-onboarding.md) is a web form hosted by Stripe with your brand’s name, color, and icon. Stripe-hosted onboarding uses the [Accounts API](https://docs.stripe.com/api/accounts.md) to read the requirements and generate an onboarding form with robust data validation and is localized for all Stripe-supported countries.

Before using Connect Onboarding, you must provide the name, color, and icon of your brand in the Branding section of your [Connect settings page](https://dashboard.stripe.com/test/settings/connect).

You can use hosted onboarding to allow connected accounts to link an `external_account` (which is required for payouts) by enabling it through your [Connect Onboarding settings](https://dashboard.stripe.com/settings/connect).

To create an onboarding link for the connected account, use the [Account Links API](https://docs.stripe.com/api/account_links/create.md).

```curl
curl https://api.stripe.com/v1/account_links \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "account={{CONNECTED_ACCOUNT_ID}}" \
  --data-urlencode "refresh_url=https://example.com/reauth" \
  --data-urlencode "return_url=https://example.com/return" \
  -d type=account_onboarding
```

> For security reasons, don’t email, text, or send account link URLs directly to your connected account. We recommend that you distribute the account link URL from within your platform’s application, where their account is authenticated.

The response you receive includes the `url` parameter containing the link for your connected account to onboard to your platform.

```json
{
  "object": "account_link",
  "created": 1612927106,
  "expires_at": 1612927406,
  "url": "https://connect.stripe.com/setup/s/…"
}
```

#### Embedded onboarding

Embedded onboarding is a themeable onboarding UI with limited Stripe branding. Your platform embeds the [Account onboarding component](https://docs.stripe.com/connect/supported-embedded-components/account-onboarding.md) in your application, and your connected accounts interact with the embedded component without leaving your application. Embedded onboarding uses the [Accounts API](https://docs.stripe.com/api/accounts.md) to read the requirements and generate an onboarding form with robust data validation that’s localized for all Stripe-supported countries.

With embedded onboarding, you get a customized onboarding flow without the complexity and maintenance associated with updating your onboarding integration as compliance requirements change.

#### API onboarding

If you prefer to build custom onboarding for your connected accounts, use the [Accounts update API](https://docs.stripe.com/api/accounts/update.md) and [Persons update API](https://docs.stripe.com/api/persons/update.md) to update the relevant `Account` and `Person` objects with the required information.

You must show the [required agreements for Issuing](https://docs.stripe.com/issuing/commercial-compliance.md#issuing-terms) and record acceptance from connected accounts through the [Issuing TOS acceptance](https://docs.stripe.com/api/accounts/object.md#account_object-settings-card_issuing-tos_acceptance) hash.

```curl
curl https://api.stripe.com/v1/accounts/{{CONNECTED_ACCOUNT_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d business_type=company \
  -d "business_profile[mcc]=5999" \
  --data-urlencode "business_profile[url]=https://www.wesellsocks.com" \
  -d "business_profile[estimated_worker_count]=100" \
  -d "business_profile[annual_revenue][amount]=1000000" \
  -d "business_profile[annual_revenue][currency]=usd" \
  -d "business_profile[annual_revenue][fiscal_year_end]=2023-12-31" \
  -d "company[name]=Rocket Rides" \
  -d "company[tax_id]=11-3456789" \
  -d "company[address][line1]=123 Main St" \
  -d "company[address][city]=San Francisco" \
  -d "company[address][state]=CA" \
  -d "company[address][postal_code]=94111" \
  -d "company[address][country]=US" \
  -d "settings[card_issuing][tos_acceptance][ip]=192.168.123.132" \
  -d "settings[card_issuing][tos_acceptance][date]=1696634647"
```

```curl
curl https://api.stripe.com/v1/accounts/{{CONNECTED_ACCOUNT_ID}}/persons \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d first_name=Jenny \
  -d last_name=Rosen \
  -d "dob[day]=12" \
  -d "dob[month]=11" \
  -d "dob[year]=1978" \
  -d "address[line1]=510 Townsend Street" \
  -d "address[city]=San Francisco" \
  -d "address[state]=CA" \
  -d "address[postal_code]=94111" \
  -d "address[country]=US" \
  -d id_number=123456789 \
  --data-urlencode "email=jenny.rosen@example.com" \
  -d "relationship[representative]=true" \
  -d "relationship[owner]=true" \
  -d "relationship[percent_ownership]=0.75"
```

See [Handling verification with the API](https://docs.stripe.com/connect/handling-api-verification.md) for additional details on fulfilling onboarding requirements.

At this point, Stripe has created and verified the connected account with `active` relevant capabilities to use Issuing and Treasury for platforms.

To learn more, see:

- [Set up an Issuing and Connect integration](https://docs.stripe.com/issuing/connect.md)
- [Stripe hosted onboarding for connected accounts](https://docs.stripe.com/connect/custom/hosted-onboarding.md)
- [Creating and using connected accounts](https://docs.stripe.com/connect/interactive-platform-guide.md?connect-charge-type=direct&connect-loss-liability-owner=platform)
- [Identify verification for connected accounts](https://docs.stripe.com/connect/identity-verification.md)

## Create cardholders and cards

#### Embedded

The [Cardholder](https://docs.stripe.com/api/issuing/cardholders/object.md) is the individual driver (that is, employee or contractor) that’s authorized by your business customer to use card funding by the associated balance. The `Cardholder` object includes relevant details, such as a [name](https://docs.stripe.com/api/issuing/cardholders/object.md#issuing_cardholder_object-name) to display on cards and a [billing](https://docs.stripe.com/api/issuing/cardholders/object.md#issuing_cardholder_object-billing) address, which is usually the business address of the connected account or your platform.

Use the embedded [Issuing cards list component](https://docs.stripe.com/connect/supported-embedded-components/issuing-cards-list.md) to enable your connected accounts to create a [Card](https://docs.stripe.com/api/issuing/cards/object.md) for a Cardholder.

Note: The following is a preview/demo component that behaves differently than live mode usage with real connected accounts. The actual component has more functionality than what might appear in this demo component. For example, for connected accounts without Stripe dashboard access (custom accounts), no user authentication is required in production.

When [creating an Account Session](https://docs.stripe.com/api/account_sessions/create.md), enable the Issuing cards list component by specifying `issuing_cards_list` in the `components` parameter. You can enable or disable individual features of the Issuing cards list component by specifying the `features` parameter under `issuing_cards_list`.

```curl
curl https://api.stripe.com/v1/account_sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "account={{CONNECTED_ACCOUNT_ID}}" \
  -d "components[issuing_cards_list][enabled]=true" \
  -d "components[issuing_cards_list][features][card_management]=true" \
  -d "components[issuing_cards_list][features][cardholder_management]=true" \
  -d "components[issuing_cards_list][features][card_spend_dispute_management]=true" \
  -d "components[issuing_cards_list][features][spend_control_management]=true"
```

After creating the account session and [initializing ConnectJS](https://docs.stripe.com/connect/get-started-connect-embedded-components.md#account-sessions), you can render the Issuing cards list component in the front end:

#### JavaScript

```js
// Include this element in your HTML
const issuingCardsList = stripeConnectInstance.create('issuing-cards-list');
issuingCardsList.setShowSpendControls(true);
container.appendChild(issuingCardsList);
```

From here, users can click **Create card** to begin creating a new Cardholder and Card. The user can also activate the card during creation, or do so afterwards.

At this point, there’s an active card attached to a cardholder. See the [Issuing page](https://dashboard.stripe.com/issuing/overview) for the connected account to view the card and cardholder information.

To learn more, see:

- [Virtual cards with Issuing](https://docs.stripe.com/issuing/cards/virtual.md)
- [Physical cards](https://docs.stripe.com/issuing/cards/physical.md)
- [Use the Dashboard for Issuing with Connect](https://docs.stripe.com/issuing/connect.md#using-dashboard-issuing)
- [Create cards with the API](https://docs.stripe.com/api/issuing/cards.md)

#### API

### Create a cardholder 

The [Cardholder](https://docs.stripe.com/api/.md#issuing_cardholder_object) is the individual driver (that is, employee or contractor) that’s authorized to use card funding by the Issuing balance. The `Cardholder` object includes relevant details, such as a [name](https://docs.stripe.com/api/issuing/cardholders/object.md#issuing_cardholder_object-name) to display on cards and a [billing](https://docs.stripe.com/api/issuing/cardholders/object.md#issuing_cardholder_object-billing) address, which is usually the business address of the connected account or your platform.

The following API call creates a new `Cardholder`:

```curl
curl https://api.stripe.com/v1/issuing/cardholders \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Account: {{CONNECTED_ACCOUNT_ID}}" \
  -d "name=Jenny Rosen" \
  --data-urlencode "email=jenny.rosen@example.com" \
  --data-urlencode "phone_number=+18008675309" \
  -d status=active \
  -d type=individual \
  -d "individual[first_name]=Jenny" \
  -d "individual[last_name]=Rosen" \
  -d "individual[dob][day]=1" \
  -d "individual[dob][month]=11" \
  -d "individual[dob][year]=1981" \
  -d "billing[address][line1]=123 Main Street" \
  -d "billing[address][city]=San Francisco" \
  -d "billing[address][state]=CA" \
  -d "billing[address][postal_code]=94111" \
  -d "billing[address][country]=US"
```

Stripe returns a `Cardholder` object that contains the information you provided and sends the `issuing_cardholder.created` webhook event.

### Create a card 

Create a card and attach it to the `Cardholder` that you want to make the authorized user of the card.

In the following examples, we show you how to create a [virtual card](https://docs.stripe.com/issuing/cards/virtual.md). You can, however, create [physical cards](https://docs.stripe.com/issuing/cards/physical.md) and ship them to cardholders in live mode.

```curl
curl https://api.stripe.com/v1/issuing/cards \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Account: {{CONNECTED_ACCOUNT_ID}}" \
  -d currency=usd \
  -d type=virtual \
  -d "cardholder={{CARDHOLDER_ID}}"
```

Stripe returns a `Card` object on creation, and sends the `issuing_card.created` webhook event:

```json
{
  "id": "{{CARD_ID}}",
  "object": "issuing.card",
  "brand": "Visa",
  ...
  "status": "inactive",
  "type": "virtual"
}
```

You need to activate the card before a user can use it. While you can activate virtual cards in the same API call you used to create it, you must activate physical cards separately. When ready, activate the card by marking the `status` as `active`:

```curl
curl https://api.stripe.com/v1/issuing/cards/{{CARD_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Account: {{CONNECTED_ACCOUNT_ID}}" \
  -d status=active
```

At this point, there’s now an active card attached to a cardholder. See the [Issuing page](https://dashboard.stripe.com/issuing/overview) to view the card and cardholder information.

```json
{
  "id": "{{CARD_ID}}",
  "object": "issuing.card",
  "brand": "Visa",
  ...
  "status": "active",
  "type": "virtual"
}
```

To learn more, see:

- [Virtual cards](https://docs.stripe.com/issuing/cards/virtual.md)
- [Physical cards](https://docs.stripe.com/issuing/cards/physical.md)
- [Use the Dashboard for Issuing with Connect](https://docs.stripe.com/issuing/connect.md#using-dashboard-issuing)
- [Create cards with the API](https://docs.stripe.com/api/issuing/cards.md)

## Use the card

When a card is used to make a purchase, it generates an authorization request, which can be approved or declined in real-time.

(See full diagram at https://docs.stripe.com/issuing/integration-guides/fleet)

```text
[Cardholder] -- Fuel purchase attempted --> [Network]
[Network] -- Card network notifies Stripe --> [Stripe]
[Stripe] -- issuing_authorization.request: Request real-time decision --> [Server]
[Server] -- Approve and set max amount --> [Stripe]
[Stripe] -- Return result to card network --> [Network]
[Cardholder] -- Fueling completes up to amount --> [Network]
[Network] -- Card network notifies Stripe --> [Stripe]
[Stripe] -- issuing_authorization.updated: Final amount updated --> [Server]
```

With a configured fleet card program, you’ll access additional fleet-specific fields gathered at the pump or point of sale. This includes odometer reading, driver identification, fuel type, gallons pumped, and itemized non-fuel product details, enabled by a fleet-specific chip configuration on the card. This data becomes available at the point of purchase during authorization, and later when the transaction is processed. Some fuel dispensers allow [partial authorization](https://docs.stripe.com/issuing/purchases/authorizations.md#handling-other-authorizations).

### Create an authorization 

To observe the impact of card activity on the associated balance, generate a test authorization.

As a user with a Commercial Fleet card program, you receive specific fleet-related data on the [Authorization](https://docs.stripe.com/api/issuing/authorizations/object.md) object.

You can create a test authorization on the Issuing page of the Dashboard for the connected account, or with the following call to the [Authorizations API](https://docs.stripe.com/api/issuing/authorizations.md):

```curl
curl https://api.stripe.com/v1/test_helpers/issuing/authorizations \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "card={{CARD_ID}}" \
  -d amount=100 \
  -d authorization_method=chip \
  -d "fleet[cardholder_prompt_data][odometer]=42424" \
  -d "fleet[purchase_type]=fuel_purchase" \
  -d "fleet[service_type]=self_service" \
  -d "merchant_data[category]=automated_fuel_dispensers" \
  -d is_amount_controllable=true
```

After approval, Stripe creates an `Authorization` in a `pending` state while it waits for [capture](https://docs.stripe.com/issuing/purchases/transactions.md).

The authorized `amount` is the default amount held for a [fuel dispenser transaction](https://docs.stripe.com/issuing/purchases/authorizations.md#fuel-dispenser-authorizations) unless you’ve provided a different partial authorization amount in your response to the `issuing_authorization.request` webhook.

Make note of the authorization `id` that you’ll use to capture the funds:

```json
{
  "id": "{{AUTHORIZATION_ID}}",
  "object": "issuing.authorization",
  "amount": 10000,
  ...
  "fleet": {
    "cardholder_prompt_data": {
      "odometer": 42424
    },
    "purchase_type": "fuel_purchase",
    "service_type": "self_service"
  },
  "status": "pending",
  "transactions": []
}
```

### Simulate fuel dispenser completion 

In [sandboxes](https://docs.stripe.com/sandboxes.md), you can simulate the completion of fuel being dispensed using the following code:

```curl
curl https://api.stripe.com/v1/test_helpers/issuing/authorizations/{{AUTHORIZATION_ID}}/finalize_amount \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d final_amount=1000 \
  -d "fleet[cardholder_prompt_data][odometer]=42424" \
  -d "fleet[purchase_type]=fuel_purchase" \
  -d "fleet[reported_breakdown][fuel][gross_amount_decimal]=10.0" \
  -d "fleet[reported_breakdown][non_fuel][gross_amount_decimal]=0" \
  -d "fleet[reported_breakdown][tax][local_amount_decimal]=0.03" \
  -d "fleet[service_type]=self_service" \
  -d "fuel[industry_product_code]=001" \
  -d "fuel[quantity_decimal]=5.0" \
  -d "fuel[type]=unleaded_regular" \
  -d "fuel[unit]=us_gallon" \
  -d "fuel[unit_cost_decimal]=200"
```

The `Authorization` remains in a `pending` state until it’s [captured](https://docs.stripe.com/issuing/purchases/transactions.md). The amount is updated to reflect the total amount of fuel dispensed, and additional fleet-specific fields are now available:

```json
{
  "id": "{{AUTHORIZATION_ID}}",
  "object": "issuing.authorization",
  "amount": 1000,
  ...
  "fleet": {
    "cardholder_prompt_data": {
      "odometer": 42424
    },
    "purchase_type": "fuel_purchase",
    "reported_breakdown": {
      "fuel": {
        "gross_amount_decimal": "10.0"
      },
      "non_fuel": {
        "gross_amount_decimal": "0"
      },
      "tax": {
        "local_amount_decimal": "0.03",
        "national_amount_decimal": null
      }
    },
    "service_type": "self_service"
  },
  "fuel": {
    "industry_product_code": "001",
    "quantity_decimal": "5.0",
    "type": "unleaded_regular",
    "unit": "us_gallon",
    "unit_cost_decimal": "200"
  },
  "status": "pending",
  "transactions": []
}
```

### Capture the funds 

In sandboxes, you can capture the funds using the following code:

```curl
curl https://api.stripe.com/v1/test_helpers/issuing/authorizations/{{AUTHORIZATION_ID}}/capture \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "purchase_details[fleet][cardholder_prompt_data][odometer]=42424" \
  -d "purchase_details[fleet][purchase_type]=fuel_purchase" \
  -d "purchase_details[fleet][reported_breakdown][fuel][gross_amount_decimal]=10.0" \
  -d "purchase_details[fleet][reported_breakdown][non_fuel][gross_amount_decimal]=0" \
  -d "purchase_details[fleet][reported_breakdown][tax][local_amount_decimal]=0.03" \
  -d "purchase_details[fleet][service_type]=self_service" \
  -d "purchase_details[fuel][industry_product_code]=001" \
  -d "purchase_details[fuel][quantity_decimal]=5.0" \
  -d "purchase_details[fuel][type]=unleaded_regular" \
  -d "purchase_details[fuel][unit]=us_gallon" \
  -d "purchase_details[fuel][unit_cost_decimal]=200"
```

After the authorization is captured, Stripe creates an Issuing [Transaction](https://docs.stripe.com/issuing/purchases/transactions.md), the `status` of the authorization is set to `closed`.

As a user with a Commercial Fleet card program, you receive specific fleet-related data on the [Transaction](https://docs.stripe.com/api/issuing/transactions.md), (for example, to reconcile purchases).

```json
{
  "id": "{{TRANSACTION_ID}}",
  "object": "issuing.transaction",
  "amount": -1000,
  ...
  "purchase_details": {
    "fleet": {
      "cardholder_prompt_data": {
        "odometer": 42424
      },
      "purchase_type": "fuel_purchase",
      "reported_breakdown": {
        "fuel": {
          "gross_amount_decimal": "10.0"
        },
        "non_fuel": {
          "gross_amount_decimal": "0"
        },
        "tax": {
          "local_amount_decimal": "0.03",
          "national_amount_decimal": null
        }
      },
      "service_type": "self_service"
    },
    "fuel": {
      "industry_product_code": "001",
      "quantity_decimal": "5.0",
      "type": "unleaded_regular",
      "unit": "us_gallon",
      "unit_cost_decimal": "200"
    }
  }
}
```

## See also

- [Spending controls](https://docs.stripe.com/issuing/controls/spending-controls.md)
- [Issuing authorizations](https://docs.stripe.com/issuing/purchases/authorizations.md)
- [Issuing transactions](https://docs.stripe.com/issuing/purchases/transactions.md)
- [Working with Issuing cards and Treasury for platforms](https://docs.stripe.com/treasury/connect/legacy/v1/account-management/issuing-cards.md)
- [Manage transaction fraud](https://docs.stripe.com/issuing/manage-fraud.md)
