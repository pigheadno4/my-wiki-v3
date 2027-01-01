<!-- Source URL: https://docs.stripe.com/get-started/account/teams/roles -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# User roles

Give team members controlled access to your Stripe account.

> If you assign a user multiple roles, they’re assigned all the permissions of each individual role. Be cautious of conflicts and unintended authority.

## Admin roles

### Administrator

This role is for anyone who needs similar access as the account owner—they can see and manage almost everything.

They can't delete the default bank account, or change the account owner.

SSO Role ID: admin

Some of what this role can do:

- Create, view, refund payments
- Issue credit notes on invoices
- Create, view, edit, and delete products
- Create, view, edit, and delete customers
- Create, view, edit, and reject connected accounts
- Receive email notifications for connected account rejections and risk requirements that are upcoming, due, or past due
- View balance
- Transfer balances to connected accounts and reverse transfers
- Payout balance to external bank account
- Invite, edit, and remove team members
- Manage MCP and CLI access
- Create, view, edit, and delete API keys
- Add and edit bank account details
- Add and edit bank account details of connected accounts
- Edit payout schedule
- Edit account details (address and contact)
- Configure all product settings (for example, payment methods, Radar settings, or Connect settings)
- Connect account to Connect platforms
- Bulk exports of payments, customers, products, and connected accounts
- View support message history
- Manage support requests
- Change the default payout currency
- View your account in the mobile app
- View security history audit logs
- Convert currencies using instant currency conversion

Some of what this role can't do:

- Delete the default bank account
- Change the account owner (only the owner can transfer ownership)

### IAM Administrator

This role is for people who need to invite team members and assign roles. They can also remove any user, including Administrators and Super Administrators.

They can't do anything beyond access management. They also can't assign a user to the Administrator or Super Administrator role.

SSO Role ID: iam_admin

Some of what this role can do:

- Invite, edit, and remove team members
- Create and manage user groups
- Manage MCP and CLI access
- View security history
- View security history audit logs

Some of what this role can't do:

- View and resolve disputes
- Create, view, refund payments
- Create, view, edit, and delete products
- Create, view, edit, and delete customers
- Create, view, edit, and reject connected accounts
- Edit connected account capabilities
- Edit connected account payout schedules
- View Radar rules and settings
- View balance
- View transfers
- Transfer balances to connected accounts and reverse transfers
- Payout balance to external bank account
- Create, view, and download financial reports
- Bulk exports of payments, customers, products, and connected accounts
- Create, view, edit, and delete API keys
- Add and edit bank account details
- Edit payout schedule
- Edit account details (address and contact)
- Change the account owner
- Configure all product settings (for example, payment methods, Radar settings, or Connect settings)
- Connect account to Connect platforms
- View events and logs
- View payouts
- View your account in the mobile app
- Assign the Super Administrator role to other users

### Super Administrator

This role is assigned to the creator of a business account and should only be assigned to users who are allowed to perform all privileged actions. Only a Super Administrator can assign the Super Administrator role to other team members.

Change the account owner (only the owner can transfer ownership).

SSO Role ID: super_admin

Some of what this role can do:

- Create, view, refund payments
- Issue credit notes on invoices
- Create, view, edit, and delete products
- Create, view, edit, and delete customers
- Create, view, edit, and reject connected accounts
- Receive email notifications for connected account rejections and risk requirements that are upcoming, due, or past due
- View balance
- Transfer balances to connected accounts and reverse transfers
- Payout balance to external bank account
- Invite, edit, and remove team members
- Manage MCP and CLI access
- Create, view, edit, and delete API keys
- Add and edit bank account details
- Add and edit bank account details of connected accounts
- Edit payout schedule
- Edit account details (address and contact)
- Configure all product settings (for example, payment methods, Radar settings, or Connect settings)
- Connect account to Connect platforms
- Bulk exports of payments, customers, products, and connected accounts
- View support message history
- Manage support requests
- Change the default payout currency
- View your account in the mobile app
- View security history audit logs
- Convert currencies using instant currency conversion
- Assign the Super Administrator role to other users
- Create, view, modify, and delete sandboxes
- Add accounts to an organization (the user must be a Super Administrator in the accounts and the organization)

