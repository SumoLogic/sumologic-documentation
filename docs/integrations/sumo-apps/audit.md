---
id: audit
title: Sumo Logic Audit app
sidebar_label: Audit
description: The Audit app uses Sumo Logic audit index events to present information about account management activities, user activities, and management of Library content (searches, dashboards/reports, and folders) in your Sumo Logic account.
---

import useBaseUrl from '@docusaurus/useBaseUrl';

<img src={useBaseUrl('img/integrations/sumo-apps/Audit_Img.png')} alt="Audit app icon" width="75"/>

The Sumo Logic Audit app uses Sumo Logic audit index events to present information about account management activities, user activities, and management of Library content (searches, dashboards/reports, and folders) in your Sumo Logic account. The app uses predefined searches and Dashboards that provide visibility into your environment.

:::info caution
* Make sure that the Sumo Logic auditing is enabled. If it is not, an administrator needs to enable it before you install the Audit app. For instructions, see [Enable and Manage Auditing](/docs/manage/security/audit-indexes/audit-index.md).  
* Data is provided from the time the Sumo Logic Auditing is enabled. Audit data is not backfilled to any time before the feature was enabled.
:::

## Installing the Sumo Logic Audit app

### Prerequisite

Enable the Audit Index (`sumologic_audit`) prior to installation. See [Enable the audit index](/docs/manage/security/audit-indexes/audit-index/#enable-the-audit-index) for instructions.

import AppInstallNoDataSourceV2 from '../../reuse/apps/app-install-index-apps-v2.md';

<AppInstallNoDataSourceV2/>


## Viewing Sumo Logic Audit dashboards

import ViewDashboards from '../../reuse/apps/view-dashboards.md';

<ViewDashboards/>

### Account management overview

See an overview of account management activities, including role, operation, and access key operations; and the location where administrative activities were performed.  

<img src={useBaseUrl('img/integrations/sumo-apps/audit-library-account-management-overview.png')} alt="test" />

**User Operation Trend.** Displays the number and type (Create, Modify, and Delete) of user events performed in a stacked column chart on a timeline for the last week.

**Role Operation Trend.** Shows the number and type (Create, Modify, and Delete) of role events performed in a column chart on a timeline for the last week.

**Access Key Operation Trend.** Displays the number and type (Enable, Disable, Create, Delete) of access key events performed in a stacked column chart on a timeline for the last week.

**Admin Activities Over Time.** Shows the number and type of admin activity events performed in a stacked column chart on a timeline for the last week.

**Admin Activities by User Over Time.** Displays the number and type of admin activity events performed by user in a stacked column chart on a timeline for the last week.

**Recent Admin Activities.** Shows an aggregation table of recent admin activity events with columns for the time, user, action, class, target, and status of the event, for the last 24 hours.

**Geolocation of Admin Activities.** Performs a geo lookup query and displays the location and number of admin activity events on a map of the world for the last 24 hours.


### Library Content - Overview

See an overview of content management actions—Install, Export, Move, and so on—that have been performed on library content (searches, dashboards/reports, and folders).

<img src={useBaseUrl('img/integrations/sumo-apps/audit-library-content-overview.png')} alt="test" />

**Geolocation of Admin Activities.** Performs a geo lookup query and displays the location and number of admin activity events on a map of the world for the last 24 hours.

**Breakdown By Action.** Shows a breakdown of the types of actions performed, such as the installing, exporting, managing permissions, moving, updating, importing, exporting, creating and deleting of library content on a pie chart for the last 24 hours.

**Top 10 Active Users.** Shows the top ten active users on a bar chart for the last 24 hours.

**Actions Over Time.** Shows the count of the types of actions such as the installing, exporting, managing permissions, moving, updating, importing, exporting, creating and deleting of library content, on a line chart for the last 24 hours.

**User Activity Over Time.** Shows the count of user activity by user on a column chart for the last 24 hours.

**Outlier By Action.** Shows any outliers from the standard deviations in actions, such as the installing, exporting, managing permissions, moving, updating, importing, exporting, creating and deleting of library content, on a column chart for the last 24 hours.

**Success - Failure Status Breakdown.** Shows the number of successful or failed statuses on a pie chart for the last 24 hours.

**Outlier By User.** Shows any outstanding counts of user activity on a column chart for the last 24 hours.

**Time Compare by Action.** Displays a table that shows the current count of actions such as the installing, exporting, managing permissions, moving, updating, importing, exporting, creating and deleting of library content, compared to the count from one day ago.


### Library Content - Updated Permission

See information about permissions added or removed to Library content scheduled searches, dashboards, and folders.

<img src={useBaseUrl('img/integrations/sumo-apps/audit-library-content-updated-permission.png')} alt="test" />

**Added Permission.** Shows an aggregation table of permissions added with columns for the time, user, type of content, role, target, type of permissions, and count, for the last 24 hours.

**Removed Permission.** Shows an aggregation table of permissions removed with columns for the time, user, type of content, type, target, type of permissions, and count, for the last 24 hours.

**Added Permission breakdown by Type.** Displays the type (user, role, organization) that was given permission on a pie chart for the last 24 hours.

**Removed Permission breakdown by Type.** Displays the type (that is, user, role, organization) that was removed of permission on a pie chart for the last 24 hours.

**Added Permission by Content.** Shows the number of users that were given permission to library content (searches, dashboards, folders) on a bar chart for the last 24 hours.

**Permissions Removed by Content.** Shows the number of users that had their permission to library content (searches, dashboards, folders) removed on a bar chart for the last 24 hours.   


### Library Content - Admin Mode

See information about  content management actions made in Admin mode to Library content searches, dashboards/reports, and folders). The dashboard shows information about  content changes, include the deletion, allowlisting, and sharing of content; and the addition or removal of permissions.

