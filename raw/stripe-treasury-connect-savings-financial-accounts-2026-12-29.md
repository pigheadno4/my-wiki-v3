<!-- Source URL: https://docs.stripe.com/treasury/connect/savings-financial-accounts -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Savings financial accounts

Allow connected accounts to earn interest in a savings financial account.
Available in: GB
You can allow your eligible connected accounts to earn interest in a savings financial account.

> #### Request access
> 
> Having Treasury for platforms enabled doesn’t automatically grant you access to savings financial accounts—you must request access to this feature separately. Contact your Stripe representative to request access.

## Eligibility

- Only Accounts v2 connected accounts in the UK with Treasury for platforms enabled can have savings financial accounts.
- The connected account must also have a storage financial account.
- You must present the Stripe-provided business savings terms to each connected account’s authorized representative and record their acceptance.
- You must use an API-based onboarding flow. Stripe-hosted onboarding isn’t supported.

## Request business savings capabilities

Before you can attach a savings financial account, the connected account must have the `money_manager` configuration with active `business_savings` capabilities for inbound and outbound GBP movement.

[Update the Account](https://docs.stripe.com/api/v2/core/accounts/update.md?api-version=preview#v2_update_accounts-configuration-money_manager-capabilities) to request the capabilities.

```curl
curl -X POST https://api.stripe.com/v2/core/accounts/{{CONNECTED_ACCOUNT_ID}} \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "include": [
        "configuration.money_manager",
        "requirements"
    ],
    "configuration": {
        "money_manager": {
            "capabilities": {
                "business_savings": {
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
                }
            }
        }
    }
  }'
```

Use the `include` parameter to request `configuration.money_manager` and `requirements` details in the response so you can inspect the capability’s status and the [information you must collect](https://docs.stripe.com/treasury/connect/account-management/connected-accounts.md#requirements) from the connected account to activate the capabilities.

## Collect and record terms acceptance

Present the [Business Savings Financial Account terms](https://stripe.com/legal/business-savings-fa) to the connected account’s authorized representative. After the representative accepts, [update the Account](https://docs.stripe.com/api/v2/core/accounts/update.md?api-version=preview#v2_update_accounts-identity-attestations) to record their acceptance.

```curl
curl -X POST https://api.stripe.com/v2/core/accounts/{{CONNECTED_ACCOUNT_ID}} \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "include": [
        "configuration.money_manager",
        "requirements"
    ],
    "identity": {
        "attestations": {
            "terms_of_service": {
                "business_savings": {
                    "ip": "{{ACCEPTING_USER_IP}}",
                    "user_agent": "{{ACCEPTING_USER_AGENT}}",
                    "date": "{{ACCEPTED_AT_RFC3339}}"
                }
            }
        }
    }
  }'
```

Listen for the `v2.core.account.configuration.money_manager.capability_status_updated` event to track when the capabilities become active or handle other requirements as needed.

## Create the savings financial account

A connected account can have only one [savings financial account](https://docs.stripe.com/treasury/connect/account-management/financial-accounts.md#financial-account-types).

```curl
curl -X POST https://api.stripe.com/v2/money_management/financial_accounts \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -H "Stripe-Context: {{CONTEXT}}" \
  --json '{
    "type": "savings",
    "savings": {
        "holds_currencies": [
            "gbp"
        ]
    }
  }'
```

## Retrieve a savings financial account

You can retrieve the savings financial account to look up its details, including its status, balance, and interest rate.

```curl
curl -G https://api.stripe.com/v2/money_management/financial_accounts \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -H "Stripe-Context: {{CONTEXT}}" \
  -d types=savings
```

```json
{
  "id": "{{SAVINGS_FINANCIAL_ACCOUNT_ID}}",
  "object": "v2.money_management.financial_account",
  "type": "savings",
  "status": "open",
  "country": "GB",
  "balance": {
    "available": {
      "gbp": { "value": 0, "currency": "gbp" }
    },
    "inbound_pending": {
      "gbp": { "value": 0, "currency": "gbp" }
    },
    "outbound_pending": {
      "gbp": { "value": 0, "currency": "gbp" }
    }
  },
  "savings": {
    "holds_currencies": ["gbp"],
    "interest": {
      "rate": {
        "percentage": "2.0",
        "period": "annual"
      }
    }
  }
}
```

## Transfer to or from the savings financial account

After its status is `open`, you can move money in and out of the savings financial account. To comply with UK e-money regulations, you can only make closed-loop transfers between the connected account’s storage and savings financial accounts using an `OutboundTransfer`. Savings financial accounts don’t support Financial Addresses, Inbound Transfers, Outbound Payments, currency conversion, external payout methods, or v1 balance-transfer APIs.

```curl
curl -X POST https://api.stripe.com/v2/money_management/outbound_transfers \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -H "Stripe-Context: {{CONTEXT}}" \
  --json '{
    "from": {
        "financial_account": "{{STORAGE_FINANCIAL_ACCOUNT_ID}}",
        "currency": "gbp"
    },
    "to": {
        "payout_method": "{{SAVINGS_FINANCIAL_ACCOUNT_ID}}",
        "currency": "gbp"
    },
    "amount": {
        "value": 100000,
        "currency": "gbp"
    },
    "description": "Transfer to savings."
  }'
```

## Reconcile interest

Stripe posts the previous month’s realized interest to the connected account’s savings financial account on the second calendar day of each month as a read-only `EarnedCredit`. Listen for the `v2.money_management.earned_credit.succeeded` event signaling the credit. Use the earned credit ID to retrieve it for your ledger.

```curl
curl https://api.stripe.com/v2/money_management/earned_credits/{{EARNED_CREDIT_ID}} \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -H "Stripe-Context: {{CONTEXT}}"
```

```json
{
  "id": "{{EARNED_CREDIT_ID}}",
  "object": "v2.money_management.earned_credit",
  "financial_account": "{{SAVINGS_FINANCIAL_ACCOUNT_ID}}",
  "type": "interest",
  "status": "succeeded",
  "amount": {
    "value": 1250,
    "currency": "gbp"
  },
  "period": {
    "start_date": "2026-10-01",
    "end_date": "2026-10-31"
  },
  "description": "Interest for October 2026",
  "created": "2026-11-02T00:08:23.488Z",
  "status_transitions": {
    "succeeded_at": "2026-11-02T00:08:23.488Z"
  }
}
```

Record an earned credit where `type` is `interest` and `status` is `succeeded`. Stripe doesn’t provide daily accrual data. Record at least the following fields:

- `id` as the idempotency and reconciliation reference.
- `financial_account` as the credited savings financial account.
- `amount.value` and `amount.currency` as the realized interest.
- `period.start_date` and `period.end_date` as the earning period.
- `status_transitions.succeeded_at` as the posting time.

## Handle interest rate updates

The variable savings interest rate can increase or decrease. Listen for the `v2.money_management.financial_account.updated` event. Then [retrieve an event](https://docs.stripe.com/api/v2/core/events/retrieve.md) with an `evt_rate` ID prefix to view the rate change.

```json
{
  "id": "{{EVENT_ID}}",
  "object": "v2.core.event",
  "type": "v2.money_management.financial_account.updated",
  "related_object": {
    "id": "{{SAVINGS_FINANCIAL_ACCOUNT_ID}}",
    "type": "v2.money_management.financial_account"
  },
  "changes": {
    "before": {
      "savings": {
        "interest": {
          "rate": { "percentage": "2.0", "period": "annual" }
        }
      }
    },
    "after": {
      "savings": {
        "interest": {
          "rate": { "percentage": "2.25", "period": "annual" }
        }
      }
    }
  }
}
```

Confirm that the connected account’s savings financial account correctly reflects the rate change and notify your connected account representative in accordance with the Stripe Business Savings Financial Account terms.

## Simulate an interest payment

Use the Earned Credit test helper to simulate an interest posting in a sandbox connected account.

```curl
curl -X POST https://api.stripe.com/v2/money_management/test_helpers/earned_credits \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -H "Stripe-Context: {{CONTEXT}}" \
  --json '{
    "financial_account": "{{SAVINGS_FINANCIAL_ACCOUNT_ID}}",
    "type": "interest",
    "amount": {
        "value": 500,
        "currency": "gbp"
    }
  }'
```

Within 24 hours, confirm receipt of the sandbox `v2.money_management.earned_credit.succeeded` event and posting of the earned credit to the sandbox connected account.

## Close a savings financial account

When you close a savings financial account, you must specify an open storage financial account for the same connected account as the forwarding destination. Upon closing, Stripe transfers any remaining balance and any unpaid interest accrued through the closure date to the specified storage financial account.

```curl
curl -X POST https://api.stripe.com/v2/money_management/financial_accounts/{{SAVINGS_FINANCIAL_ACCOUNT_ID}}/close \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -H "Stripe-Context: {{CONTEXT}}" \
  --json '{
    "forwarding_settings": {
        "payout_method": "{{STORAGE_FINANCIAL_ACCOUNT_ID}}"
    }
  }'
```

After closing a savings financial account, keep the forwarding storage financial account open at least through the second calendar day of the following month to make sure accrued interest transfers successfully.
