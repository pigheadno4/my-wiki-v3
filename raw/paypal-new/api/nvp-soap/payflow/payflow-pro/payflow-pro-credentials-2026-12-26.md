<!-- Source URL: https://developer.paypal.com/api/nvp-soap/payflow/payflow-pro/payflow-pro-credentials.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: PayPal Payflow Pro API credentials and endpoints
---

# PayPal Payflow Pro API credentials and endpoints (/api/nvp-soap/payflow/payflow-pro/payflow-pro-credentials)



What can be done within the PayPal Manager or API depends on the role assigned to the user. You, as the administrator, create users with roles appropriate to the tasks they need to accomplish.

## API credentials [#api-credentials]

| Name      | Value                                                                                                                                                                                                                    | Note            |
| --------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------- |
| `PARTNER` | `PayPal` or the ID provided to you by the authorized PayPal reseller who registered you for the Gateway.                                                                                                                 | Case sensitive  |
| `VENDOR`  | Your merchant login ID created when you registered for the account.                                                                                                                                                      |                 |
| `USER`    | If you set up one or more additional users on the account, this value is the ID of the user authorized to process transactions. If, however, you have not set up additional users, `USER` has the same value as `VENDOR` | Case sensitive. |
| `PWD`     | The password you defined while registering for the account.                                                                                                                                                              | Case sensitive  |

> **Note:** **Important:** When logging into [PayPal Manager](https://manager.paypal.com), you may leave `USER` blank. If you are running API calls, you must specify `USER`.

### USER values [#user-values]

When an account is created, an admin user with the same name as the merchant login gets created. Use this default user or create new users and grant permissions as appropriate. For example, you can create a user and password for your developer and grant them `API_FULL_TRANSACTIONS` permission.

#### Create new user in PayPal Manager [#create-new-user-in-paypal-manager]

1. Login to [PayPal Manager](https://manager.paypal.com).
2. Click **Account Administration**.
3. Under **Manage Users**, click **Add User**.
4. Enter your manager login password, create a new user and password, fill in the required details, and click **Update**.
5. For **Select a Predefined Role**, choose a privilege level:

| Privilege Level            | Description of Capabilities                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| -------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `ADMIN`                    | Edit/View merchant account information (company details, contact information, and so on)Run all transaction typesRun Payflow transactionsChange Recurring Billing and Fraud Protection Filters settingsManage other user account settingsAssign a privilege level to each user                                                                                                                                                                                        |
| `ADMIN_TRANSACTIONS`       | All `ADMIN` privileges except user management, such as adding or removing users on the account, managing user account settings, or assigning privilege levels to users                                                                                                                                                                                                                                                                                                |
| `API_FULL_TRANSACTIONS`    | Cannot login to PayPal ManagerRun all transactions through APIsRun all transaction typesRun Payflow transactionsPassword will never expire automatically<br /> > **Note:** &#x2A;*Note:** PayPal recommends that you use `API_FULL_TRANSACTIONS` roles for API integrations that need to run all transaction types.                                                                                                                                                   |
| `API_LIMITED_TRANSACTIONS` | Cannot login to PayPal ManagerRun transactions through APIsRun only non-credit transaction typesRun only non-credit Payflow transactionsPassword will never expire automatically<br /> > **Note:** &#x2A;*Note:** For API integrations that need to run non-credit transactions only, PayPal recommends using the `API_LIMITED_TRANSACTIONS` role.                                                                                                                    |
| `FULL_TRANSACTIONS`        | View merchant account informationRun all transaction typesRun Payflow transactions<br /> > **Note:** &#x2A;*Note:** Users can do much of what an administrative user can with the following exceptions:Cannot maintain user information or update company contact information,Cannot change the fraud filters or fraud status,Cannot change the status of a transaction in review (meaning if the status is in review, they cannot accept or reject the transaction). |
| `LIMITED_TRANSACTIONS`     | View merchant account informationRun only non-credit transaction typesRun only non-credit Payflow transactions                                                                                                                                                                                                                                                                                                                                                        |
| `READ_ONLY`                | Modify only own user contact information/passwordCannot run Payflow transactions                                                                                                                                                                                                                                                                                                                                                                                      |

## Endpoints [#endpoints]

* Live: `https://payflowpro.paypal.com`
* Test-sandbox: `https://pilot-payflowpro.paypal.com`

> **Note:** **Note** Since Payflow is operating out of multiple data centers we highly suggest that all API calls are done using the host URLs above. Should you hard code the IP addresses to send transactions via the Payflow API, PayPal cannot be responsible should your transactions fail should a data center be offline due to any issues or any scheduled maintenances.

## Next [#next]

[Choose your integration path](/api/nvp-soap/payflow/payflow-pro/payflow-pro-integration-paths/).

## Additional information [#additional-information]

* Advanced features:
  * [Reporting](/api/nvp-soap/payflow/reports/)
  * [Recurring billing](/api/nvp-soap/payflow/recurring-billing/)
  * [Fraud protection](/api/nvp-soap/payflow/fraud-protection/)