Some of what this role can't do:

- Delete the default bank account
- Change the account owner (only the owner can transfer ownership)

Important: These roles can invite users to your account. If an attacker compromises a user with one, they can invite additional users under their control.

### Account owner

An Account Owner is a special type of Administrator that can perform all actions, including closing the account. There can only be one Owner for an account. To change the Account Owner, please refer to this guide.

## Connect roles

These roles are only available if you use Connect

### Connect Onboarding Analyst

This role is for people who need to create connected accounts and edit their identity information.

They can't do anything on the platform account except view and edit connected accounts.

SSO Role ID: connect_onboarding_analyst

Some of what this role can do:

- Create, view, and edit connected accounts
- Edit connected account capabilities
- Add person to a connected account
- Bulk exports of connected accounts

Some of what this role can't do:

- View and resolve disputes (on the platform or connected accounts)
- Create, view, refund payments (on the platform or connected accounts)
- Create, view, edit, and delete products (on the platform or connected accounts)
- Create, view, edit, and delete customers (on the platform or connected accounts)
- Reject connected accounts
- Edit connected account payout schedules
- View transfers
- Transfer balances to connected accounts and reverse transfers
- Payout balance to external bank account
- Edit payout schedule
- Add and edit bank account details
- Create, view, edit, and delete API keys
- View events and logs
- Invite, edit, and remove team members
- Edit account details (address and contact)
- Change the account owner
- View Radar rules and settings
- Configure any product settings (for example, payment methods, Radar settings, or Connect settings)
- Connect account to Connect platforms
- Create, view, and download financial reports
- Bulk exports of payments, customers, and products
- View payouts
- View your account in the mobile app

### Transfer Analyst

Your account must require two-step authentication in order to allow non-Administrators with this role to transfer funds.

This role is for people who need to transfer funds to connected accounts, send payouts to bank accounts or debit cards already attached to the platform account, and view the platform’s balance and historical payouts. They can also view disputes and charges.

They can't resolve disputes, refund or create payments, add or edit bank accounts, change the payout schedule, or create new connected accounts.

SSO Role ID: transfer_analyst

Some of what this role can do:

- Transfer balances to connected accounts and reverse transfers
- Payout balance to external bank account
- View transfers
- View connected accounts
- View balance
- View payouts
- View disputes
- View payments

Some of what this role can't do:

- Resolve disputes
- Create or refund payments
- Create, view, edit, and delete products
- Create, view, edit, and delete customers
- Create, edit, and reject connected accounts
- Edit connected account capabilities
- Edit connected account payout schedules
- Edit payout schedule
- Add and edit bank account details
- Create, view, edit, and delete API keys
- View events and logs
- Invite, edit, and remove team members
- Edit account details (address and contact)
- Change the account owner
- View Radar rules and settings
- Configure any product settings (for example, payment methods, Radar settings, or Connect settings)
- Connect account to Connect platforms
- Create, view, and download financial reports
- Bulk exports of payments, customers, products, and connected accounts
- View your account in the mobile app

### Connect Risk Analyst

This role is for people who need to manage risk on connected accounts and take actions like pausing payments and payouts.

They can't do anything on the platform account except view and edit connected accounts and their capabilities.

SSO Role ID: connect_risk_analyst

Some of what this role can do:

- Create, view, and edit connected accounts
- Receive email notifications for connected account rejections and risk requirements that are upcoming, due, or past due
- Reject connected accounts
- View payments made on connected accounts
- Edit connected account payout schedules
- Pause a connected account's payments
- Pause a connected account's payouts
- View customers on connected accounts
- View products on connected accounts
- Create, view, and edit identity verifications for connected accounts.
- View events and logs
- View and write Radar rules
- Configure Radar product settings

