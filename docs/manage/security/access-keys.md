---
id: access-keys
title: Access Keys
description: Create and manage Sumo Logic access keys used to register new collectors, authenticate API requests, and authorize scripts and automation workflows.
---
import useBaseUrl from '@docusaurus/useBaseUrl';
import Iframe from 'react-iframe';

In Sumo Logic, you'll need an access key to:

* **Register new collectors**. When you install a collector, you must supply an access key. You'll also need the **Manage Collectors** role capability. You can use a different access key for each collector, or use the same access key for multiple collectors. The only time a collector uses the access key is at installation, so if a key is deleted after a collector has been set up, the collector is not affected.
* **Use Sumo Logic APIs**. Authenticate API requests with an access ID and access key. See [Authentication](/docs/api/about-apis/getting-started#authentication).
* **Run scripts or automation**. Authenticate automated workflows, scripts, and third-party integrations.

:::training Micro Lesson
Watch this micro lesson to learn about access keys.

<Iframe url="https://fast.wistia.net/embed/iframe/5334f8q4os?web_component=true&seo=true&videoFoam=false"
  width="854px"
  height="480px"
  title="Managing Access Keys (Conceptual)"
  id="wistiaVideo"
  className="video-container"
  display="initial"
  position="relative"
  allow="autoplay; fullscreen"
  allowfullscreen
/>
:::

## Prerequisites

:::info Required permissions
- To create personal access keys, you need the [**Create Access Keys** role capability](/docs/manage/users-roles/roles/role-capabilities#security).
- To create access keys for service accounts, you need to be an administrator.
- To manage access keys created by other users in your organization, you need the [**Manage Access Keys** capability](/docs/manage/users-roles/roles/role-capabilities#security).
:::

<span id="personal-and-service-account-keys" className="anchor" />

## Create an access key

There are two types of access keys: personal access keys and service account access keys. Both authenticate API requests in the same way, but they differ in who owns them and where their permissions come from.

| | Personal access key | Service account access key |
|:--|:--|:--|
| Best for | Your own testing and one-off scripts | Automation, integrations, and infrastructure as code |
| Belongs to | A user | A [service account](/docs/manage/security/service-accounts) |
| Who can create it | Users with the [**Create Access Keys** role capability](/docs/manage/users-roles/roles/role-capabilities/#security) | Administrators |
| Permissions come from | The user's [roles](/docs/manage/users-roles/roles/) | The service account's roles |
| If the creator's account is deactivated or deleted | Do not rely on the key | The key keeps working |

You can limit either type of key to fewer permissions with [scopes](#access-key-scopes).

:::training Micro Lesson
Watch this micro lesson to learn how to create access keys.

<Iframe url="https://fast.wistia.net/embed/iframe/01escgcbfa?web_component=true&seo=true&videoFoam=false"
  width="854px"
  height="480px"
  title="Micro Lesson: Managing Access Keys (How To)"
  id="wistiaVideo"
  className="video-container"
  display="initial"
  position="relative"
  allow="autoplay; fullscreen"
  allowfullscreen
/>
:::

<span id="from-the-personal-access-keys-tab" className="anchor" />

### Create a personal access key

:::tip
If you are an administrator who needs to create an access key for system use (such as for API scripts, third party integrations, or infrastructure as code), we recommend you create the access key on a [service account](#create-a-service-account-access-key).
:::

1. [**New UI**](/docs/get-started/sumo-logic-ui). In the top menu, select the person silhouette icon <img src={useBaseUrl('img/get-started/acct-pref.png')} alt="Account Preferences" width="25"/> and then select **Personal Access Keys**.<br/><img src={useBaseUrl('/img/security/personal-access-keys-nav.png')} alt="User menu with Personal Access Keys selected." style={{border: '1px solid gray'}} width="800"/><br/>You can also use the search bar at the top of the screen and enter **Personal Access Keys**.<br/><img src={useBaseUrl('/img/security/access-key-nav.png')} alt="Search bar results listing the Access Keys page under Account Security Settings and the Personal Access Keys page under Profile." style={{border: '1px solid gray'}} width="800"/><br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select your username and then **Preferences > Personal Access Keys**.
1. On the **Personal Access Keys** tab, click **+ Add Access Key**.<br/><img src={useBaseUrl('/img/security/access-key-preferences-page.png')} alt="Personal Access Keys tab" style={{border: '1px solid gray'}} width="800"/>
1. <span id="configure-access-key-settings" className="anchor" />When the **Add New Access Key** window opens, enter the following:
   1. **Name**. Assign a title to your access key.
   1. **Allowed CORS Domains (optional)**. Create an allowlist of domains from which the access key can be used to access Sumo Logic APIs. For more information, see [CORS support](#cors-support).
      :::note
      Enter the domains in the [Origin format](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Origin) described in Mozilla help. The URL pattern must include the HTTPS protocol and a domain name. A port is optional.
      :::
   1. <span id="access-key-scopes" className="anchor" />**Scopes**. Keep all permissions, or restrict the key to the ones you select:
       * **Default**. Grants the access key all permissions assigned to your roles.<br/><img src={useBaseUrl('/img/security/access-key-scopes.png')} alt="Access key scopes" style={{border: '1px solid gray'}} width="500"/>
       * **Custom**. Restricts the key to the **View** and **Manage** permissions you select from the available categories.<br/><img src={useBaseUrl('/img/security/custom-scopes-detail.png')} alt="Custom scopes detail" style={{border: '1px solid gray'}} width="500"/>
      :::info Required permissions
      The user who will be utilizing the access key needs to have all the same [role capabilities](/docs/manage/users-roles/roles/role-capabilities) as the scopes on the access key. Otherwise, once the user views the access key details, the scopes will be displayed in red in the UI, with a message that the user does not have rights for those scopes.
      :::
   1. Click **Save** to generate the key.
1. Copy the generated access ID and access key, store them in a secure location, and then click **Done**.
   :::warning
   You cannot view the access ID and access key again after you click **Done**. Do not share them. Unused keys are automatically deactivated, as set by the [access keys deactivation policy](#access-keys-deactivation-policy).
   :::

If you're an org administrator, you can also create your own personal access key from the org-wide [Access Keys tab](#manage-access-keys-across-your-organization).

<span id="from-a-service-account" className="anchor" />

### Create a service account access key

Administrators can create access keys on a service account for use in scripts or automation. For more information, see [Service Accounts](/docs/manage/security/service-accounts).

:::info Required permissions
The **Service accounts** tab is visible only to Administrators.
:::

1. [**New UI**](/docs/get-started/sumo-logic-ui). In the main Sumo Logic menu select **Administration**, and then under **Account Security Settings** select **Service Accounts**. You can also use the search bar at the top of the screen and enter **Service Accounts**.<br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select **Administration > Security > Service Accounts**.
1. Select a service account.
1. Click **Add Access Key** and [configure the access key settings](#configure-access-key-settings).

<span id="edit-deactivateactivate-rotate-or-delete-access-keys" className="anchor" />

## Manage access keys

You can manage access keys in the UI, as described below, or programmatically with the [Access Keys Management APIs](/docs/api/access-keys).

<span id="personal-access-keys" className="anchor" />
<span id="manage-your-own-keys" className="anchor" />

### Manage your personal access keys

1. [**New UI**](/docs/get-started/sumo-logic-ui). In the top menu, select the person silhouette icon <img src={useBaseUrl('img/get-started/acct-pref.png')} alt="Account Preferences" width="25"/> and then select **Personal Access Keys**.<br/><img src={useBaseUrl('/img/security/personal-access-keys-nav.png')} alt="User menu with Personal Access Keys selected." style={{border: '1px solid gray'}} width="800"/><br/>You can also use the search bar at the top of the screen and enter **Personal Access Keys**.<br/><img src={useBaseUrl('/img/security/access-key-nav.png')} alt="Search bar results listing the Access Keys page under Account Security Settings and the Personal Access Keys page under Profile." style={{border: '1px solid gray'}} width="800"/><br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select your username and then **Preferences > Personal Access Keys**.
1. Hover your mouse over an access key and click the three-dot kebab icon to reveal the Edit, Deactivate/Activate, Rotate, and Delete modification options:<br/><img src={useBaseUrl('/img/security/my-access-keys1.png')} alt="Personal Access Keys tab displaying a list of access keys with options to deactivate/activate, edit, rotate, or delete them." style={{border: '1px solid gray'}} width="800"/>

<span id="organization-access-keys" className="anchor" />
<span id="from-the-access-keys-tab" className="anchor" />
<span id="manage-keys-across-your-organization" className="anchor" />

### Manage access keys across your organization

The **Access Keys** tab displays all personal access keys and service account keys created in your organization. The **Created By** column shows who created each key.

:::info Required permissions
This tab is visible only to Administrators, or users with the [Manage Access Keys role capability](/docs/manage/users-roles/roles/role-capabilities#security), who can edit, deactivate, and delete access keys created by other users. Other users only see their own keys under [Personal Access Keys](#manage-your-personal-access-keys).
:::

1. [**New UI**](/docs/get-started/sumo-logic-ui). In the main Sumo Logic menu select **Administration**, and then under **Account Security Settings** select **Access Keys**. You can also use the search bar at the top of the screen and enter **Access Keys**.<br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select **Administration > Security > Access Keys**.<br/><img src={useBaseUrl('/img/security/access-key-security-page.png')} alt="Sumo Logic interface showing a list of access keys with options to add a new access key, search access keys, and statuses of existing keys." style={{border: '1px solid gray'}} width="700"/>
1. Hover your mouse over an access key and click the three-dot menu to view the available actions.

### Edit an access key

From the access key's three-dot menu, select Edit to update the list of allowed CORS domains. For more information, see [CORS support](#cors-support).

### Deactivate or activate an access key

Deactivating an access key temporarily prevents its use while retaining its credentials. You can reactivate the key at any time.
- Select **Deactivate** to temporarily disable an access key.
- Select **Activate** to restore access using the existing credentials.

By default, Sumo Logic will deactivate an access key if it has gone unused for more than 30 days, though the [access keys deactivation policy](#access-keys-deactivation-policy) can be updated by a Sumo Logic administrator. You can reactivate a key at any time to begin using it again.

:::note
After an access key is deactivated, there can be a brief period of time during which a previous successful authentication remains cached and a subsequent API request using the deactivated key will succeed. This could occur if the access key was used to authenticate within 15 minutes prior to the key being deactivated.
:::

### Rotate an access key

Rotating an access key generates a new access ID and access key. Before rotating a key, identify all scripts, applications, and integrations that use it.

:::warning
The previous credentials remain valid for only five minutes after rotation.
:::

1. From the access key's three-dot menu, select **Rotate**.
1. Copy the new access ID and access key and store them in a secure location.
1. Update all applications, scripts, and integrations that use the previous credentials.
1. Verify that they authenticate successfully.

Rotate access keys in accordance with your company's rules. By default, access keys are set to never expire after creation or rotation, though the [access keys expiration policy](#access-keys-expiration-policy) can be updated by a Sumo Logic administrator. An access key's expiration date appears in the **Expires At** column.

### Delete an access key

Deleting an access key permanently removes it and prevents further API requests using its credentials. Before deleting a key, update any scripts or integrations that depend on it.

From the access key's three-dot menu, select **Delete**.

:::note
Deleting a key used to register a collector does not affect the collector, since the only time a collector uses the access key is at installation.
:::

<span id="access-key-policies" className="anchor" />

## Configure access key policies

:::info Required permissions
Administrators, or users with the **Manage Organization Settings** role capability, can configure org-wide defaults for when access keys are automatically deactivated or expire.
:::

### Access keys deactivation policy

By default, Sumo Logic automatically deactivates access keys that have not been used for 30 days or more. However, you can adjust the number of days before deactivation. This extra security measure ensures forgotten keys cannot be used later to access your account.

To configure the access keys deactivation policy:
1. [**New UI**](/docs/get-started/sumo-logic-ui). In the main Sumo Logic menu select **Administration**, and then under **Account Security Settings** select **Policies**. You can also use the search bar at the top of the screen and enter **Policies**. <br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select **Administration > Security > Policies**.
1. Under the **Access Keys Deactivation** section, select a value from the **No. of Days** dropdown.<br/><img src={useBaseUrl('img/security/access-keys-deactivation.png')} alt="Access Keys Deactivation settings in Sumo Logic, allowing automatic deactivation of unused or unmodified API access keys after a specified number of days." style={{border: '1px solid gray'}} width="500"/>

### Access keys expiration policy

By default, access keys are set to never expire. However, you can use the **Access Keys Expiration** policy to set access keys to expire after a set time period. Automatically expiring keys ensures they don't remain in use past your company's access key rotation rules.

An access key's expiration date appears in the **Expires At** column on the **Access Keys** tab. You can sort by this column to see when you must rotate keys. See [Rotate an access key](#rotate-an-access-key). Rotating an access key resets its expiration date according to the number of days in the policy.

To configure the access keys expiration policy:
1. [**New UI**](/docs/get-started/sumo-logic-ui). In the main Sumo Logic menu select **Administration**, and then under **Account Security Settings** select **Policies**. You can also use the search bar at the top of the screen and enter **Policies**. <br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select **Administration > Security > Policies**.
1. Under the **Access Keys Expiration** section, select a value from the **Expiration** dropdown. <br/><img src={useBaseUrl('img/security/access-key-expiration-policy.png')} alt="Access keys expiration settings in Sumo Logic, allowing automatic expiration of API access keys after a specified number of days." style={{border: '1px solid gray'}} width="500"/>

:::warning
If you change your access keys expiration policy, all access keys inherit the new policy, and the expiration date for all access keys is reset. For example, if you change the policy to 90 days, then the expiration date is reset on all access keys to 90 days from the date the policy was changed.
:::

## Audit logging for access key activity

Access key events are recorded in the Audit Event Index. To search for access key events, run this query:

```sumo
_index=sumologic_audit_events _sourceCategory=accessKeys
```

For more information about audit logging, see [Audit Event Index](/docs/manage/security/audit-indexes/audit-event-index/).

## CORS support

Sumo Logic supports cross-origin resource sharing (CORS), a mechanism that uses additional HTTP headers to tell a browser to let a web application running at one origin (domain) have permission to access selected resources from a server at a different origin. When you create an access key, you can optionally define an allowlist of domains that may access Sumo Logic APIs using that access key. 

Whether Sumo Logic accepts or rejects an API request depends on whether it contains an ORIGIN header and the entries in the allowlist. Sumo Logic rejects:

* Requests with an ORIGIN header but the allowlist is empty.
* Requests with an ORIGIN header that do not match any entry in the allowlist.

When Sumo Logic rejects a request, it issues an httpErrorCode 403 error. The error key is "forbidden" and the error message is: `The request origin is not allowlisted to use this access key`.

Sumo Logic accepts:

* Requests without an ORIGIN header. 
* Requests with an ORIGIN header that matches an entry in the allowlist.
* All OPTIONS requests.

When Sumo Logic accepts a request, the response includes the ORIGIN header in an Access-Control-Allow-Origin header.