<img src={useBaseUrl('img/integrations/sumo-apps/audit-library-content-admin-mode.png')} alt="test" />

**Content Allowlisted and Shared with World.** Shows an aggregation table of content allowlisted and shared with the world with columns for the time, user, type of content, name of content, and level of visibility, for the last 24 hours.

**Removed Permission.** Shows an aggregation table of permissions remove with columns for the time, user, type of content, name of content, type, target, permissions removed, and count, for the last 24 hours.

**Admin Mode Events.** Shows an aggregation table of admin mode events with columns for the user, raw log message, and count, for the last 24 hours.

**Content Deleted.** Shows an aggregation table of content deleted with columns for the time, user, type of content, and name of content, for the last 24 hours.

**Added Permission.** Shows an aggregation table of permissions added with columns for the time, user, type of content, name of content, type, target, permissions added, and count, for the last 24 hours.

**Content Moved.** Shows an aggregation table of content moved with columns for the time, user, type of content, and target folder location, for the last 24 hours.


### Library Content - Created/Deleted/Moved/Copied

See information about content management actions performed to Library content (scheduled searches, dashboards, folders). The dashboard provides information about actions such as content deletion, content moved, and content copied.

<img src={useBaseUrl('img/integrations/sumo-apps/audit-library-content-created-deleted-moved-copied-updated.png')} alt="test" />

**Content Created.** Shows an aggregation table of library content created with columns for the time, user, type of content, name of content, and folder location, for the last 24 hours.

**Content Deleted.** Shows an aggregation table of library content deleted with columns for the time, user, type of content, name of content, and source folder, for the last 24 hours.

**Content Moved.** Shows an aggregation table of library content moved with columns for the time, user, type of content, name of content, and location of target folder, for the last 24 hours.

**Content Created by Users.** Displays the number of library content created by each user on a pie chart for the last 24 hours.

**Content Deleted by Users.** Displays the number of library content deleted by each user on a pie chart for the last 24 hours.

**Content Copied.** Shows an aggregation table of library content copied with columns for the time, user, type of content, name of content, location of target folder, and name of the copied content, for the last 24 hours.

**Content Created Over Time.** Displays the number of library content created by each user on a column chart for the last 24 hours.

**Content Deleted Over Time.** Displays the number of library content deleted by each user on a column chart for the last 24 hours.

**Content Updated.** Shows an aggregation table of library content updated with columns for the time, user, type of content, name of content, old name of the content, old description of the content, new name of the content, new description of the content, and count, for the last 24 hours.

**Outlier - Content Created.** Shows any outliers from the standard deviations in library content created on a line chart with the threshold for the last 24 hours.  

**Outlier - Deleted Content.** Shows any outliers from the standard deviations in library content deleted on a line chart with the threshold for the last 24 hours.  


### Library Content - Imported/Exported/Installed/Shared Publicly

See information about Library Content (searches, dashboards/reports, and folders) that has been shared, exported, or imported.