Some of what this role can't do:

- Create, view, edit, and delete products (on the platform)
- Create, view, edit, and delete customers (on the platform)
- Transfer balances to connected accounts and reverse transfers
- Payout balance to external bank account
- Edit payout schedule
- Add and edit bank account details
- Create, view, edit, and delete API keys
- Invite, edit, and remove team members
- Edit account details (address and contact)
- Change the account owner
- Configure any product settings other than Radar (for example, payment methods or Connect settings)
- Connect account to Connect platforms
- Create, view, and download financial reports
- Bulk exports of payments, customers, products, and connected accounts
- View payouts
- View your account in the mobile app

### Connect Pricing Analyst

This role is for people who need to manage platform pricing and use Platform growth studio. They can view supporting payment, connected account, and financial information.

They can't administer accounts or move money.

SSO Role ID: connect_pricing_analyst

Some of what this role can do:

- Create, view, edit, and delete platform pricing configurations
- Manage pricing schemes, pricing groups, and connected-account pricing overrides
- View opportunities and create, view, edit, and delete campaigns in Platform growth studio
- Create and edit templates for platform payment settings
- View connected accounts and their account status
- View payments and payouts on the platform and connected accounts
- View platform transfers, application fees, and application-fee discounts
- View financial reports and charts, and export data available to the role

Some of what this role can't do:

- Create or refund payments
- Transfer funds or initiate payouts
- Create or edit connected accounts' identity information or submit accounts for onboarding
- Manage connected-account team members or edit person and recipient information
- Edit general payment settings, Link settings, or templates for other products
- Modify financial statements or configure reports
- Invite, edit, and remove team members
- Create, edit, or delete API keys
- Change the account owner
- View your account in the mobile app

## Developer roles

### Developer

This role is for developers who need to set up a Stripe integration. This role can create secret keys, which grant access to almost all API resources.

They can't invite team members or change the account owner.

SSO Role ID: developer

Some of what this role can do:

- Create, view, edit, and delete API keys
- Install and manage Stripe Apps
- View events and logs
- View and resolve disputes
- Create, view, refund payments
- Issue credit notes on invoices
- Create, view, edit, and delete products
- Create, view, edit, and delete customers
- Create, view, edit, and reject connected accounts
- Edit connected account capabilities
- Edit connected account payout schedules
- Add and edit bank account details of connected accounts
- View balance
- View transfers
- Payout balance to external bank account
- Edit account details (address and contact)
- View and edit almost all product settings (for example, payment methods, Radar settings, or Connect settings) except Climate
- Connect account to Connect platforms
- Create, view, and download financial reports
- Bulk exports of payments, customers, products, and connected accounts
- View payouts
- View your account in the mobile app
- View security history audit logs
- Convert currencies using instant currency conversion

Some of what this role can't do:

- Transfer balances to connected accounts and reverse transfers
- Edit payout schedule
- Add and edit bank account details
- Invite, edit, and remove team members
- Change the account owner
- Edit Climate settings

## Sandboxes roles

### Sandbox Admin

This role is for people who need to create and manage sandboxes for testing purposes and need Administrator level privileges in all sandboxes.

They can't view or make changes to anything in your live account.

SSO Role ID: sandbox_admin

Some of what this role can do:

- Create, view, modify, and delete sandboxes
- Invite, edit, and remove team members
- Create, view, and refund payments in sandboxes

Some of what this role can't do:

- Create, view, or refund live payments
- Create, edit, and delete live products
- Create, edit, and delete live customers
- View live balance
- Create, view, edit, and delete live API keys

### Sandbox User

This role is for people who only need to create and manage sandboxes for testing purposes.

They can't view or make changes to anything in your live account.

SSO Role ID: sandbox_user

Some of what this role can do:

