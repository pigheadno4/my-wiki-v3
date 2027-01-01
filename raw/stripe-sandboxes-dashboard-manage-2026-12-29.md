<!-- Source URL: https://docs.stripe.com/sandboxes/dashboard/manage -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Manage sandboxes

Manage and organize your sandboxes in the Dashboard or Stripe CLI.

You can use sandboxes for many common development needs. For example, you can:

- Set up a sandbox development environment for [each member of your team](https://docs.stripe.com/sandboxes/dashboard/manage-access.md#manage-access).
- Establish a sandbox for a team within your organization.
- Create a sandbox specifically for testing a new Stripe feature or an API upgrade.
- Configure a sandbox that mirrors live mode, allowing you to test and stage changes to your integration before going live or deploying changes to production.

Use the [Stripe Dashboard](https://dashboard.stripe.com/) or [Stripe CLI](https://docs.stripe.com/sandboxes/dashboard/manage.md#manage-sandboxes-in-the-cli) to manage your sandboxes.

## Create a sandbox

If you have the [Sandbox Administrator, Administrator, Developer, or Sandbox User role](https://docs.stripe.com/get-started/account/teams/roles.md), you can create a new sandbox. Your account can have up to five sandboxes.

To create a sandbox:

1. Click the account picker > **Switch to sandbox** > **Create sandbox** in the Dashboard.
2. Enter a unique name that reflects the purpose of the sandbox (for example, “Staging”) in the **Name** field.
3. Leave **Copy live account to sandbox** enabled to create a sandbox that copies [settings and capabilities](https://docs.stripe.com/sandboxes/dashboard/sandbox-settings.md) from your existing account, or disable it to create a sandbox where nothing is copied. Stripe copies these settings by default.
4. To choose the sandbox’s default API version, click **Show options**, then select an **API version**. If you don’t choose a version, the sandbox inherits your live account’s default when copying settings, or uses the latest API version for a blank sandbox. Choosing a version doesn’t change your live account’s default.
5. Click **Create sandbox**.

Stripe automatically assigns the Super Administrator role to any user who creates a sandbox. This role allows them to carry out all operations within that particular sandbox.

## View a sandbox

If you have the Sandbox Administrator role, you can view all sandboxes. If you have a Developer role, you can only view the sandboxes you’ve created.

1. Click the account picker > **Switch to sandbox** > **Manage sandboxes** in the Dashboard.
2. Click **Open** to enter the sandbox.

The banner at the top of the Dashboard indicates that you’re in a sandbox. From here, you can go to any other part of the Dashboard.

## Update a sandbox

Any member of your team with the Sandbox Administrator role can update the name and details of any sandbox. Developers can only update the name and details of a sandbox that they’ve created.

1. Click the account picker > **Switch to sandbox** in the Dashboard, then select a sandbox.
2. Click **Settings** in the top right corner.
3. Update the name or additional details about your sandbox’s account (for example, the branding).

To change a sandbox’s default API version, see [sandbox API versions](https://docs.stripe.com/sandboxes/dashboard/sandbox-settings.md#change-api-version).

## Delete a sandbox

If you have the Administrator or Sandbox Administrator role, you can delete a sandbox. Otherwise, only the sandbox’s owner can delete it.

1. Click the account picker > **Switch to sandbox** > **Manage sandboxes** in the Dashboard.
2. Open the overflow menu (⋯) for the sandbox you want to delete, then select **Delete**. Confirm the deletion. You can’t undo this action.

> Deleting a sandbox deletes all the data associated with the sandbox and removes access for any other team members who had access to the sandbox.

## Manage sandboxes in the CLI

Use the Stripe CLI to create, list, and delete sandboxes under an existing live account. For example, you can create separate sandboxes for individual developers or integration tests. Existing sandbox limits and team permissions apply.

These commands manage account-owned sandboxes. To create a temporary sandbox without a Stripe account, see [create a claimable sandbox with the CLI](https://docs.stripe.com/cli/sandbox).

### Authenticate to your live account

[Install or update the Stripe CLI](https://docs.stripe.com/cli/install), then log in:

```sh
stripe login
```

In your browser, authorize the live account whose sandboxes you want to manage. You can also authorize existing sandboxes that you want the CLI to access.

Sandbox management commands require a CLI session with the live account selected. A sandbox API key isn’t sufficient.

If a sandbox or a different account is active, run `stripe switch` and select the intended account in live mode before running management commands.

### Create a sandbox 

Provide a name that identifies the sandbox’s purpose:

```sh
stripe sandboxes create "Local development"
```

By default, Stripe copies the live account’s configuration. See [sandbox settings](https://docs.stripe.com/sandboxes/dashboard/sandbox-settings.md) for details about the settings Stripe copies.

To create a blank sandbox instead, provide a two-letter country code:

```sh
stripe sandboxes create "Blank US sandbox" --create-blank --country US
```

The command displays the new sandbox’s account ID. In an interactive terminal, it also asks whether you want to authorize CLI access to the sandbox.

Sandbox creation and CLI authorization are separate. If you skip authorization or it fails, the sandbox still exists. Run `stripe login` to authorize it instead of creating another sandbox.

To create a sandbox without interactive prompts, provide a name and pass `--non-interactive`:

```sh
stripe sandboxes create "Integration testing" --non-interactive
```

This option skips prompts, including the follow-up authorization prompt. It doesn’t automatically authorize CLI access to the new sandbox.

### List authorized sandboxes

Select the parent live account, then run:

```sh
stripe sandboxes list
```

The output shows each sandbox’s name, account ID, and access setting. It includes only the sandboxes authorized for the current CLI session under the selected live account. As a result, the list might contain fewer sandboxes than the Dashboard.

An empty result doesn’t mean that the account has no sandboxes.

Run `stripe login` to authorize additional sandboxes. Use the Dashboard to see all sandboxes you can access.

### Delete a sandbox 

Use the sandbox account ID from `stripe sandboxes list`:

```sh
stripe sandboxes delete acct_REPLACE_WITH_SANDBOX_ID
```

The command asks for confirmation. You must have permission to administer the sandbox. Write access alone isn’t enough.

Deleting a sandbox permanently removes its data and other team members’ access. You can’t undo deletion, and it doesn’t delete your live account.

To run an explicitly approved deletion in a script, pass `--confirm`:

```sh
stripe sandboxes delete acct_REPLACE_WITH_SANDBOX_ID --confirm
```

Without `--confirm`, the command refuses to delete the sandbox in a non-interactive environment.

## Log in to a sandbox in the CLI

You can log in to a sandbox in your CLI by running the following command:

#### curl

```bash
  stripe login
```

Next, click **Enter** to open a browser and select the sandbox you want to log in to. Then, click **Allow access**.