<img src={useBaseUrl('img/integrations/sumo-apps/audit-library-content-imported-exported.png')} alt="test" />

**Content Shared with Public Users.** Shows an aggregation table of library content shared with public users with columns for the time, user, type of content, name of content, and level of visibility, for the last 24 hours.

**Content Exported.** Shows an aggregation table of library content exported with columns for the time, user, type of content, and name of content, for the last 24 hours.

**Content Imported.** Shows an aggregation table of library content imported with columns for the time, user, type of content, name of content, and location of target folder, for the last 24 hours.

**Content Un-shared from Public Users.** Shows an aggregation table of library content un-shared from public users with columns for the time, user, type of content, name of the content, and count, for the last 24 hours.

**Content Exported breakdown by Users.** Displays the number of library content exported by each user on a pie chart for the last 24 hours.

**Outlier - Content Exported.** Shows any outliers from the standard deviations in library content exported on a line chart with the threshold for the last 24 hours.

**Frequently Shared Content.** Displays the number of frequently shared library content by each user on a pie chart for the last 24 hours.

**Content Exported Over Time.** Show the number of library content exported by users on a column chart for the last 24 hours.

**Application Installed by Users.** Shows an aggregation table of applications installed by users with columns for the time, user, app name, and count, for the last 24 hours.


### Library Content - Monitors

See monitors usage based on users working with monitors, deletions, and notifications.

<img src={useBaseUrl('img/integrations/sumo-apps/audit-Library-Content-Monitors.png')} alt="test" />

**Top 20 Popular Monitors**. Displays the top 20 monitors with the highest activity in the selected time range, based on audit events.

**Top 20 Users Working With Monitors**. Shows the top 20 users generating the most monitor-related activity in the selected time period.

**Monitors Deleted**. Displays monitor deletion events with timestamp, user, and source IP address for audit tracking.

**Monitors with Notifications**. Lists monitors that have active notification configurations, including the notification type and frequency of activity.


### User Activity - Login and Credentials

See information on user activities, including modifying or resetting passwords, modifying preferences, and logging in or out.

<img src={useBaseUrl('img/integrations/sumo-apps/audit-user-activity-login-and-credentials.png')} alt="test" />

**Last Successful Login (UTC).** Displays an aggregation table of the last successful login per user, including the host and UTC event time for the last 24 hours.

**Logged-In User Locations.** Performs a geo lookup query and displays the location and number of logged-in users on a map of the world for the last 24 hours.

**Successful User Login Attempts.** Counts the number of successful user login attempt events and displays them in a column chart on a timeline of days for the last week.

**Password Modification Attempts.** Counts the number of password modification attempt events and displays them in a column chart on a timeline of days for the last month.

**Password Reset Attempts.** Counts the number of password reset attempt events and displays them in a column chart on a timeline of days for the last month.


### User Activity - Scheduled Search

See information on user activity pertaining to scheduled searches or scheduled search events (Start, Finish, Create, Delete, Update, Timeout, Skip, Suspend, Unsuspend).

<img src={useBaseUrl('img/integrations/sumo-apps/Audit-User-Activity-Scheduled-Search.png')} alt="test" />

**Scheduled Search Started.** Counts the number of successfully started scheduled searches events and displays them in a column chart on a timeline for the last 24 hours.

**Scheduled Search Completed.** Counts the number of scheduled searches completed in either start or failure events and displays them in a stacked column chart on a timeline for the last 24 hours.

**Distinct Users Executing Scheduled Searches.** Counts the number of distinct users executing scheduled searches and displays them in a column chart on a timeline for the last 24 hours.

**Scheduled Search Operations.** Displays the overall scheduled search operation events in an area chart on a timeline for the last week.

**Finished with Errors.** Counts the number of scheduled searches that finished with errors and displays the number in a single value chart for the last 24 hours.

**Timed-out.** Counts the number of scheduled searches that have timed out and displays them in a single value chart for the last 24 hours.

**Skipped.** Counts the number of scheduled searches that were skipped and displays them as a single value chart for the last 24 hours.

**Suspended.** Counts the number of scheduled searches that were suspended and displays them as a single value chart for the last 24 hours.

**Recent Scheduled Search Errors.** Displays scheduled search errors in an aggregation table with information on the search time, name, search ID, user, action, and status for the last hour.

**Top 10 Scheduled Searches with Errors.** Shows the top 10 scheduled searches with errors, including the search name, ID, user, and count for the last 24 hours.

