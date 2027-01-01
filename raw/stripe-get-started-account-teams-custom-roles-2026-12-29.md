<!-- Source URL: https://docs.stripe.com/get-started/account/teams/custom-roles -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Custom roles

Give team members the access they need with custom roles.

Custom roles let you control what a team member can do in your Stripe account more precisely than [built-in roles](https://docs.stripe.com/get-started/account/teams/roles.md) allow. Choose the jobs and permissions each role includes, then assign it to team members the same way you assign a built-in role. Use custom roles to give each team member only the access their work requires.

## Request access  (Private preview)

Custom roles are in [private preview](https://docs.stripe.com/release-phases.md) and available to a limited number of users.

### Get early access to custom roles

Enter your email to request access to the custom roles private preview.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/get-started/account/teams/custom-roles" \
  -d '{"email": "EMAIL", "preview": "custom_roles_private_preview"}'
```

## How custom roles work

A role is a set of permissions, which are grouped into jobs.

| Term | Description |
| --- | --- |
| Permission | Access to one kind of data or action, such as read access to charges or write access to invoices. |
| Job | A group of permissions that covers a task a team member performs, such as processing refunds. Jobs are the unit you work with most when you configure a custom role. |
| Role | A named set of jobs and permissions that you assign to a team member. |

You can create a custom role from scratch or use a starting template. A template preselects jobs and permissions, which you can change before saving. Your starting template doesn’t limit which supported jobs and permissions you can add. For finer control, you can open a job and lower an individual permission from write access to read access.

A custom role is independent of its starting template. Changes to the template don’t automatically change your custom role.

## Use cases

Custom roles let you shape support access around how your team works. For example, you can create a role that:

- Looks up payments and manages customers but can’t issue refunds, by removing **Refund payments**.
- Leaves dispute handling to a dedicated team, by removing **Respond to disputes**.
- Covers lookups only, by keeping **View payments** and **View customers** and removing every other job.
- Excludes the ability to create and edit connected account data, by removing **Manage connected accounts**.

You can also use custom roles for tiered support. Assign the Support Specialist role to your tier 2 agents, and assign tier 1 agents a custom role that removes **Refund payments**, **Respond to disputes**, and **Manage subscriptions**. Tier 1 agents gather information, and tier 2 agents take the actions that need more authority.

Review the [available jobs](https://docs.stripe.com/get-started/account/teams/custom-roles.md#available-jobs) to see which tasks you can include in a custom role.

## Availability

Custom roles are available for accounts and organizations enrolled in the private preview. To create and manage custom roles, you need the Administrator, IAM Administrator, or Super Administrator role in the account or organization.

You can assign a custom role created in an organization to team members in that organization or any of its member accounts.

## Limitations

The private preview currently has the following limitations:

- You can customize only the [available jobs](https://docs.stripe.com/get-started/account/teams/custom-roles.md#available-jobs) and their supported permissions. This limit applies whether you start from scratch or use a starting template.
- You can create up to 50 custom roles in each account and up to 50 in each organization. These limits apply separately, so the total across an organization and its member accounts can exceed 50.
- You can assign an account-created custom role only within the account where you create it. You can assign an organization-created custom role within that organization and its member accounts.
- You can view and edit a custom role only in the account or organization where you create it.
- You can’t test a custom role in a sandbox before you use it in live mode.

## Available jobs 

You can include the following jobs in a custom role. Each job groups the permissions needed to perform a task.

| Job category | Job | Description |
| --- | --- | --- |
| Payments | View payments | View payment details, checkout sessions, and transaction history. |
| Payments | Accept payments | Create, capture, and cancel payments, payment links, and checkout sessions. |
| Payments | Refund payments | Issue full and partial refunds, and view related payment details. |
| Disputes and fraud | View disputes | View dispute details, submitted evidence, and chargeback history. |
| Disputes and fraud | Respond to disputes | Submit evidence, and accept, challenge, and close disputes. |
| Customers | View customers | View customer records, payment history, and saved payment methods. |
| Customers | Manage customers | Create, edit, and delete customer records, and update saved payment methods. |
| Billing | View subscriptions and invoices | View invoices, subscriptions, quotes, credit notes, and billing schedules. |
| Billing | Manage subscriptions | Create, edit, pause, resume, and cancel subscriptions and billing schedules. |
| Billing | Manage invoices and quotes | Create, edit, send, and finalize invoices, quotes, and credit notes. |
| Products and pricing | View products and prices | View product and price details, coupons, promotions, and shipping rates. |
| Products and pricing | Manage products and prices | Create and edit products, prices, coupons, promotions, and tax rates. |
| Connect | View connected accounts | View account details and settings, and access Connect resources allowed by other jobs. |
| Connect | Manage connected accounts | Update, reject, and deauthorize accounts, transfer ownership, and access Connect resources allowed by other jobs. |
| Terminal | Manage hardware orders | Place orders, process returns, and submit warranty claims for readers. |
| Developer Tools | View logs and events | View API request logs, event history, and webhook delivery attempts. |

## See also

- [Start a team](https://docs.stripe.com/get-started/account/teams.md)
- [Single sign-on](https://docs.stripe.com/get-started/account/sso.md)
- [SCIM provisioning](https://docs.stripe.com/get-started/account/sso/scim.md)
