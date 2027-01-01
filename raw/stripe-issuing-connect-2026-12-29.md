<!-- Source URL: https://docs.stripe.com/issuing/connect -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Set up an Issuing and Connect integration

Learn how to issue cards on connected accounts.

> #### Accounts v2 API compatibility
> 
> The Accounts v2 API doesn’t support Issuing workflows. If you have accounts created with Accounts v2, you can use Accounts v1 endpoints to manage their Issuing capabilities such as `card_issuing`.

*Stripe Connect* (Connect is Stripe's solution for multi-party businesses, such as marketplace or software platforms, to route payments between sellers, customers, and other recipients) provides Stripe Issuing platforms with foundational infrastructure to manage funds flows and compliance requirements. In a Connect integration, the platform account makes API calls on behalf of the connected accounts.

## When to use Connect 

If you need to issue cards for users that aren’t directly employed by your business, set up Stripe Connect for your Issuing integration. For example, a business building a new expense management product for small businesses can integrate with Connect. Each small business that uses the expense management product is set up as a connected account.

After you set up and onboard connected accounts, your customers can support their card spend by funding their Issuing balance from their external bank account (or, in certain cases, your customers’ spend can be supported by your platform Issuing balance).  Your customers can also create cardholders and cards and set up spending controls.

> For stablecoin-backed card programs, you can issue prepaid or debit cards backed by stablecoin balances to connected accounts in more than 60 countries across the US, Latin America, the Caribbean, Africa, and Asia. See [stablecoin-backed card issuing](https://docs.stripe.com/issuing/stablecoin-cards.md).

## Create connected accounts with Issuing capabilities

To issue cards, each business entity must use a connected account. Issuing only supports connected accounts that don’t use a Stripe-hosted Dashboard, and where your platform is responsible for requirements collection and loss liability, also known as a Custom connected account. Learn how to [create connected accounts](https://docs.stripe.com/connect/interactive-platform-guide.md?connect-charge-type=direct&connect-loss-liability-owner=platform) that work with Issuing. All accounts must request the `card_issuing` and `transfers` [account capabilities](https://docs.stripe.com/connect/account-capabilities.md).

> Enabling Issuing on non-custom connected accounts is a new feature. [Contact Stripe support](https://support.stripe.com/contact) to request access.

#### Create an account

Create a new connected account [through the Dashboard](https://docs.stripe.com/connect/dashboard/managing-individual-accounts.md#creating-accounts) or using the API with [create Account](https://docs.stripe.com/api/accounts/create.md).

In [sandboxes](https://docs.stripe.com/sandboxes.md), connected accounts can’t receive or spend real money and can’t be used in live mode, but they’re identical in configuration and functionality.

```curl
curl https://api.stripe.com/v1/accounts \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d country=US \
  -d "capabilities[transfers][requested]=true" \
  -d "capabilities[card_issuing][requested]=true" \
  -d "controller[stripe_dashboard][type]=none" \
  -d "controller[fees][payer]=application" \
  -d "controller[losses][payments]=application" \
  -d "controller[requirement_collection]=application"
```

#### Enable Issuing on existing connected accounts

If your platform already has a Connect integration with connected accounts, you can request Issuing on those accounts [through the Dashboard](https://docs.stripe.com/connect/dashboard/managing-individual-accounts.md#updating-capabilities) or through the API.

```curl
curl https://api.stripe.com/v1/accounts/{{CONNECTED_ACCOUNT_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "capabilities[card_issuing][requested]=true"
```

If your platform already has [connected accounts](https://docs.stripe.com/connect/accounts.md), make sure they have a supported configuration for Issuing or Treasury for platforms. Issuing only supports connected accounts that don’t use a Stripe-hosted Dashboard, and where your platform is responsible for requirements collection and loss liability, also known as a Custom connected account. If this isn’t the case, you must create new accounts to use Issuing or Treasury for platforms. You can see your existing account’s configuration on the [Connected accounts](https://dashboard.stripe.com/connect/accounts) page in your Dashboard.

You can also use the API to retrieve the account information and verify that the `capabilities` property has the Issuing capability requested. The capability won’t be active until all the requirements are fulfilled.

```curl
curl https://api.stripe.com/v1/accounts \
  -u "<<YOUR_SECRET_KEY>>:"
```

```json
{
  "object": "list",
  "data": [
    {
      "id": "acct_1234",
      "object": "account",
      ...
      "capabilities": {
        "card_issuing": "inactive",
        "transfers": "active"
      },
      ...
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
      }
    },
    ...
  ]
}
```

## Start the identity verification process

After you create a connected account, you need to provide more information about the account holder. The [capability object](https://docs.stripe.com/api/capabilities/object.md) has a `requirements` hash that contains `currently_due` [identity verification requirements](https://docs.stripe.com/connect/handling-api-verification.md). The user must provide the details itemized in the `requirements` hash to enable Issuing capabilities.

If you create a test Account object and want to bypass onboarding requirements to test functionality, use the [Accounts update API](https://docs.stripe.com/api/accounts/update.md) to provide [test values](https://docs.stripe.com/connect/testing-verification.md) that fulfill all the requirements.

Depending on the [business type](https://docs.stripe.com/connect/identity-verification.md#business-type), the user provides details about the individual, company, non-profit organization, or government entity (Treasury for platforms doesn’t support government entities).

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

## Collect and verify required information  

When you create a connected account and request capabilities, the response returns a list of all required information. To see the requirements specific to a capability, [retrieve the account capability](https://docs.stripe.com/api/capabilities/retrieve.md) and look at `requirements.past_due`.

If you don’t intend to allow your connected accounts to [pay out an Issuing balance to an external account](https://docs.stripe.com/issuing/connect/funding.md#pay-out-an-issuing-balance), then you can ignore requirements past_due for `external_account`.

Here are the requirements to activate the `card_issuing` capability:

| FIELD | PARAMETER | ADDITIONAL NOTES |
| --- | --- | --- |
| Legal name | `company.name` |
| Business address | `company.address.*` | The address can’t be a P.O. box, a Highway Contract (HC) box, or a private mailbox. It must be in the US for US-based accounts, UK for UK-based accounts, or a European country for Europe-based accounts. |
| Business type | `business_type` | The business type can be company, individual, or non-profit. |
| Company tax ID | `company.tax_id` |
| Phone | `company.phone` |
| Merchant category code | `business_profile.mcc` |
| URL | `business_profile.url` | If the user doesn’t have a URL, you can provide the `business_profile.product_description` instead. |
| Estimated worker count | `business_profile.estimated_worker_count` | An estimated upper bound of your workers (employees, contractors, vendors, and so on) currently working for the business. |
| Annual revenue | `business_profile.annual_revenue` | The user’s gross annual revenue for its preceding fiscal year. |
| Terms of service | `settings.card_issuing.tos_acceptance.ip` `settings.card_issuing.tos_acceptance.date` | Record the connected accounts [accepting the Issuing terms of service](https://docs.stripe.com/issuing/connect/tos_acceptance.md). |

#### Representatives and beneficial owners

Companies and non-profit organizations must have at least one *Representative* that’s an executive (`relationship.executive`) or director (`relationship.director`) with significant responsibility to control, manage, or direct the company.

You must also provide information for any *Beneficial Owner* who ultimately owns more than 25% of the company.

The key distinction is that a *Representative* is always required, while the requirement to provide *Beneficial Owners* is conditional:

- If your company has owners with more than a 25% ownership, you must provide their information.
- If no individual owns more than 25% of the company, you don’t need to provide owner details. Instead, you must attest that you provided all applicable owners using the `company.owners_provided` parameter.

Learn more about [beneficial owners, representatives, and directors](https://support.stripe.com/questions/beneficial-owner-and-director-definitions).

| FIELD | PARAMETER | ADDITIONAL NOTES |
| --- | --- | --- |
| Legal name | `first_name`, `last_name` |
| Date of birth | `dob.day`, `dob.month`, `dob.year` |
| Residential address | `address.*` | The address can’t be a P.O. box, a Highway Contract (HC) box, or a private mailbox. It must be in the US for US-based accounts. |
| Email | `email` | Only required for the representative |
| Title | `title` | Examples for the title include CEO or Director. Only required for the representative. |
| US Tax ID or last 4 digits of SSN | `id_number` | Accounts of US-based platforms must provide a social security number, and non-US tax ID numbers or government-issued ID documents aren’t accepted as a substitute. You can provide either the full nine-digit social security number (`id_number`) or the last four digits (`ssn_last_4`) initially. If verification with the last four digits is unsuccessful, then the full nine-digit number is required. |
| ID document scan | `verification.document` | Required only if SSN verification is unsuccessful. See the [acceptable verification documents by country](https://docs.stripe.com/connect/handling-api-verification.md#acceptable-verification-documents). |

## Handle new requirements coming due and changes to the capability status

Sometimes after providing all required information, an account might need to provide additional details or documents. These new requirements appear in the [requirements.eventually_due](https://docs.stripe.com/api/accounts/object.md#account_object-requirements-eventually_due) array or in [requirements.currently_due](https://docs.stripe.com/api/accounts/object.md#account_object-requirements-currently_due). Set up your integration to listen for changes to account requirements by [using webhooks](https://docs.stripe.com/connect/handling-api-verification.md?accounts-namespace=v1#verification-process).

If the capability is already `active` and the account doesn’t satisfy new requirements due on that capability before the [current deadline](https://docs.stripe.com/api/accounts/object.md#account_object-requirements-current_deadline), the capability becomes `inactive` until the requirements are satisfied.

### Document uploads

If an account’s information can’t be verified, Stripe might require a document to verify the identity of a person (for example, a Passport) or to verify information about the legal entity (for example, a letter from the tax authority). To satisfy document requirements, platforms can send the user to Connect Onboarding (where they’ll be [prompted to upload the document](https://docs.stripe.com/connect/custom/hosted-onboarding.md#new-reqs-due)), or collect the document from the account in another interface and [upload it through the API](https://docs.stripe.com/connect/handling-api-verification.md#upload-a-file).

### Failure to verify identity within 29 days of the initial application 

After an account submits all the [required information](https://docs.stripe.com/issuing/connect.md#required-verification-information) for Issuing and accepts the Issuing terms of service, Stripe considers the application complete. If we can’t verify an account’s information, the capability remains `inactive` until the account provides additional information or uploads a document.

If the account remains `inactive` 29 days after completing the application, you must send an email notice to the account informing them that we couldn’t verify their identity ([see the template](https://docs.stripe.com/issuing/commercial-compliance/issuing-regulated-customer-notices.md?issuing-notices-sender=stripe#spend-card-application-rejected-for-failure-to-verify-identity)).

Stripe monitors for completed applications with unverified identities, and takes the following action after 29 days in live mode and after 1 hour in [sandboxes](https://docs.stripe.com/connect/testing.md):

- [Generates an account notice](https://docs.stripe.com/issuing/commercial-compliance/issuing-regulated-customer-notices.md?issuing-notices-sender=stripe#events-that-require-a-customer-notice)
- Clears the [Issuing terms of service acceptance hash](https://docs.stripe.com/api/accounts/object.md#account_object-settings-card_issuing-tos_acceptance) so terms acceptance becomes a `currently_due` requirement

You can submit a new application at any time by updating the business information and recording a new acceptance of Issuing’s terms.

Stripe recommends that you present the terms of service as the last step of onboarding, which allows you to track the timing of application completion by referring to the term’s [acceptance date](https://docs.stripe.com/api/accounts/object.md#account_object-settings-card_issuing-tos_acceptance-date).

### Terms of service violations

If Stripe identifies a connect account that has violated Stripe’s terms of service, Stripe sets the Issuing capability on the account to `inactive`, deactivates any cards, and notifies the account (see [the email template](https://docs.stripe.com/issuing/commercial-compliance/issuing-regulated-customer-notices.md?issuing-notices-sender=stripe#account-closed-by-stripe-for-terms-of-service-violation)). This might happen when an account’s cards are used in relation to [prohibited or restricted businesses](https://stripe.com/legal/restricted-businesses), such as illegal activities, gambling, firearms, adult content, or cryptocurrencies, or in relation to [prohibited, abusive, or noncompliant Issuing activities](https://stripe.com/legal/restricted-businesses#additional-product-specific-prohibitions), such as consumer spending, lending, or primarily international use.

### Accounts inactive for more than 395 days

Stripe disables issuing on accounts that haven’t completed any card transactions in the past 13 months (395 days). For accounts with additional capabilities, Stripe only disables Issuing if there have also been no payments or Treasury for platforms transactions in the prior 395 days, and the financial account balance is 9.99 USD or less.

When Issuing is disabled for inactivity, the Connect account’s card_issuing capability status changes to `inactive` and the capability requirements show a [disabled_reason](https://docs.stripe.com/api/capabilities/object.md#capability_object-requirements-disabled_reason) of `rejected.inactivity`. Learn more about [managing inactive accounts](https://support.stripe.com/questions/issuing-managing-inactive-connect-accounts) with Issuing.

## Create cardholders and cards

A Cardholder object represents an individual or business entity that you can issue cards to. Each cardholder needs to be associated with a connected account to be issued a virtual or physical card. One connected account can have many cardholders.

For stablecoin-backed consumer card programs, Bridge manages cardholder creation and identity verification. See the [Bridge documentation](https://apidocs.bridge.xyz/platform/cards/overview/kyc) for details on Bridge-managed cardholders.

Learn more about [Cardholders and cards](https://docs.stripe.com/issuing/connect/cardholders-and-cards.md).

## Add funds

The Issuing balance is separate from the connected account’s main balance. When issued cards are used for transactions, they draw from the Issuing balance.

Before an issued card can be used for transactions, you must first allocate funds to the connected account’s [Issuing balance](https://docs.stripe.com/issuing/funding/balance.md) associated with the card. An Issuing Balance holds funds reserved for the card and is safely separated from earnings, [payouts](https://docs.stripe.com/payouts.md), and funds from other Stripe products. Learn how to [fund connected accounts](https://docs.stripe.com/issuing/connect/funding.md) for Issuing.

For stablecoin-backed card programs, cards draw from a stablecoin balance rather than a fiat Issuing balance. See [Stablecoin-backed Issuing cards](https://docs.stripe.com/issuing/stablecoin-cards-for-financial-accounts.md) for funding details.

(See full diagram at https://docs.stripe.com/issuing/connect)

```text
[platform] --> [Platform Issuing Balance]
[platform] --> [account]
[account] --> [Issuing Balance]
[account] --> [Cardholder]
[Cardholder] --> [Card]
[Issuing Balance] --> [Card]
[bank] --> [Issuing Balance]
[bank] --> [Platform Issuing Balance]
```

## Use the Dashboard for Issuing with Connect 

View the connected accounts on your platform and create new accounts from the [Connected accounts](https://dashboard.stripe.com/connect/accounts) page in the Dashboard. An account might appear as `restricted` in the Dashboard if requirements are `past_due` for any of the requested capabilities (including `transfers`). You can ignore this if `card_issuing` is active.

You can also do the following from the dashboard:

- View account activity for a selected account.
- Edit business and personal details for a selected account.
- Create cardholders, cards, or test authorizations on the account. To do so, view your connected account details, then go to **Card issuing**.
- View program details for a selected account. Follow the above steps to **View Dashboard as (account name)**, then go to **Settings**, the **Issuing** section, and click [Card programs](https://dashboard.stripe.com/settings/issuing/card-programs).

You can also access the Issuing page for a connected account directly by navigating to this URL and replacing `{{CONNECT_ACCOUNT_ID}}` with the appropriate value: `https://dashboard.stripe.com/connect/accounts/{{CONNECT_ACCOUNT_ID}}/issuing/cards`

As the platform, only you can view the Dashboard on behalf of your connected accounts. Your connected accounts won’t have a Stripe username or password, or access to the Dashboard.

## Optional: Set up spending controls

You can use spending controls to block [merchant categories](https://docs.stripe.com/issuing/categories.md) (for example, bakeries), or to set spending limits such as 100 USD per authorization or 3000 USD per month. You can apply them to [Cards](https://docs.stripe.com/api/issuing/cards/object.md#issuing_card_object-spending_controls) and [Cardholders](https://docs.stripe.com/api/issuing/cardholders/object.md#issuing_cardholder_object-spending_controls) by either setting their `spending_controls` fields when you create them or by updating them later. Spending controls are set up for the cards and cardholders in a connected account.

Learn more about [spending controls](https://docs.stripe.com/issuing/controls/spending-controls.md).
