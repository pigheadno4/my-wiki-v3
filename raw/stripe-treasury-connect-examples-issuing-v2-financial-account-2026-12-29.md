<!-- Source URL: https://docs.stripe.com/treasury/connect/examples/issuing-v2-financial-account -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Integrate Treasury with Issuing

Onboard to Issuing and create cards backed by your financial account.

This example use case shows an integration using a digital platform that partners with a variety of pet service providers, including grooming salons, veterinary clinics, and pet supply stores using *Connect* (Connect is Stripe's solution for multi-party businesses, such as marketplace or software platforms, to route payments between sellers, customers, and other recipients) and [Treasury for platforms](https://docs.stripe.com/treasury/connect.md). These service providers want to issue cards funded by their financial account that their employees can use for their business expenses.

The example integration requires the following steps:

- Create a [connected account](https://docs.stripe.com/treasury/connect/account-management/connected-accounts.md) for Treasury for platforms.
- Associate an Issuing program with the connected account.
- Onboard the connected account.
- Create a [financial account](https://docs.stripe.com/treasury/connect/account-management/financial-accounts.md).
- Create cardholders with Issuing.
- Create cards that are backed by a financial account.
- Create authorizations on the card.

> #### Develop in a sandbox
> 
> Begin in a [sandbox](https://docs.stripe.com/sandboxes.md) with access to Treasury for platforms and use that sandbox’s test API keys for all requests.

## Create the connected account

The platform [creates a connected account](https://docs.stripe.com/api/v2/core/accounts/create.md) for the service provider with `merchant` and `money_manager` configurations and requests the associated capabilities.

```curl
curl -X POST https://api.stripe.com/v2/core/accounts \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-06-24.preview" \
  --json '{
    "include": [
        "configuration.money_manager"
    ],
    "contact_email": "petgroom@example.com",
    "display_name": "Pet Grooming Shop",
    "identity": {
        "country": "gb",
        "entity_type": "company"
    },
    "configuration": {
        "merchant": {
            "mcc": "5814",
            "support": {
                "phone": "0000000000"
            },
            "capabilities": {
                "card_payments": {
                    "requested": true
                }
            }
        },
        "money_manager": {
            "capabilities": {
                "received_credits": {
                    "bank_accounts": {
                        "requested": true
                    }
                },
                "business_storage": {
                    "inbound": {
                        "gbp": {
                            "requested": true
                        }
                    },
                    "outbound": {
                        "gbp": {
                            "requested": true
                        }
                    }
                },
                "outbound_transfers": {
                    "bank_accounts": {
                        "requested": true
                    }
                },
                "outbound_payments": {
                    "bank_accounts": {
                        "requested": true
                    }
                }
            }
        }
    },
    "dashboard": "none",
    "defaults": {
        "currency": "gbp",
        "responsibilities": {
            "fees_collector": "application",
            "losses_collector": "application"
        }
    }
  }'
```

```json
{
  "id": "{{CONNECTED_ACCOUNT_ID}}",
  "object": "v2.core.account",
  "applied_configurations": ["merchant","money_manager"],
  "configuration": {
    "money_manager": {
      "capabilities": {
        "business_storage": { "inbound": { "gbp": { "requested": true, "status": "restricted" } }, "outbound": { "gbp": { "requested": true, "status": "restricted" } } }
      }
    }
  },
  "display_name": "Pet Grooming Shop",
  "dashboard": "none",
  "livemode": false
}
```

> #### Verify in the Dashboard
> 
> On the [Connected accounts page](https://dashboard.stripe.com/test/connect/accounts) in your Dashboard, confirm that the new connected account appears and has the `merchant` and `money_manager` configurations.

## Enable Issuing on the connected account

The platform defines a Card Program that specifies which type of card to issue, such as credit or debit and consumer or commercial. It can list its programs using the Programs API to get the ID of the program it wants to associate with the connected account.

```curl
curl https://api.stripe.com/v1/issuing/programs \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-06-24.preview; issuing_program_beta=v2"
```

The platform creates a matched program on behalf of the connected account, specifying the connected account’s ID in the `Stripe-Context` header. The request populates the `platform_program` parameter with the platform Issuing program ID from the list response and sets `is_default` to `true`. This automatically requests the `card_creator` configuration and capability for the connected account.

```curl
curl https://api.stripe.com/v1/issuing/programs \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview; issuing_program_beta=v2" \
  -H "Stripe-Context: {{CONTEXT}}" \
  -d "platform_program=iprg_12345" \
  -d is_default=true
```

The response shows the association.

```json
{
  "id": "iprg_12345",
  "object": "issuing.program",
  "created": 1682073456,
  "is_default": false,
  "metadata": {},
  "platform_program": "iprg_12345",
  "type": "other"
}
```

The platform listens for the `v2.core.account[configuration.card_creator].updated` [webhook](https://docs.stripe.com/webhooks.md) to confirm that the configuration was requested on the account.

```json
{
    "created": "2025-09-26T17:32:40.295Z",
    "id": "{{EVENT_ID}}",
    "object": "v2.core.event",
    "type": "v2.core.account[configuration.card_creator].updated",
    "data": {},
    "livemode": false,
    "reason": null,
    "related_object": {
      "id": "{{CONNECTED_ACCOUNT_ID}}",
      "type": "v2.core.account",
      "url": "/v2/core/accounts/{{CONNECTED_ACCOUNT_ID}}?include=configuration.card_creator"
    }
}
```

> #### Verify in the Dashboard
> 
> On the [Connected accounts page](https://dashboard.stripe.com/test/connect/accounts) in your Dashboard, select the connected account and confirm that `card_creator` has been requested.

## Onboard the connected account

The platform then [onboards the connected account](https://docs.stripe.com/connect/api-onboarding.md) by:

1. Retrieving the requirements generated for the requested capabilities.
2. Providing a form to collect the information required from your connected account.
3. Updating the `Account` with the collected information, specifying the connected account in the `Stripe-Context` header: `{{CONNECTED_ACCOUNT_ID}}` to identify the connected account as the account to update.

Alternatively, the platform can create an [account link](https://docs.stripe.com/connect/hosted-onboarding.md?accounts-namespace=v2&lang=curl#create-account-link) for the connected account with `use_case.type` set to `account_onboarding`. The platform sends the returned URL to the connected account before it expires so they can provide the required information in a Stripe-hosted interface.

The platform listens for the `v2.core.account[configuration.money_manager].capability_status_updated` [webhook](https://docs.stripe.com/webhooks.md) to confirm the capabilities are active for its connected account.

> #### Verify in the Dashboard
> 
> On the [Connected accounts page](https://dashboard.stripe.com/test/connect/accounts) in your Dashboard, select the connected account and confirm that all onboarding requirements are fulfilled and the account status is **Enabled**.

## Create the financial account

The platform creates a [storage financial account](https://docs.stripe.com/api/v2/money-management/financial-accounts/create.md?api-version=preview) for day-to-day operations, specifying the connected account ID in the `Stripe-Context` header to associate it with the financial account.

```curl
curl -X POST https://api.stripe.com/v2/money_management/financial_accounts \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-06-24.preview" \
  -H "Stripe-Context: {{CONTEXT}}" \
  --json '{
    "type": "storage",
    "storage": {
        "holds_currencies": [
            "gbp"
        ]
    },
    "metadata": {
        "name": "pet grooming"
    }
  }'
```

The response includes the financial account ID:

```json
{
  "id": "{{FINANCIAL_ACCOUNT_ID}}",
  "object": "v2.money_management.financial_account",
  "balance": {
    "available": { "gbp": { "value": 0, "currency": "gbp" } },
    "inbound_pending": { "gbp": { "value": 0, "currency": "gbp" } },
    "outbound_pending": { "gbp": { "value": 0, "currency": "gbp" } }
  },
  "country": "GB",
  "created": "2025-06-18T11:05:27.930Z",
  "metadata": { "name": "pet grooming" },
  "status": "pending",
  "status_details": null,
  "storage": { "holds_currencies": ["gbp"] },
  "type": "storage",
  "livemode": false
}
```

> #### Verify in the Dashboard
> 
> On the [Connected accounts page](https://dashboard.stripe.com/test/connect/accounts) in your Dashboard, select the connected account. Then, select **Financial accounts** to confirm that the storage financial account has been created and its status is **Open**.

## Create a financial address for the financial account

To allow the connected account to add funds through bank transfer, the platform [creates a financial address](https://docs.stripe.com/api/v2/money-management/financial-addresses/create.md?api-version=preview) for the financial account.

```curl
curl -X POST https://api.stripe.com/v2/money_management/financial_addresses \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-06-24.preview" \
  -H "Stripe-Context: {{CONTEXT}}" \
  --json '{
    "financial_account": "{{FINANCIAL_ACCOUNT_ID}}",
    "type": "gb_bank_account"
  }'
```

The response includes the ID of the financial address:

```json
{
  "id": "{{FINANCIAL_ADDRESS_ID}}",
  "object": "v2.money_management.financial_address",
  "created": "2025-06-19T19:17:54.607Z",
  "credentials": null,
  "currency": "gbp",
  "financial_account": "{{FINANCIAL_ACCOUNT_ID}}",
  "status": "active",
  "livemode": false
}
```

The platform [simulates receiving funds](https://docs.stripe.com/api/v2/money-management/financial-addresses/credit.md?api-version=preview) to test the financial account configuration and credentials.

```curl
curl -X POST https://api.stripe.com/v2/test_helpers/financial_addresses/{{FINANCIAL_ADDRESS_ID}}/credit \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-06-24.preview" \
  -H "Stripe-Context: {{CONTEXT}}" \
  --json '{
    "amount": {
        "value": 5000,
        "currency": "gbp"
    },
    "network": "fps"
  }'
```

The response indicates if the simulation was successful:

```json
{
  "object": "financial_address_credit_simulation",
  "status": "accepted",
  "livemode": false
}
```

Learn how to [fund a financial account in live mode using an external bank account](https://docs.stripe.com/treasury/connect/moving-money/fund-a-financial-account.md#external-account).

> #### Verify in the Dashboard
> 
> On the [Connected accounts page](https://dashboard.stripe.com/test/connect/accounts) in your Dashboard, select the connected account. Then, select **Financial accounts** and confirm that the available balance reflects the simulated funds.

## Create an Issuing cardholder

The platform [creates a cardholder](https://docs.stripe.com/api/issuing/cardholders/create.md?api-version=preview) representing an individual or business entity that the connected account can issue cards to. The `Stripe-Context` header specifies the connected account ID and creates the cardholder on the connected account instead of on the platform. The connected account can have multiple cardholders.

```curl
curl https://api.stripe.com/v1/issuing/cardholders \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Context: {{CONTEXT}}" \
  -d "name=Jenny Rosen" \
  --data-urlencode "email=jenny.rosen@example.com" \
  --data-urlencode "phone_number=+48008675309" \
  -d status=active \
  -d type=individual \
  -d "individual[first_name]=Jenny" \
  -d "individual[last_name]=Rosen" \
  -d "individual[dob][day]=1" \
  -d "individual[dob][month]=11" \
  -d "individual[dob][year]=1981" \
  -d "billing[address][line1]=211 Old Street" \
  -d "billing[address][city]=London" \
  -d "billing[address][postal_code]=EC1V9NR" \
  -d "billing[address][country]=GB"
```

The response is a [Cardholder](https://docs.stripe.com/api/issuing/cardholders/object.md) object.

```json
{
  "id":  "ich_12345",
  "object": "issuing.cardholder",
  "billing": {
    "address": {
      "line1": "211 Old Street",
      "city": "London",
      "postal_code": "EC1V9NR",
      "country": "GB"
    }
  },
  "company": null,
  "created": 1680415995,
  "email": "jenny.rosen@example.com",
  "individual": null,
  "livemode": false,
  "metadata": {},
  "name": "Jenny Rosen",
  "phone_number": "+48008675309",
  "redaction": null,
  "requirements": {
    "disabled_reason": "requirements.past_due",
    "past_due": [
      "individual.first_name",
      "individual.last_name"
    ]
  },
  "spending_controls": {
    "allowed_categories": [],
    "blocked_categories": [],
    "spending_limits": [],
    "spending_limits_currency": null
  },
  "status": "active",
  "type": "individual"
}
```

> #### Verify in the Dashboard
> 
> On the [Connected accounts page](https://dashboard.stripe.com/test/connect/accounts) in your Dashboard, select the connected account. Then, select the **Card issuing** tab and confirm that the new cardholder appears under **Cardholders**.

## Create cards backed by the financial account

The platform [creates a virtual card](https://docs.stripe.com/api/issuing/cards/create.md) for each cardholder, specifying the financial account ID in the `financial_account_v2` parameter to fund the card from the financial account.

> #### Physical card specifications
> 
> The platform could also create a [physical card](https://docs.stripe.com/issuing/cards/physical.md), which requires a shipping address and can specify shipment packaging and delivery service details.

```curl
curl https://api.stripe.com/v1/issuing/cards \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Context: {{CONTEXT}}" \
  -d "cardholder=ich_12345" \
  -d type=virtual \
  -d currency=gbp \
  -d "financial_account_v2={{FINANCIAL_ACCOUNT_ID}}"
```

The response contains a `Card` object and includes the card ID and the financial account it’s associated with. The `issuing_card.created` [webhook](https://docs.stripe.com/webhooks.md) event is emitted.

```json
{
  "id":  "ic_12345",
  "object": "issuing.card",
  "brand": "Visa",
  "cancellation_reason": null,
  "cardholder": {
    "id":  "ich_12345",
    "object": "issuing.cardholder",
    "billing": {
      "address": {
        "city": "London",
        "country": "GB",
        "line1": "211 Old Street",
        "line2": null,
        "postal_code": "EC1V9NR"
      }
    },
    "company": null,
    "created": 1759766976,
    "email": "jenny.rosen@example.com",
    "individual": {
      "card_issuing": null,
      "dob": null,
      "first_name": "Jenny",
      "last_name": "Rosen",
      "verification": {
        "document": {
          "back": null,
          "front": null
        }
      }
    },
    "livemode": true,
    "metadata": {},
    "name": "Jenny Rosen",
    "phone_number": "+447470677054",
    "preferred_locales": [],
    "requirements": {
      "disabled_reason": null,
      "past_due": []
    },
    "spending_controls": {
      "allowed_categories": [],
      "allowed_merchant_countries": [],
      "blocked_categories": [],
      "blocked_merchant_countries": [],
      "spending_limits": [],
      "spending_limits_currency": null
    },
    "status": "active",
    "type": "individual"
  },
  "created": 1759767440,
  "currency": "gbp",
  "exp_month": 11,
  "exp_year": 2028,
  "financial_account_v2": "{{FINANCIAL_ACCOUNT_ID}}",
  "last4": "8949",
  "livemode": true,
  "metadata": {},
  "migrate_tokens_from": null,
  "personalization_design": null,
  "pin": {
    "offline_pin": {
      "last_known_status": "active"
    },
    "online_pin": {
      "status": "active"
    },
    "status": "active"
  },
  "replaced_by": null,
  "replacement_for": null,
  "replacement_reason": null,
  "second_line": null,
  "shipping": null,
  "spending_controls": {
    "allowed_categories": null,
    "allowed_merchant_countries": null,
    "blocked_categories": null,
    "blocked_merchant_countries": null,
    "spending_limits": [
      {
        "amount": 50000,
        "categories": [],
        "interval": "daily"
      }
    ],
    "spending_limits_currency": "gbp"
  },
  "status": "inactive",
  "type": "virtual",
  "wallets": {
    "apple_pay": {
      "eligible": true,
      "ineligible_reason": null
    },
    "google_pay": {
      "eligible": false,
      "ineligible_reason": "missing_agreement"
    },
    "primary_account_identifier": null
  }
}
```

Card status defaults to `inactive` if not specified, so the platform must [activate the card](https://docs.stripe.com/api/issuing/cards/update.md) before the connected account can authorize spending transactions.

```curl
curl https://api.stripe.com/v1/issuing/cards/ic_12345 \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Context: {{CONTEXT}}" \
  -d status=active
```

> #### Verify in the Dashboard
> 
> On the [Connected accounts page](https://dashboard.stripe.com/test/connect/accounts) in your Dashboard, select the connected account. Then, select the **Card issuing** tab and confirm that the virtual card appears under **Cards**.

## Create authorizations on the card

The platform simulates the connected account authorizing card transactions by using the [test helper](https://docs.stripe.com/api/issuing/authorizations/test_mode_create.md?api-version=preview) in a sandbox, using the connected account ID in the `Stripe-Context` header.

```curl
curl https://api.stripe.com/v1/test_helpers/issuing/authorizations \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Context: {{CONTEXT}}" \
  -d amount=1000 \
  -d "card=ic_12345"
```

This creates an authorization object.

```json
{
  "id": "{{AUTHORIZATION_ID}}",
  "object": "issuing.authorization",
  "amount": 1000,
  "amount_details": {
    "atm_fee": null,
    "cashback_amount": null
  },
  "approved": true,
  "authorization_method": "keyed_in",
  "balance_transactions": [],
  "card": "ic_12345",
  "cardholder": "ich_12345",
  "created": 1540586461,
  "currency": "gbp",
  "livemode": false,
  "merchant_amount": 0,
  "merchant_currency": "gbp",
  "merchant_data": {
    "category": "taxicabs_limousines",
    "category_code": "4121",
    "city": "London",
    "country": "GB",
    "name": "Rocket Rides",
    "network_id": "1234567890",
    "postal_code": "EC1V9NR",
    "state": "CA",
    "terminal_id": null
  },
  "metadata": {},
  "network_data": null,
  "pending_request": null,
  "redaction": null,
  "request_history": [],
  "status": "reversed",
  "transactions": [],
  "verification_data": {
    "address_line1_check": "not_provided",
    "address_postal_code_check": "match",
    "cvc_check": "match",
    "expiry_check": "match"
  },
  "wallet": null
}
```

> #### Verify in the Dashboard
> 
> On the [Connected accounts page](https://dashboard.stripe.com/test/connect/accounts) in your Dashboard, select the connected account. Then, select the **Card issuing** tab and confirm that the test authorization appears under **Recent transactions**.

The platform can also perform other operations such as simulating captures, creating refunds and disputes using the [test helper APIs](https://docs.stripe.com/api/issuing/authorizations.md?api-version=preview).

The platform [lists the financial accounts](https://docs.stripe.com/api/v2/money-management/financial-accounts/list.md?api-version=preview) of the connected account to verify the balance.

```curl
curl https://api.stripe.com/v2/money_management/financial_accounts \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-06-24.preview" \
  -H "Stripe-Context: {{CONTEXT}}"
```

The response returns the balance information.

```json
{
  "data": [
    {
      "id": "{{FINANCIAL_ACCOUNT_ID}}",
      "object": "v2.money_management.financial_account",
      "balance": {
        "available": { "gbp": { "value": 4000, "currency": "gbp" } },
        "inbound_pending": { "gbp": { "value": 0, "currency": "gbp" } },
        "outbound_pending": { "gbp": { "value": 0, "currency": "gbp" } }
      },
      "country": "GB",
      "status": "open",
      "storage": { "holds_currencies": ["gbp"] },
      "type": "storage",
      "livemode": false
    }
  ],
  "next_page_url": null,
  "previous_page_url": null
}
```

> #### Verify in the Dashboard
> 
> On the [Connected accounts page](https://dashboard.stripe.com/test/connect/accounts) in your Dashboard, select the connected account. Then, select the **Financial accounts** tab and confirm that the financial account available balance has decreased by the authorized amount.