- Create sandboxes
- View, modify, and delete sandboxes they have created
- Invite, edit, and remove team members from sandboxes they have created
- Create, view, and refund payments in sandboxes they have created

Some of what this role can't do:

- Create, view, or refund live payments
- Create, edit, and delete live products
- Create, edit, and delete live customers
- View live balance
- Create, view, edit, and delete live API keys
- View your account in the mobile app
- Access sandboxes with All team members or Developer access

## Identity roles

These roles are only available if you use Identity

### Identity Analyst

This role is for Identity users who need to create, review, cancel, or redact verifications.

This role can’t edit verifications for connected accounts.

SSO Role ID: identity_analyst

Some of what this role can do:

- Create, view, and edit identity verifications.
- Manually review, cancel, and redact identity verifications.
- View events and logs

Some of what this role can't do:

- Create, view, and edit identity verifications for connected accounts.

### Identity View Only

This role is for Identity users who need to view verification data.

This role can’t create, review, cancel, or redact verifications.

SSO Role ID: identity_view_only

Some of what this role can do:

- View non-sensitive identity verification data, including name, address, email, and phone number.
- View sensitive identity verification data, such as date of birth, ID number, and document and selfie images.
- View events and logs

Some of what this role can't do:

- Create and edit identity verifications.
- Manually review, cancel, and redact identity verifications.
- Create, view, and edit identity verifications for connected accounts.

## Payment roles

### Analyst

This role is for people who need to pay out money, refund payments, and export data.

They can't edit payout schedules or account settings.

SSO Role ID: analyst

Some of what this role can do:

- View and resolve disputes
- Create, view, refund payments
- Issue credit notes on invoices
- Create, view, edit, and delete products
- Create, view, edit, and delete customers
- View connected accounts
- View balance
- View transfers
- Payout balance to external bank account
- View Radar rules and settings
- View events and logs
- Create, view, and download financial reports
- Bulk exports of payments, customers, products, and connected accounts
- View payouts
- Edit account details (address and contact)
- Create, view, and edit identity verifications.
- Manually review, cancel, and redact identity verifications.
- View your account in the mobile app

Some of what this role can't do:

- Edit connected account payout schedules
- Edit payout schedule
- Add and edit bank account details
- Create, view, edit, and delete API keys
- Invite, edit, and remove team members
- Change the account owner
- Connect account to Connect platforms
- Create, view, and edit identity verifications for connected accounts.

### Dispute Analyst

This role is for people who need to view, submit evidence for, and accept disputes.

They can't do anything that's not related to disputes.

SSO Role ID: dispute_analyst

Some of what this role can do:

- View and resolve disputes
- View payments
- View products
- View customers
- View invoices and subscriptions

Some of what this role can't do:

- Create or refund payments
- Create, edit, and delete products
- Create, edit, and delete customers
- Create, view, edit, and reject connected accounts
- Edit connected account capabilities
- Edit connected account payout schedules
- View balance
- View transfers
- Transfer balances to connected accounts and reverse transfers
- Payout balance to external bank account
- Edit payout schedule
- Add and edit bank account details
- Create, view, edit, and delete API keys
- View events and logs
- Invite, edit, and remove team members
- Edit account details (address and contact)
- Change the account owner
- View Radar rules and settings
- Configure any product settings (for example, payment methods, Radar settings, or Connect settings)
- Connect account to Connect platforms
- Create, view, and download financial reports
- Bulk exports of payments, customers, products, and connected accounts
- View payouts
- View your account in the mobile app

### Refund Analyst

This role is for people who need to refund payments and issue credit notes on invoices.

They can’t create payments, view balance, or view connected accounts.

SSO Role ID: refund_analyst

Some of what this role can do:

- View and refund payments
- View products
- View customers
- View disputes
- View invoices and subscriptions
- Issue credit notes on invoices
- View Radar rules and settings

Some of what this role can't do:

