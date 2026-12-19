---
id: organization-usage-limits
title: Organization Usage Limits
description: Learn to set query level budget to define spending limits for queries. 
---

import useBaseUrl from '@docusaurus/useBaseUrl';

This page provides information about the query budget usage limits, which allows you to define spending limits for queries to prevent unexpected charges. This will help you manage Sumo Logic credits, especially in pay-per-use scenarios, by setting budgets on scan data volume. 

## Ingestion - Throttling limits

:::info
Only administrators have the access to view the **Ingestion - Throttling Limits** section.
:::

This section provides information about the baseline and throttling limits set. Click the **View Usage and Throttling Limits** button to view the logs, metrics, and traces ingestion rate over the selected time range. With the **View Recent Breaches** button you can view recent [throttling limit breaches](/docs/manage/security/audit-indexes/audit-index/#throttling-events).

### Enable ingestion throttling notifications

:::info Required permissions
Only users with administrator access can enable this feature.
:::

1. [**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select your username and then **Preferences**. <br/>[**New UI**](/docs/get-started/sumo-logic-ui). In the top menu, select the person silhouette icon <img src={useBaseUrl('img/get-started/acct-pref.png')} alt="Account Preferences" style={{border: '1px solid gray'}} width="20"/> and then **Preferences**.
1. Access your [preferences](/docs/get-started/account-settings-preferences/#my-preferences).
1. Navigate to **My Preferences** and check the **Enable ingestion throttling notifications** checkbox.<br/><img src={useBaseUrl('img/get-started/enable-ingestion-throttling-notifications.png')} alt="Enable ingestion throttling notifications"style={{border: '1px solid gray'}}  width="500"/>

## Availability

| Account Type | Account Level |
|:--|:--|
| Credits | Free, Trial, Essentials (Flex), Enterprise Operations (Flex), Enterprise Security (Flex), Enterprise Suite |

## Set query size limit

To manage the query size limit follow the below steps:

1. [**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select **Administration > Account > Organization Usage Limits**. <br/> [**New UI**](/docs/get-started/sumo-logic-ui/). In the Sumo Logic main menu select **Administration**, and then under **Account**, select **Organization Usage Limits**. You can also click the **Go To...** menu at the top of the screen and select **Organization Usage Limits**. <br/><img src={useBaseUrl('/img/manage/account/organization-usage-limits.png')} alt="Organization usage limits" style={{border:'1px solid gray'}} width="650"/>
1. **Enable Query Limit**. Select this checkbox and enter the GB value based on your needs. Sumo Logic recommends setting a GB value per query based on the 95th percentile to stay within safe limits. You can also check the query size of the last 10 queries by clicking on **Click here** to help you determine the appropriate size limit. If you leave this checkbox unchecked, no limits will be added to the query.
1. Click **Save Limit**.

:::info
Sumo Logic defines scan as two types:
  - **Foreground interactive search**. Search page UI, Mobot, and dashboards.
  - **Background search**. API, scheduled search, monitor, scheduled views, and SLO. 
:::

:::note
It may take up to 5 minutes for a newly created budget to become active and enforceable in the system.
:::

The **Advanced** method for setting the budgets allows you to configure limits for individual users and helps admins assign roles for easier group selection. [Learn more](/docs/manage/manage-subscription/scan-budgets).
