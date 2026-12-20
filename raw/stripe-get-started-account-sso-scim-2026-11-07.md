<!-- Source URL: https://docs.stripe.com/get-started/account/sso/scim -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Set up SCIM provisioning

Automatically provision and deprovision team members who are assigned access to Stripe from your identity provider (IdP).

By default, when you set up single sign-on (SSO) with SAML, users are provisioned just-in-time (JIT) the first time they sign in to Stripe from your IdP. With SCIM, you can automatically provision team members in Stripe even before they sign in, and deprovision them on demand when they should no longer have access to Stripe.

Stripe adheres to the SCIM 2.0 protocol and only supports the following capabilities:

### Users

- Provision a user to Stripe (`POST /scim/v2/Users`)
- Retrieve a user from Stripe (`GET /scim/v2/Users/<user_id>`)
- Update a user in Stripe (`PUT /scim/v2/Users/<user_id>` or `PATCH /scim/v2/Users/<user_id>`)
- List all users in Stripe (`GET /scim/v2/Users`)
- Deprovision a user from Stripe (`DELETE /scim/v2/Users/<user_id>`)

> #### Behavior specific to Stripe
> 
> - Stripe doesn’t support email updates. If you need to update the user’s email, you must re-provision the user with a new email.
> - We use the user’s email as a unique identifier for them.
> - Both user deactivation (`PATCH` to set `active` to `false`) and deletion (`DELETE`) result in deleting the user from the Stripe account.
> - Stripe handles the following user attributes: `id`, `userName`, `displayName`, `active`, `meta`. Stripe doesn’t handle other user attributes, so you don’t need to pass them in SCIM requests.

### Groups

- Provision a group to Stripe (`POST /scim/v2/Groups`)
- Retrieve a group from Stripe (`GET /scim/v2/Groups/<group_id>`)
- Update a group in Stripe (`PUT /scim/v2/Groups/<group_id>` or `PATCH /scim/v2/Groups/<group_id>`)
- List all groups in Stripe (`GET /scim/v2/Groups`)
- Deprovision a group from Stripe (`DELETE /scim/v2/Groups/<group_id>`)

> #### Behavior specific to Stripe
> 
> - We don’t support group name updates. If you need to rename a group, you must re-provision it with a new name.

## How it works 

When you enable SCIM provisioning, Stripe provisions users and groups based on requests to the Stripe SCIM endpoint, using the SCIM API key of your account or organization. Existing users continue to have access to Stripe.

SCIM handles provisioning for team members and groups. Roles are managed separately, either through SAML attribute statements your IdP passes at sign-in or in the Dashboard, according to your role-assignment configuration.