- Create payments
- Resolve disputes
- Create, edit, and delete products
- Create, edit, and delete customers
- Create, view, edit, and reject connected accounts
- Edit connected account capabilities
- Edit connected account payout schedules
- View balance
- View transfers
- Transfer balances to connected accounts and reverse transfers
- Payout balance to external bank account
- Edit payout schedule
- Add and edit bank account details
- Create, view, edit, and delete API keys
- View events and logs
- Invite, edit, and remove team members
- Edit account details (address and contact)
- Change the account owner
- Configure any product settings (for example, payment methods, Radar settings, or Connect settings)
- Connect account to Connect platforms
- Create, view, and download financial reports
- Bulk exports of payments, customers, products, and connected accounts
- View payouts
- View your account in the mobile app

## Support roles

### Data Migration Specialist

This role is for people who need to perform data migrations (copy, import, export) for their account.

They can't create connected accounts, transfer funds, payout money, or edit any account and product settings.

SSO Role ID: data_migration_specialist

Some of what this role can do:

- View connected accounts
- View, create, and edit customers
- Send and receive data copies
- Request data exports
- View security history audit logs

Some of what this role can't do:

- Create, view, or refund live payments
- Issue credit notes on invoices
- Edit connected account capabilities
- Create connected accounts
- Transfer balances to connected accounts and reverse transfers
- Add and edit bank account details
- Create, view, edit, and delete API keys
- Invite, edit, and remove team members
- Edit account details (address and contact)
- Change the account owner
- Configure any product settings (for example, payment methods, Radar settings, or Connect settings)

### Support Associate

This role is for people who need to refund payments and resolve disputes, but should not have the ability to edit products. It has administration permissions for connected accounts, where it can edit the payout schedule, update the legal entity, update the bank account, and more.

They can't create connected accounts, transfer funds, payout money, or edit any account or product settings.

SSO Role ID: support_associate

Some of what this role can do:

- View and resolve disputes
- Create, view, refund payments
- Issue credit notes on invoices
- View products
- Create, view, edit, and delete customers
- View, edit, and reject connected accounts
- Edit connected account capabilities
- Edit connected account payout schedules
- Add and edit bank account details of connected accounts
- View Radar rules and settings
- Add payment fingerprint to Radar allow lists
- View events and logs
- Bulk exports of payments, customers, products, and connected accounts

Some of what this role can't do:

- Create connected accounts
- Transfer balances to connected accounts and reverse transfers
- Payout balance to external bank account
- Edit payout schedule
- Create, view, edit, and delete API keys
- Invite, edit, and remove team members
- Edit account details (address and contact)
- Change the account owner
- Configure any product settings (for example, payment methods, Radar settings, or Connect settings)
- Create, edit, and delete products
- Connect account to Connect platforms
- Create, view, and download financial reports
- View your account in the mobile app

### Support Communications

This role is for people who need to authenticate email support cases, use Support Center to view and respond to support cases, or share files securely with Stripe.

They can’t access financial information, transfer funds, access or edit connected accounts, or edit any account and product settings.

SSO Role ID: support_communications

Some of what this role can do:

- View support message history
- Manage support requests

Some of what this role can't do:

- Edit account details (address and contact)
- Add and edit bank account details
- Configure any product settings (for example, payment methods, Radar settings, or Connect settings)
- Create, view, edit, and delete API keys
- Create, view, refund payments
- View payouts
- View and resolve disputes
- Create, view, edit, and delete products
- Create, view, edit, and delete customers
- Create, view, edit, and reject connected accounts
- View events and logs
- View your account in the mobile app
- Anything outside the scope of managing support requests

### Support Specialist

This role is for people who need to refund payments, resolve disputes, and may need to update products. It has administration permissions for connected accounts, where it can edit the payout schedule, update the legal entity, and more. This role can add, edit, and delete products.

They can't create connected accounts, transfer funds, payout money, or edit any account settings.

