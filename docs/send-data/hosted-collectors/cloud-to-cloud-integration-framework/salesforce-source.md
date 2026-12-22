---
id: salesforce-source
title: Salesforce Source
sidebar_label: Salesforce
keywords:
    - salesforce
    - cloud-SIEM-enterprise
---

import useBaseUrl from '@docusaurus/useBaseUrl';
import CollBegin from '../../../reuse/collection-should-begin-note.md';
import ForwardToSiem from '/docs/reuse/forward-to-siem.md';

<img src={useBaseUrl('img/integrations/saas-cloud/salesforce-logo.svg')} alt="Salesforce icon" width="75"/>

The Salesforce source provides a secure endpoint to receive event data from the Salesforce through its [Rest API](https://developer.salesforce.com/docs/atlas.en-us.api_rest.meta/api_rest/intro_what_is_rest_api.htm). The source securely stores the required authentication, scheduling, and state tracking information.

:::note
Upgrade the Salesforce source to the latest version 4.x.x for seamless data collection experience. Older versions may be discontinued, so upgrading ensures continued support and the latest improvements. For upgrade instructions, see [Cloud-to-Cloud Source Versions](/docs/send-data/hosted-collectors/cloud-to-cloud-integration-framework/cloud-to-cloud-source-versions/)
:::

## Data collected

| Polling Interval | Data |
| :--- | :--- |
| 60 minutes |  [Audit data](https://developer.salesforce.com/docs/atlas.en-us.api_rest.meta/api_rest/intro_what_is_rest_api.htm) |
| 60 minutes |  [Event Log File data](https://developer.salesforce.com/docs/atlas.en-us.api_rest.meta/api_rest/intro_what_is_rest_api.htm) |

### Polling Interval and Salesforce API Rate Limits

During each polling interval, the Salesforce source will make a Rest API request to Salesforce. Your Salesforce instance will limit the number of calls that can be made based on an API [Requests limit](https://developer.salesforce.com/docs/atlas.en-us.salesforce_app_limits_cheatsheet.meta/salesforce_app_limits_cheatsheet/salesforce_app_limits_platform_api.htm), which is based on your subscription plan. The Salesforce API uses paging and a [maximum of 2,000 rows](https://help.salesforce.com/articleView?id=000332074&type=1&mode=1) are returned at a time.

## Setup

### Vendor configuration

The Consumer Key and Consumer Secret API tokens from Salesforce are required to configure this source. 

1. The Salesforce Event Monitoring add-on is required to obtain all of the data presented in the app dashboards. The add-on enables access to all event types in the Salesforce EventLogFile, the LoginEvent object, Transaction Security, and the Event Monitoring Analytics App. For more information, see [Get Started with Event Monitoring](https://trailhead.salesforce.com/en/modules/event_monitoring/units/event_monitoring_intro) and [Enable Event Monitoring](https://help.salesforce.com/articleView?id=Enabling-Event-Monitoring&language=en_US&type=1).
1. Create a dedicated user and profile for the integration as referred to in [Create User Profiles](https://help.salesforce.com/s/articleView?id=sf.emergency_response_admin_userprofiles.htm&type=5) and [Add a Single User](https://help.salesforce.com/s/articleView?id=sf.adding_new_users.htm&type=5) sections of the Salesforce Documentation.
1. Go to the profile created in Step 1 and provide the following permissions required by the source:
   * Under the **Administrative Permissions** page, select **API Enabled** and **Password Never Expires, View All Users, View Setup and Configuration**
   * Under **General User Permissions select**  **View Event Log Files** and **Run Reports**.
   * Under **Standard Object Permissions** select **Documents.**
   * Also if your Salesforce portal requires a single sign on, you need to bypass this user by unchecking the **Is Single Sign-On Enabled** setting in the profile under the **System Permissions** group.
1. Create an External Client App in Salesforce to generate the “Consumer Key” (client_id) and “Consumer Secret” (client_secret) API tokens if these are not already available. To do so:
   * Log in to Salesforce.
   * Go to **Setup > Platform Tools > Apps > External Client Apps > External Client App Manager**.
   * Click **New External Client App**. Enter the following [Basic Information](https://help.salesforce.com/s/articleView?id=xcloud.external_client_apps.htm&type=5).
     * **External Client App Name**. Enter a name for your external client app. For example, Sumo Logic.
     * **API Name**. It defaults to a version of the app name without spaces. Keep the default value.
     * **Contact Email**. Enter your email address.
     * **Distribution State**. Select **Local**.
   * Under **API (Enable OAuth Settings)**:
     * Select **Enable OAuth**.
     * Provide the **Callback URL**.
     * Under **Selected OAuth Scopes**, add **Manage user data via APIs (api)**.
     * Under **Flow Enablement**, select **Enable Client Credentials Flow**.
     * When you understand the security risks, accept the warning (if prompted).
     * Click **Create**.
   * On the **Policies** tab, click **Edit**. Under **OAuth Policies > OAuth Flows and External Client App Enhancements**, select **Enable Client Credentials Flow**. For **Run As (Username)**, find the user that you want to assign the client credentials flow. For Enterprise Edition orgs, we recommend that you select an execution user who has the API Only User permission. Save your changes.
   * On the **Settings** tab, expand **OAuth Settings** and click **Consumer Key and Secret**. Copy the Consumer Key ("client_id") and Consumer Secret ("client_secret"), which you will use to configure the Salesforce source. ([Learn more](https://help.salesforce.com/s/articleView?id=xcloud.configure_external_client_app_oauth_settings.htm&type=5))

### Source configuration

When you create a Salesforce Source, you add it to a Sumo Logic hosted collector. Before creating the source, identify the hosted collector you want to use or create a new hosted collector. For instructions, see [Configure a Hosted Collector](/docs/send-data/hosted-collectors/configure-hosted-collector).

To configure a Salesforce source:

1. [**New UI**](/docs/get-started/sumo-logic-ui). In the Sumo Logic main menu select **Data Management**, and then under **Data Collection** select **Collection**. You can also click the **Go To...** menu at the top of the screen and select **Collection**.<br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select **Manage Data > Collection > Collection**. 
1. On the Collectors page, find your hosted collector and click **Add Source**.
1. Select **Salesforce**.
1. Enter a **Name** for the source in the Sumo Logic console. The description is optional.
1. For **Source Category (Optional)**, enter any string to tag the output collected from the source. Category metadata is stored in a searchable field called `_sourceCategory`.
1. **Forward to SIEM**. Check the checkbox to forward your data to [Cloud SIEM](/docs/cse/). <br/><ForwardToSiem/>
1. **Fields.** Click the **+Add Field** link to define the fields you want to associate, each field needs a name (key) and value.
   * <img src={useBaseUrl('img/reuse/green-check-circle.png')} alt="Green check circle" width="20"/> A green circle with a check mark is shown when the field exists and is enabled in the Fields table schema.
   * <img src={useBaseUrl('img/reuse/orange-exclamation-point.png')} alt="Orange exclamation point" width="20"/> An orange triangle with an exclamation point is shown when the field does not exist in the Fields table schema. In this case, you'll see an option to automatically add or enable the nonexistent fields to the Fields table schema. If a field is sent to Sumo Logic but is not present or enabled in the schema, it’s ignored and marked as **Dropped**.
1. **SignOn URL.** Enter your Sign on URL. For example, `https://<MyDomainName>.my.salesforce.com/services/oauth2/token`.
1. **Client ID.** Enter the Consumer Key of the ConnectedApp. 
1. **Client Secret.** Enter the Consumer Secret of the ConnectedApp. 
1. **Build In Memory Lookup.** Keep this checked. This will resolve IDs to human-readable names.
1. **API Collection.** Select the checkbox depending on the type of data that you wish to collect.
   * **Full EventLogFile Monitoring/Shield add-on.** Select the checkbox to collect full EventLogFile monitoring or if the Shield add-on is enabled.
1. **Collection Should begin.** Select the time range for how far back you want this source to start collecting data from Salesforce. Options available are: Now, 24 Hours ago, 2 Days ago, 3 Days ago, 4 Days ago, 5 Days ago. This setting applies only to the first run of the source. After an outage, the source resumes from the last checkpoint and replays data from that point, so later runs do not use this setting.
    :::note
    <CollBegin/>
    :::
1. When you are finished configuring the source, click **Submit**.

:::tip
After configuring the Salesforce source, consider installing the Sumo Logic app for [Salesforce](/docs/integrations/saas-cloud/salesforce/) to visualize and analyze the collected data using prebuilt dashboards and monitor alerts.
:::

## Metadata fields

| Field | Value | Description |
| :--- | :--- | :--- |
| `_siemVendor` | `Salesforce` | Set when **Forward To SIEM** is checked. |
| `_siemProduct` | `Salesforce` | Set when **Forward To SIEM** is checked. |
| `_siemFormat` | `JSON` | Set when **Forward To SIEM** is checked. |

## JSON schema

Sources can be configured using UTF-8 encoded JSON files with the Collector Management API. See [how to use JSON to configure Sources](/docs/send-data/use-json-configure-sources) for details.

| Parameter | Type | Value | Required | Description |
|:--|:--|:--|:--|:--|
| schemaRef | JSON Object  | `{"type":"Salesforce"}` | Yes | Define the specific schema type. |
| sourceType | String | `"Universal"` | Yes | Type of source. |
| config | JSON Object | [Configuration object](#configuration-object) | Yes | Source type specific values. |

### Configuration object

| Parameter | Type | Required | Default | Description | Example |
|:--|:--|:--|:--|:--|:--|
| name | String | Yes | `null` | Type a desired name of the source. The name must be unique per Collector. This value is assigned to the [metadata](/docs/search/get-started-with-search/search-basics/built-in-metadata) field `_source`. | `"mySource"` |
| description | String | No | `null` | Type a description of the source. | `"Testing source"`
| category | String | No | `null` | Type a category of the source. This value is assigned to the [metadata](/docs/search/get-started-with-search/search-basics/built-in-metadata) field `_sourceCategory`. See [best practices](/docs/send-data/best-practices) for details. | `"mySource/test"`
| fields | JSON Object | No | `null` | JSON map of key-value fields (metadata) to apply to the Collector or Source. Use the boolean field _siemForward to enable forwarding to SIEM.|`{"_siemForward": false, "fieldA": "valueA"}` |
| start_time | String | No | Now | Type the collection start time. Applies only to the first run. After an outage, the source resumes from the last checkpoint and replays data from that point. Available options are Now, 24 Hours ago, 2 Days ago, 3 Days ago, 4 Days ago, 5 Days ago. |  |
| client_id | String | True |`null` | Type in Consumer Key of the External Client App. |  |
| client_secret | String | True | `null` | Type in Consumer Secret of the External Client App. |  |
| inmemory_lookup | Boolean | False | True | Set to true to enable inmemory lookup or to false to disable it.|  |
| collectAuditData | Boolean | No | True | Set to true to collect the audit events data.|  |
| collectEventLogFileData | Boolean | No | True | Set to true to collect the event log files data.|  |
| fullEventLogFileMonitoring | Boolean | No | True | Set to true to collect full EventLogFile monitoring or when the Shield add-on is enabled.|  |

### JSON example

```json reference
https://github.com/SumoLogic/sumologic-documentation/blob/main/static/files/c2c/salesforce/example.json
```

### Terraform example

```sh reference
https://github.com/SumoLogic/sumologic-documentation/blob/main/static/files/c2c/salesforce/example.tf
```

## Troubleshooting

After you configure your source, you should check the status of the source in the Collectors page. In case the source is not functioning as expected, you may see an error next to the Source Category column as shown below: 

<img src={useBaseUrl('img/send-data/salesforce-troubleshooting.jpg')} alt="<Salesforce Troubleshooting" style={{border: '1px solid gray'}} width="800" />

The following section details how you can resolve various errors: 

### No client credentials user enabled

**Error**: `{\"error\":\"invalid_grant\",\"error_description\":\"no client credentials user enabled\"}`. This is due to incorrect policies and permissions for authorization.

**Solution**: To resolve this, if you have migrated your source from v2.1.1 to v3.x.x, make sure to follow the steps mentioned in **Vendor Configuration** section related to client credentials with attention.

### Object type 'Document' is not supported

**Error**: Object type 'Document' is not supported

**Solution**:

1. In Salesforce, go to **Setup\>Administration\>Users\>Profile\>New Profile / Edit Profile**.
1. Under **Standard Object Permissions** \> **Documents** select **Read** permission click the **Save** button. 
1. Now assign this profile to the user, whose credentials you have configured as part of the Salesforce source.

### Object type 'Report' is not supported

**Error**: Object type 'Report' is not supported

**Solution**:

1. Go to **Setup\>Administration\>Users\>Profile**.
1. Edit specific Profile which is assigned to the user
1. Go to: **General User Permissions** and enable / disable **Run Reports**. **Run Reports** should be enabled for access to REPORT

### Object type 'EventLogFile' is not supported

**Error**: Object type 'EventLogFile' is not supported

**Solution**:

1. Go to **Setup\>Administration\>Users\>Permission Sets**.
1. Create New Permission Set and assign to user or Edit specific Permission Set which is assigned to user.
1. At the bottom click **System Permissions**.
1. Check **API Enabled**.
1. Check **View Event Log Files**.
1. Save it.

:::note
If the error still occurs after following the above instructions, contact the Salesforce Support Team. The root cause is likely a licensing issue, which requires their help to resolve.
:::

### Object type ‘SetupAuditTrail’ is not supported

**Error**: Object type ‘SetupAuditTrail’ is not supported

**Solution**:

1. Go to **Setup\>Administration\>Users\>Profile**.
1. Edit specific Profile which is assigned to the user
1. Go to **Administrative Permissions** and enable / disable **View Setup and Configuration**. **View Setup and Configuration** should be enabled for access to SetupAuditTrail.

:::note
If the error still occurs after following the above instructions, contact the Salesforce Support Team. The root cause is likely a licensing issue, which requires their help to resolve.
:::

### Token endpoint mismatch

**Error**: Token Endpoint must match the format `"https://<hostname>/services/oauth2/token"`. This is due to incorrect source configuration.

**Solution**: Provide the correct "SignOn Url". 

### Client identifier invalid

**Error**: `{"error":"invalid_client_id","error_description":"client identifier invalid"}`. This is due to incorrect source configuration.

**Solution**: Provide the correct “Client ID”.

### Invalid client credentials

**Error**: `{"error":"invalid_client","error_description":"invalid client credentials"}`. This is due to incorrect source configuration.

**Solution**: Provide the correct “Client Secret”. 

### Unknown error: Retry your request

**Error**: `{"error":"unknown_error","error_description":"retry your request"}`. This is due to an invalid SignOn Url.

**Solution**: Change it from login.salesforce.com to `<instanceURL>.salesforce.com`

### More memory required

**Error**: MoreMemoryRequired: Available: 100 FileSize: 200. Create a support ticket.

**Solution**: Create a support ticket with sumo logic to increase the memory for your container.

### Inconsistencies in field values

**Error**: Inconsistencies in `DASHBOARD_ID_DERIVED_LOOKUP` Field Values

You might see that in certain logs, the `DASHBOARD_ID_DERIVED_LOOKUP` field has value, but in other logs, it's completely empty. This could be because of a problem with permissions.

**Solution**:

1. In Salesforce, go to **Setup\>Administration\>Users\>Profile**.
1. Click the **Edit** button for the user's profile you set up for the Salesforce source.
1. In the **Administrative Permissions** section, check the box for **Manage Reports in Public Folders** permission.
1. In the **General User Permissions** section, check the box for **View My Team's Dashboards** permission.
1. Click the **Save** button

### Request not supported on this domain

**Error**: `invalid_grant`

**Solution**: Check your sign-on URL. If your sign-on URL is set to `https://login.salesforce.com/services/oauth2/token` you likely need to change it to another value, such as `https://<MyDomainName>.my.salesforce.com/services/oauth2/token`.

## FAQ

:::info
Learn more about [Cloud-to-Cloud sources](/docs/c2c/info).
:::

## Additional resources

- Use the [Salesforce Automation Service Integration](/docs/integrations/outbound/integrations-via-api/salesforce/) to automate response actions directly from Cloud SOAR playbooks.