**Suspended Searches.** Displays scheduled searches that have been suspended with information on the time, name, ID, and user for the last 24 hours.


### Scheduled Search - Triggered Summary

See information on scheduled searches that have been triggered, along with details on related alerts and Webhooks.

<img src={useBaseUrl('img/integrations/sumo-apps/audit-ScheduleSearch-Triggered-Summary.png')} alt="test" />

**Count of Scheduled Searches Triggered**. A listing of scheduled searches that have been triggered and their saved search names.

**Counts and Types of Scheduled Searches Triggered per Day**. The number of scheduled searches that are triggered on a daily basis, broken down by type.

**TimeCompare Count of All Alerts Triggered**. A comparison over time of the alerts triggered by scheduled searches.

**Alerts Fired Over Time**. Trends over time of the alerts fired as a result of scheduled searches.

**Top Webhook Destinations**. A listing of the top Webhook destinations and their respective counts.

**Non-200 Status Codes by Name**. Details for non-200 status code results for Webhooks with saved search names and their respective counts.

**Count of Status Codes for Webhooks**. A listing of status codes for Webhooks and their respective counts.


### Mobot usage overview

See Mobot interactions, unique users, top users, interface usage breakdown and trend, recent prompts, geolocation of Mobot interactions, and interactions from malicious IP addresses. Use the **interface**, **user_email**, and **status** filters at the top of the dashboard to narrow the results.

<img src={useBaseUrl('img/integrations/sumo-apps/audit-mobot-usage-overview.png')} alt="Mobot Usage Overview dashboard" width="800" />

**Mobot Interactions.** Counts the total number of Mobot interactions and displays the number in a single value chart for the last 24 hours.

**Unique Users.** Counts the number of distinct users who interacted with Mobot and displays the number in a single value chart for the last 24 hours.

**Top 10 Users by Interactions.** Shows an aggregation table of the 10 users with the most Mobot interactions, with columns for the user email and number of interactions, for the last 24 hours.

**Interface Usage Breakdown (UI vs MCP vs API).** Displays the number of Mobot interactions by interface on a pie chart for the last 24 hours.

**Interface Usage Trend.** Shows the number of Mobot interactions by interface in a stacked column chart on a timeline of hours for the last 24 hours.

**Recent Prompts.** Shows an aggregation table of the 10 most recent Mobot prompts, with columns for the time, prompt, user email, interface, and frequency, for the last 24 hours.

**Geolocation of Mobot Interactions.** Performs a geo lookup query and displays the location and number of Mobot interactions on a map of the world for the last 24 hours.

**Threat Count.** Counts the Mobot interactions that originate from IP addresses flagged as malicious by threat intelligence and displays the number in a single value chart for the last 24 hours.

**Threat Details.** Shows an aggregation table of Mobot interactions from malicious IP addresses, with columns for the IP address, malicious confidence, actor, label name, and threat count, for the last 24 hours.

## Create monitors for the Sumo Logic Audit app

import CreateMonitors from '../../reuse/apps/create-monitors.md';

<CreateMonitors/>

### Audit app alerts

| Name                                                   | Description                                                                                                | Alert Condition | Recover Condition |
|:-------------------------------------------------------|:-----------------------------------------------------------------------------------------------------------|:----------------|:------------------|
| `Log Ingest Throttling`                                | This alert is triggered when logs are throttled for a 15 minute window.                                         | Count >= 1      | Count < 1         |
| `Metric Ingest Throttling`                             | This alert is triggered when metrics are throttled for a 15 minute window.                                      | Count >= 1      | Count < 1         |
| `Monitor Deleted Alert`                                | This alert is triggered whenever a monitor is deleted.                                                     | Count >= 1      | Count < 1         |
| `High number of password modification or resets Alert` | This alert is triggered when multiple password resets or modifications are detected in a small time frame. | Count > 5       | Count < = 5       |
| `High 4XX and 5XX Errors`                              | This alert is triggered when high 4XX/5XX errors are detected.                                             | Count > 20      | Count < = 20      |


## Upgrade/Downgrade the Sumo Logic Audit app (optional)

import AppUpdate from '../../reuse/apps/app-update.md';

<AppUpdate/>

## Uninstalling the Sumo Logic Audit app (optional)

import AppUninstall from '../../reuse/apps/app-uninstall.md';

<AppUninstall/>