SSO Role ID: support_specialist

Some of what this role can do:

- View and resolve disputes
- Create, view, refund payments
- Issue credit notes on invoices
- Create, view, edit, and delete products
- Create, view, edit, and delete customers
- View, edit, and reject connected accounts
- Edit connected account capabilities
- Edit connected account payout schedules
- Add and edit bank account details of connected accounts
- View Radar rules and settings
- Add payment fingerprint to Radar allow lists
- View events and logs
- Bulk exports of connected accounts
- Perform self-service returns for hardware orders
- Bulk exports of payments, customers, and products

Some of what this role can't do:

- Create connected accounts
- Transfer balances to connected accounts and reverse transfers
- Payout balance to external bank account
- Edit payout schedule
- Add and edit bank account details
- Create, view, edit, and delete API keys
- Invite, edit, and remove team members
- Edit account details (address and contact)
- Change the account owner
- Configure any product settings (for example, payment methods, Radar settings, or Connect settings)
- Connect account to Connect platforms
- Create, view, and download financial reports
- View your account in the mobile app

### Terminal Specialist

This role is for people who need to manage their Terminal fleet. They can register readers, manage locations, place hardware orders, and deploy software to Terminal devices.

They can't view or manage payments, products, or customers. They also can't configure payment methods or other product settings.

SSO Role ID: terminal_specialist

Some of what this role can do:

- Manage Terminal locations, zones, and configurations
- Register and manage Terminal readers
- Place hardware orders and return hardware
- Manage Terminal software and deployments

Some of what this role can't do:

- Create, view, refund payments
- Create, view, edit, and delete products
- Create, view, edit, and delete customers
- Configure any product settings (for example, payment methods, Radar settings, or Connect settings)
- Create, view, edit, and delete API keys
- Invite, edit, and remove team members

## Tax form roles

These roles are only available if you use 1099s

### Tax Analyst

This role is for people who need to configure tax form settings, file tax forms for connected accounts, and export data.

They can't create connected accounts, transfer funds, payout money, or edit account and non-Tax product settings.

SSO Role ID: tax_analyst

Some of what this role can do:

- Configure tax and tax form settings
- View, modify, and file tax forms for connected accounts
- Full access to the tax forms view
- View disputes
- View payments
- View products
- View customers
- View connected accounts
- View balance
- View transfers
- View Radar rules and settings
- View events and logs
- Create, view, and download financial reports
- Bulk exports of payments, customers, and products
- View payouts
- View your account in the mobile app

Some of what this role can't do:

- Resolve disputes
- Create or refund payments
- Create, edit, and delete products
- Create, edit, and delete customers
- Create, edit, and reject connected accounts
- Transfer balances to connected accounts and reverse transfers
- Payout balance to external bank account
- Edit payout schedule
- Add and edit bank account details
- Create, view, edit, and delete API keys
- Invite, edit, and remove team members
- Edit account details (address and contact)
- Bulk exports of connected accounts
- Change the account owner
- Edit any non-Tax product settings (for example, payment methods, Radar settings, or Connect settings)
- Connect account to Connect platforms

## View only roles

### View Only

This role is for people who need to view payments, balance, and connected accounts, but can’t edit any of them. This role can also export data and download reports.

They can't create connected accounts, transfer funds, payout money, or edit any account and product settings.

SSO Role ID: view_only

Some of what this role can do:

- View disputes
- View payments
- View products
- View customers
- View connected accounts
- View balance
- View transfers
- View Radar rules and settings
- View events and logs
- View non-sensitive identity verification data, including name, address, email, and phone number.
- Create, view, and download financial reports
- Bulk exports of payments, customers, and products
- View payouts
- View your account in the mobile app
- View security history audit logs

Some of what this role can't do:

