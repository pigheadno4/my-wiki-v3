# Braintree collection gaps · 2026-12-26

The [round manifest](manifest.md) separates catalog coverage from SDK coverage. The lists below overlap. Some catalog entries also appear in menus. A failed SDK route can belong to a page with other successful variants.

## SDK links without usable Markdown

Of 1,619 menu links, 36 returned HTTP 404, 56 returned just a heading and 12 returned an empty list under a heading. The [SDK ledger](sdk-coverage.csv) gives each exact menu and Markdown URL. Append the suffix to its parent to obtain the document path.

| Parent under /braintree/ | Response | SDK suffixes |
| --- | --- | --- |
| `docs/guides/3d-secure/3ri` | HTTP 404 | `ios/v7` |
| `docs/guides/3d-secure/authentication-insight` | HTTP 404 | `ios/v7` |
| `docs/guides/3d-secure/rules-manager` | HTTP 404 | `ios/v7` |
| `docs/guides/3d-secure/step-by-step-integration` | HTTP 404 | `javascript/v3` |
| `docs/guides/ach/client-side` | HTTP 404 | `javascript/v3` |
| `docs/guides/apple-pay/client-side` | HTTP 404 | `javascript/v3` |
| `docs/guides/client-sdk/setup` | HTTP 404 | `javascript/v2`, `javascript/v3` |
| `docs/guides/disputes/evidence-requirements` | HTTP 404 | `dotnet`, `java`, `node`, `php`, `python`, `ruby` |
| `docs/guides/drop-in/setup-and-integration` | HTTP 404 | `javascript/v3` |
| `docs/guides/google-pay/client-side` | HTTP 404 | `javascript/v3` |
| `docs/guides/hosted-fields/setup-and-integration` | HTTP 404 | `javascript/v2`, `javascript/v3` |
| `docs/guides/local-payment-methods/client-side-custom` | HTTP 404 | `javascript/v3`, `javascript/v4` |
| `docs/guides/paypal/client-side` | HTTP 404 | `javascript/v3` |
| `docs/guides/paypal/features/app-switch` | HTTP 404 | `javascript/v4` |
| `docs/guides/paypal/paypal-credit` | HTTP 404 | `javascript/v3` |
| `docs/guides/paypal/vault` | HTTP 404 | `javascript/v2`, `javascript/v3` |
| `docs/guides/sepa-direct-debit/configuration` | Heading only | `android/v5` |
| `docs/guides/unionpay/client-side` | HTTP 404 | `javascript/v3` |
| `docs/guides/unionpay/client-side` | Heading only | `javascript/v2` |
| `docs/guides/venmo/client-side` | HTTP 404 | `ios/v6`, `javascript/v3` |
| `docs/reference/request/dispute/add-file-evidence` | HTTP 404 | `dotnet`, `java`, `node`, `php`, `python`, `ruby` |
| `docs/reference/request/report/transaction-level-fees` | Heading only | `dotnet`, `java`, `node`, `php`, `python`, `ruby` |
| `docs/reference/request/transaction/update-details` | Heading only | `dotnet`, `java`, `node`, `php`, `python`, `ruby` |
| `docs/reference/response/add-on` | Heading only | `dotnet`, `java`, `node`, `php`, `python`, `ruby` |
| `docs/reference/response/address` | Heading only | `dotnet`, `java`, `node`, `php`, `python`, `ruby` |
| `docs/reference/response/amex-express-checkout-card` | Heading only | `dotnet`, `java`, `node`, `php`, `python`, `ruby` |
| `docs/reference/response/discount` | Heading only | `dotnet`, `java`, `node`, `php`, `python`, `ruby` |
| `docs/reference/response/document-upload` | Heading only | `dotnet`, `java`, `node`, `php`, `python`, `ruby` |
| `docs/reference/response/paypal-account` | Empty list | `dotnet`, `java`, `node`, `php`, `python`, `ruby` |
| `docs/reference/response/plan` | Heading only | `dotnet`, `java`, `node`, `php`, `python`, `ruby` |
| `docs/reference/response/sepa-debit-account` | Heading only | `dotnet`, `java`, `node`, `php`, `python`, `ruby` |
| `docs/reference/response/us-bank-account` | Empty list | `dotnet`, `java`, `node`, `php`, `python`, `ruby` |
| `docs/start/hello-client` | HTTP 404 | `javascript/v2`, `javascript/v3` |

## Catalog entries without a usable direct page or variant

All 63 returned HTTP 404 at the direct Markdown URL. The table shows the outcome after checking applicable SDK routes. A different destination is recorded under its own identity only when verified independently.

