---
id: access-keys
title: Access Keys
description: Create and manage Sumo Logic access keys used to register new collectors, authenticate API requests, and authorize scripts and automation workflows.
---
import useBaseUrl from '@docusaurus/useBaseUrl';
import Iframe from 'react-iframe';
import AddServiceAccountAccessKeySteps from '../../reuse/add-service-account-access-key-steps.md';

<!-- fix claude-compressed screenshots-->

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
* To create personal access keys, you need the [**Create Access Keys** role capability](/docs/manage/users-roles/roles/role-capabilities#security).
* To create access keys for service accounts, you need to be an administrator.
* To manage access keys created by other users in your organization, you need the [**Manage Access Keys** capability](/docs/manage/users-roles/roles/role-capabilities#security).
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
If you are an administrator who needs to create an access key for system use (such as for API scripts, third-party integrations, or infrastructure as code), we recommend you create the access key on a [service account](#create-a-service-account-access-key).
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
      Your roles need to include the [capabilities](/docs/manage/users-roles/roles/role-capabilities) required by the selected scopes. If your roles do not support a scope, Sumo Logic displays it in red when you view the access key details.
      :::
   1. Click **Save** to generate the key.
1. Copy the generated access ID and access key, store them in a secure location, and then click **Done**.
   :::warning
   You cannot view the access ID and access key again after you click **Done**. Do not share them. Unused keys are automatically deactivated, as set by the [access keys deactivation policy](#access-keys-deactivation-policy).
   :::

If you're an org administrator, you can also create your own personal access key from the org-wide [Access Keys tab](#manage-access-keys-across-your-organization).

<span id="from-a-service-account" className="anchor" />

### Create a service account access key

Administrators can create service account access keys for scripts, integrations, and automated workflows. If you do not have a service account for your workflow, [create a service account](/docs/manage/security/service-accounts/#create-a-service-account) first.

<AddServiceAccountAccessKeySteps/>

<span id="edit-deactivateactivate-rotate-or-delete-access-keys" className="anchor" />

## Manage access keys

You can manage access keys in the UI, as described below, or programmatically with the [Access Keys Management APIs](/docs/api/access-keys).

<span id="personal-access-keys" className="anchor" />
<span id="manage-your-own-keys" className="anchor" />

### Manage your personal access keys

1. [**New UI**](/docs/get-started/sumo-logic-ui). In the top menu, select the person silhouette icon <img src={useBaseUrl('img/get-started/acct-pref.png')} alt="Account Preferences" width="25"/> and then select **Personal Access Keys**.<br/><img src={useBaseUrl('/img/security/personal-access-keys-nav.png')} alt="User menu with Personal Access Keys selected." style={{border: '1px solid gray'}} width="800"/><br/>You can also use the search bar at the top of the screen and enter **Personal Access Keys**.<br/><img src={useBaseUrl('/img/security/access-key-nav.png')} alt="Search bar results listing the Access Keys page under Account Security Settings and the Personal Access Keys page under Profile." style={{border: '1px solid gray'}} width="800"/><br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select your username and then **Preferences > Personal Access Keys**.
1. Hover over an access key and click the three-dot menu to view the available actions.<br/><img src={useBaseUrl('/img/security/my-access-keys1.png')} alt="Personal Access Keys tab displaying a list of access keys with options to deactivate/activate, edit, rotate, or delete them." style={{border: '1px solid gray'}} width="800"/>

<span id="organization-access-keys" className="anchor" />
<span id="from-the-access-keys-tab" className="anchor" />
<span id="manage-keys-across-your-organization" className="anchor" />

### Manage access keys across your organization

The **Access Keys** tab displays all personal access keys and service account keys created in your organization. The **Created By** column shows who created each key.

:::info Required permissions
The **Access Keys** tab is available to administrators and users with the [**Manage Access Keys** role capability](/docs/manage/users-roles/roles/role-capabilities#security). Other users can manage their own keys from the [**Personal Access Keys** tab](#manage-your-personal-access-keys).
:::

1. [**New UI**](/docs/get-started/sumo-logic-ui). In the main Sumo Logic menu select **Administration**, and then under **Account Security Settings** select **Access Keys**. You can also use the search bar at the top of the screen and enter **Access Keys**.<br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select **Administration > Security > Access Keys**.<br/><img src={useBaseUrl('/img/security/access-key-security-page.png')} alt="Sumo Logic interface showing a list of access keys with options to add a new access key, search access keys, and statuses of existing keys." style={{border: '1px solid gray'}} width="700"/>
1. Hover over an access key and click the three-dot menu to view the available actions.

<!-- fix above screenshot-->

### Edit an access key

From the access key's three-dot menu, select **Edit** to update the list of allowed CORS domains. For more information, see [CORS support](#cors-support).

### Deactivate or activate an access key

Deactivating an access key temporarily prevents its use while retaining its credentials. You can reactivate the key at any time.
* Select **Deactivate** to temporarily disable an access key.
* Select **Activate** to restore access using the existing credentials.

Sumo Logic also deactivates unused access keys according to your organization's [access keys deactivation policy](#access-keys-deactivation-policy).

:::note
If an access key authenticated a request within 15 minutes before deactivation, cached authentication may briefly allow subsequent API requests to succeed.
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

Rotate access keys according to your organization's security requirements. To see when a key expires, check the **Expires At** column. For more information, see [Access keys expiration policy](#access-keys-expiration-policy).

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

On the **Access Keys** tab, sort by **Expires At** to see which keys to rotate first. [Rotating a key](#rotate-an-access-key) resets its expiration date based on the current policy.

:::warning
Changing the expiration policy resets the expiration date for **all access keys** in your organization. For example, if you select 90 days, all keys expire 90 days from the date of the change.
:::

To configure the access keys expiration policy, follow these steps.
1. [**New UI**](/docs/get-started/sumo-logic-ui). In the main Sumo Logic menu select **Administration**, and then under **Account Security Settings** select **Policies**. You can also use the search bar at the top of the screen and enter **Policies**. <br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select **Administration > Security > Policies**.
1. Under the **Access Keys Expiration** section, select a value from the **Expiration** dropdown. <br/><img src={useBaseUrl('img/security/access-key-expiration-policy.png')} alt="Access keys expiration settings in Sumo Logic, allowing automatic expiration of API access keys after a specified number of days." style={{border: '1px solid gray'}} width="500"/>

<span id="audit-logging-for-access-key-activity" className="anchor" />

## Audit access key activity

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