- View sensitive identity verification data, such as date of birth, ID number, and document and selfie images.
- Resolve disputes
- Create or refund payments
- Create, edit, and delete products
- Create, edit, and delete customers
- Create, edit, and reject connected accounts
- Transfer balances to connected accounts and reverse transfers
- Payout balance to external bank account
- Edit payout schedule
- Add and edit bank account details
- Create, view, edit, and delete API keys
- Invite, edit, and remove team members
- Edit account details (address and contact)
- Bulk exports of connected accounts
- Change the account owner
- Configure any product settings (for example, payment methods, Radar settings, or Connect settings)
- Connect account to Connect platforms

## Terminal roles

### Terminal Operator

This role is for people who use the Stripe Terminal mobile app to accept in-person payments.

This role cannot issue refunds.

SSO Role ID: terminal_operator

Some of what this role can do:

- Select an account and location in the Terminal mobile app
- Accept in-person payments via the Terminal mobile app
- View payments taken via the Terminal mobile app

Some of what this role can't do:

- Issue refunds
- Edit or see anything in the Stripe Dashboard

## Other roles

### Accountant

This role is for accountants who need to access Stripe Revenue Recognition and its features for monthly bookkeeping. The accountants can set up a custom chart of accounts, create accounting rules and modify revenue amortisation settings. They can also view payments, balance, invoices, customers, and connected accounts, etc., but can’t edit any of them.

They can't create connected accounts, transfer funds, payout money, choose pricing plans, or edit any account and other product settings including signing-up or canceling Stripe Revenue Recognition.

SSO Role ID: accountant

Some of what this role can do:

- Create, view, download accounting reports and statements
- Import external information into Stripe Revenue Recognition
- Create, view, modify accounting rules or chart of accounts
- View and modify Revenue Recognition settings such as amortization schedule and reopening accounting periods
- Signing-up for Stripe Revenue Recognition product betas
- Create, view, and download financial reports
- View disputes
- View payments
- View products
- View customers
- View connected accounts
- View balance
- View transfers
- View payouts
- View security history audit logs

Some of what this role can't do:

- Initiate or cancel Stripe Revenue Recognition membership
- Choose or modify pricing plan
- Invite, edit, and remove team members
- Resolve disputes
- Create or refund payments
- Create, edit, and delete products
- Create, edit, and delete customers
- Create, edit, and reject connected accounts
- Transfer balances to connected accounts and reverse transfers
- Payout balance to external bank account
- Edit payout schedule
- Add and edit bank account details
- Create, view, edit, and delete API keys
- Change the account owner
- Configure any other product settings (for example, payment methods, Radar settings, or Connect settings)

### Top-up Specialist

This role gives access to the Top-ups feature, including creating, viewing, and updating top-ups, as well as viewing balance and payouts. Accountants or Financial employees may find this useful.

They can't access any other Stripe features.

SSO Role ID: topup_specialist

Some of what this role can do:

- Load and view Top-ups
- Create new Top-ups
- Update existing Top-ups
- View payouts
- View balance

Some of what this role can't do:

- Anything outside the scope of the Top-ups feature

### Financial Connections Specialist

This role gives access to Financial Connections operations, including viewing and editing Financial Connections settings, registration and objects, with limited customer read access.

They can't access any other Stripe features.

SSO Role ID: financial_connections_specialist

Some of what this role can do:

- Apply to activate the Financial Connections product and edit that application
- Edit the Financial Connections settings
- View Financial Connections accounts
- Disconnect Financial Connections accounts
- View Financial Connections sessions

Some of what this role can't do:

- Anything not related to the Financial Connections product

### Data Engineer

This role is for Stripe Data Pipeline users who need to setup and manage data pipelines.

They will not have access to other parts of the Dashboard other than Stripe Data Pipeline.

SSO Role ID: data_engineer

Some of what this role can do:

- Create data pipelines
- View data pipelines
- Edit data pipelines
- Offboard data pipelines
- View pricing and update plans

Some of what this role can't do:

- Anything not related to the Stripe Data Pipeline product