| Path under /braintree/ | Outcome |
| --- | --- |
| `articles/at-most-once` | Markdown returned 404 |
| `articles/guides/application-uploader` | Markdown returned 404 |
| `articles/guides/fx-optimizer` | Markdown returned 404 |
| `docs/deprecated/transparent-redirect/cc-fields` | Markdown and HTML returned 404 |
| `docs/deprecated/transparent-redirect/create-cc` | Markdown and HTML returned 404 |
| `docs/deprecated/transparent-redirect/create-customer` | Markdown and HTML returned 404 |
| `docs/deprecated/transparent-redirect/create-transaction` | Markdown and HTML returned 404 |
| `docs/deprecated/transparent-redirect/customer-fields` | Markdown and HTML returned 404 |
| `docs/deprecated/transparent-redirect/tr-fields` | Markdown and HTML returned 404 |
| `docs/deprecated/transparent-redirect/update-cc` | Markdown and HTML returned 404 |
| `docs/deprecated/transparent-redirect/update-customer` | Markdown and HTML returned 404 |
| `docs/guides/client-sdk/setup/javascript/v3` | Markdown returned 404 |
| `docs/guides/disputes/evidence-requirements` | All 6 menu links failed |
| `docs/guides/ec-braintree-sdk/client-side` | Markdown and HTML returned 404 |
| `docs/guides/ec-braintree-sdk/get-started` | Markdown and HTML returned 404 |
| `docs/guides/ec-braintree-sdk/server-side` | Markdown and HTML returned 404 |
| `docs/guides/ec-braintree-sdk/testing-go-live` | Markdown and HTML returned 404 |
| `docs/guides/functions/stream-data` | Markdown and HTML returned 404 |
| `docs/guides/fx-optimizer/configuration` | Markdown and HTML returned 404 |
| `docs/guides/fx-optimizer/overview` | Different destination |
| `docs/guides/fx-optimizer/server-side` | Markdown and HTML returned 404 |
| `docs/guides/fx-optimizer/testing-go-live` | Different destination |
| `docs/guides/local-payment-methods/blik` | Markdown and HTML returned 404 |
| `docs/guides/pinless-debit/optimized-debit-routing/optimized-debit` | Markdown and HTML returned 404 |
| `docs/reference/general/error-handling` | Markdown and HTML returned 404 |
| `docs/reference/request/add-on` | Markdown and HTML returned 404 |
| `docs/reference/request/address` | Markdown and HTML returned 404 |
| `docs/reference/request/apple-pay` | Markdown and HTML returned 404 |
| `docs/reference/request/client-token` | Markdown and HTML returned 404 |
| `docs/reference/request/credit-card` | Markdown and HTML returned 404 |
| `docs/reference/request/credit-card-verification` | Markdown and HTML returned 404 |
| `docs/reference/request/customer` | Markdown and HTML returned 404 |
| `docs/reference/request/discount` | Markdown and HTML returned 404 |
| `docs/reference/request/dispute` | Markdown and HTML returned 404 |
| `docs/reference/request/dispute/add-file-evidence` | All 6 menu links failed |
| `docs/reference/request/document-upload` | Markdown and HTML returned 404 |
| `docs/reference/request/merchant-account` | Markdown and HTML returned 404 |
| `docs/reference/request/payment-method` | Markdown and HTML returned 404 |
| `docs/reference/request/payment-method-nonce` | Markdown and HTML returned 404 |
| `docs/reference/request/plan` | Markdown and HTML returned 404 |
| `docs/reference/request/report` | Markdown and HTML returned 404 |
| `docs/reference/request/report/transaction-level-fees` | All 6 menu links failed |
| `docs/reference/request/settlement-batch-summary` | Markdown and HTML returned 404 |
| `docs/reference/request/subscription` | Markdown and HTML returned 404 |
| `docs/reference/request/transaction` | Markdown and HTML returned 404 |
| `docs/reference/request/transaction-line-item` | Markdown and HTML returned 404 |
| `docs/reference/request/transaction/clone-transaction` | Markdown and HTML returned 404 |
| `docs/reference/request/transaction/update-details` | All 6 menu links failed |
| `docs/reference/response/add-on` | All 6 menu links failed |
| `docs/reference/response/address` | All 6 menu links failed |
| `docs/reference/response/amex-express-checkout-card` | All 6 menu links failed |
| `docs/reference/response/discount` | All 6 menu links failed |
| `docs/reference/response/document-upload` | All 6 menu links failed |
| `docs/reference/response/paypal-account` | All 6 menu links failed |
| `docs/reference/response/plan` | All 6 menu links failed |
| `docs/reference/response/sepa-debit-account` | All 6 menu links failed |
| `docs/reference/response/transaction-shipment-tracker` | Markdown and HTML returned 404 |
| `docs/reference/response/us-bank-account` | All 6 menu links failed |
| `docs/start/create-transaction` | Markdown and HTML returned 404 |
| `docs/start/tutorial-hosted-fields-node` | No SDK menu |
| `graphql/explorer` | Markdown returned 404 |
| `graphql/integration_guides/paypal` | Markdown returned 404 |
| `graphql/reference` | Markdown returned 404 |

## Other records

The [failure ledger](failures.jsonl) also distinguishes 127 unsuccessful fallback probes from published SDK links. The original collector summary includes those probes in its failed variant count. Two earlier Node probes for client pages returned 404 before working child menus were found. Those attempts remain in the [HTTP log](transport.jsonl).