When your IdP or SCIM client provisions new team members to Stripe, they automatically display in your list of team members under **Settings** > **Team and security** > [Team](https://dashboard.stripe.com/settings/team). When your IdP or SCIM client deprovisions team members, we immediately revoke their access and remove them from your list of team members. Deprovisioned team members are automatically signed out of the Dashboard and can’t access Stripe. If your accounts belong to an organization, you must configure both SSO and SCIM provisioning from your organization. You can’t configure SSO or SCIM for individual accounts in an organization.

When you provision a user through SCIM, and you configure role assignment to apply through SAML, the user isn’t assigned any permissions until they sign in.

When you provision a group through SCIM, SAML role assignment is disabled. SCIM-based group sync synchronizes group membership of users to Stripe, and Stripe enables you to assign a role to a synced group in the Stripe Dashboard. All members of the group then inherit this role.

You can’t assign a user a role through both SCIM and SAML. If you assign a role to a group that you sync through SCIM, the SAML group assertion is ignored if it was received in the federating entity SAML.

> #### Hybrid configurations
> 
> If you assign a role through group membership synced with SCIM to a user who authenticates through SSO and already has roles assigned through the Dashboard, Stripe treats the roles as a union. You can’t assign a role to a user through both SAML and a SCIM-synced group. Use this guide to switch from SAML-based role assignment to group-based role assignment with SCIM. Contact support if you need to switch back to the older SAML-based role assignment.

## Before you begin

Before you can enable SCIM provisioning:

- You must have an [Administrator](https://docs.stripe.com/get-started/account/teams/roles.md) or a [Super Administrator](https://docs.stripe.com/get-started/account/teams/roles.md) role in the Stripe Dashboard.
- You must have [single sign-on (SSO)](https://docs.stripe.com/get-started/account/sso.md) configured.
- You can only enable SCIM provisioning in live mode accounts or organizations.

## Enable SCIM provisioning 

To enable SCIM provisioning in your account or organization:

1. From the Team and security settings page, go to [SCIM provisioning](https://dashboard.stripe.com/settings/security/scim-provisioning) and click **Enable**.
2. Copy your SCIM endpoint URL and SCIM API key to your IdP or SCIM client.

> #### Limitations
> 
> #### Rate limits
> 
> We use two types of rate limits:
> 
> - Rate limit by the number of group memberships modified per second, and per account or organization.
>   - Don’t modify more than 100 group memberships per second, per account or organization. We support bursts for up to 500 group membership modifications per second, but continuous traffic of 500 group membership modifications per second results in SCIM APIs returning a `429` status code.
> - Rate limit by number of API requests per second.
>   - Learn more about how the Stripe API uses [rate limits](https://docs.stripe.com/rate-limits.md) to restrict the number of API requests per second.
> 
> #### Scale limits
> 
> 250 groups can be synced per organization.

### Configure in Okta 

Stripe supports SCIM provisioning through Okta in two ways:

- Using an Okta Integration Network (OIN) application for Stripe (recommended if your organization manages apps through the App Integration Catalog).
- Using a Custom SAML 2.0 app integration.

#### Supported features

- **Create Users**: Provision new users in Stripe when they’re assigned in Okta.
- **Update User Attributes**: Sync user profile changes from Okta to Stripe.
- **Deactivate Users**: Delete users in Stripe when they’re unassigned in Okta.
- **Group Push**: Provision groups from Okta to Stripe so you can use [group-based role assignment in the Dashboard](https://docs.stripe.com/get-started/account/sso/group-role-assignments.md).

> #### Not supported
> 
> **Import New Users**, **Import Profile Updates**, and **Sync Password** features aren’t supported. Stripe expects user profile changes to always be synchronized from Okta to Stripe and not from Stripe to Okta.

Learn more about listed features in the [Okta Glossary](https://help.okta.com/okta_help.htm?type=oie&id=ext_glossary).

#### Configuration steps

#### Okta catalog app

##### Step 1: Configure provisioning

1. Open your Stripe application.
2. Click the **Provisioning** tab.
3. Click **Configure API Integration** and check **Enable API integration**.
4. For **API Token**, enter your SCIM API key.
5. Click **Test API Credentials** and make sure the test passes.
6. Click **Save**.
7. On the **Provisioning** tab, click **To App** in the left sidebar and enable the following:
   - **Create Users**
   - **Update User Attributes**
   - **Deactivate Users**
8. Click **Save**.

##### Step 2 (optional): Provision groups

To use [group-based role assignment in the Stripe Dashboard](https://docs.stripe.com/get-started/account/sso/group-role-assignments.md), provision groups in the Dashboard with **Group Push**:

1. Open your Stripe application.
2. Click the **Push Groups** tab.
3. Click **Push Groups** and select the groups you want to push from the dropdown.
   - Remember this [feature limitation](https://help.okta.com/en-us/content/topics/users-groups-profiles/app-assignments-group-push.htm) when determining the groups you want to push to Stripe through SCIM.
4. Click **Save**.

> #### App assignment and Group Push
> 
> Okta doesn’t support using the same group for app assignment and Group Push. You must use different groups for app assignment and Group Push. Otherwise you might see unexpected behavior in both Okta and in Stripe. Learn more about this limitation in the [Okta Group Push documentation](https://help.okta.com/en-us/content/topics/users-groups-profiles/app-assignments-group-push.htm).

#### Okta custom app

##### Step 1: Configure user provisioning

1. Open your Stripe application.
2. Click the **General** tab. Edit your **App Settings** and set **Provisioning** to **SCIM**.
3. Click the **Provisioning** tab. Under **Settings**, click **Integration** and **Edit**.
4. For **SCIM connector base URL**, enter `https://access.stripe.com/scim/v2`.
5. For **Unique identifier field for users**, add `email` as the value.
6. For **Supported provisioning actions**, select:
   - **Push New Users**
   - **Push Profile Updates**
7. For **Authentication Mode**, select `HTTP Header`.
8. For **Authorization**, enter your SCIM API key as the bearer token.
9. Click **Test Connector Configuration** and make sure the test passes.
10. Click **Save**.
11. Under the **Settings** > **To App** tab, click **Edit** and enable the following:
    - **Create Users**
    - **Update User Attributes**
    - **Deactivate Users**

##### Step 2 (optional): Configure group provisioning

To use [group-based role assignment in the Stripe Dashboard](https://docs.stripe.com/get-started/account/sso/group-role-assignments.md), enable **Group Push**:

1. Open your Stripe application.
2. Click the **Provisioning** tab. Under **Settings**, click **Integration** and **Edit**.
3. For **Supported provisioning actions**, in addition to already selected options, select:
   - **Push Groups**. Take note of this [feature limitation](https://help.okta.com/en-us/content/topics/users-groups-profiles/app-assignments-group-push.htm) when determining the groups you want to push to Stripe through SCIM.
4. Click **Test Connector Configuration** and make sure the test passes.
5. Click **Save**.

You can then provision groups from Okta to Stripe and assign roles to these groups in the Stripe Dashboard.

> #### App assignment and Group Push
> 
> Okta doesn’t support using the same group for app assignment and Group Push. You must use different groups for app assignment and Group Push. Otherwise you might see unexpected behavior in both Okta and in Stripe. Learn more about this limitation in the [Okta Group Push documentation](https://help.okta.com/en-us/content/topics/users-groups-profiles/app-assignments-group-push.htm).

### Configure in Entra ID 

If you’re configuring SCIM provisioning from Entra ID as your IdP:

1. Open your Stripe application under **Enterprise applications**.
2. Click **Provisioning** > **Connect your application**.
3. For **Tenant URL**, enter **https://access.stripe.com/scim/v2**.
4. For **Secret token**, enter your SCIM API key.
5. Click **Test connection** > **Create**.

> #### Provisioning delay
> 
> Entra ID has a fixed automatic provisioning interval of 40 minutes.

### Configure in PingOne 

If you’re provisioning users from PingOne Identity into Stripe using SCIM:

1. In the PingOne admin console, go to **Integrations** > **Provisioning**.
2. Click **New Connection**.
3. On the **Identity Store** line, click **Select**.
4. Select the **SCIM Outbound** tile, and click **Next**.
5. Enter a **Name** and **Description**, and click **Next**.
6. In the **Configure Authentication** section, enter the value for the following fields:
   - **SCIM Base URL**: **https://access.stripe.com/scim/v2**.
   - **Authentication Method**: Choose **OAuth 2 Bearer Token** and set the **Auth Type** to **Bearer**.
7. Click **Test connection** to verify that PingOne can establish a connection to the SCIM resource.

## Disable SCIM provisioning 

To disable SCIM provisioning:

1. From the Team and security settings page, go to [SCIM provisioning](https://dashboard.stripe.com/settings/security/scim-provisioning).
2. Click **Disable**. This automatically deletes your SCIM API key.

## Rotate a SCIM API key 

To rotate your SCIM API key:

1. From the **Developers** menu, go to [API keys](https://dashboard.stripe.com/apikeys).
   - If you’re managing an organization, go to [Organizations API keys](https://dashboard.stripe.com/org/api-keys/secret).
2. Next to your SCIM API key, click the overflow menu (⋯) and select **Rotate key**.

## Troubleshooting 

| Issue | Resolution |
| --- | --- |
| User attribute updates aren’t reflected in Stripe | Only `displayName` and `active` attributes can be updated. Other attributes are either not handled by Stripe or considered immutable. |
| User is deleted in Stripe even though they were deactivated in the identity provider | Stripe doesn’t differentiate between user deactivation and deletion with SCIM. Both operations result in deleting the user from the Stripe account. |
| User is marked as inactive in Stripe even though they’re active in the identity provider | **Inactive** status in the Dashboard indicates that the user hasn’t signed in for 90 days. This status isn’t related to the user deactivation operation with SCIM. |
| Group name updates aren’t reflected in Stripe | Stripe doesn’t support group name updates. To rename a group, you must re-provision it with a new name. |
| Roles aren’t synchronized to Stripe with SCIM | Stripe supports role assignments only in the Dashboard or SAML. You can’t synchronize roles with SCIM. However, you can synchronize groups with SCIM and then assign roles to these groups in the Dashboard. |
