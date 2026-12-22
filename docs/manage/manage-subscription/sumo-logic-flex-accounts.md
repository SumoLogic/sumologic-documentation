---
id: sumo-logic-flex-accounts
title: Sumo Logic Flex Accounts
sidebar_label: Flex Accounts
description: View information on Sumo Logic Flex Accounts and intuitively monitor usage and manage account costs.
keywords:
  - flex account
  - flex credits
  - account overview
  - subscription
---

import useBaseUrl from '@docusaurus/useBaseUrl';
import AccountCredit from '../../reuse/account-credit.md';

Sumo Logic Flex accounts are credit-based subscription plans, Free, Trial, Essentials, and Enterprise Suite Flex, that let any size organization track and manage usage with a single, flexible unit of measure. A credit tracks use, whether data ingested (GB) and scanned, storage, or metrics, throughout a contract period. Credits can be used as needed for your desired purpose, so you can carefully manage your account.

:::note
For Flex accounts, credits will be consumed on the basis of log data volume scanned.
:::

This page provides information on our available Flex Credits account types and how to monitor and manage your account.

## Flex account types​

You can select from Free, Trial, or Enterprise Suite Flex accounts.

### Free

<!-- are these numbers still accurate? -->

Free accounts give you access to most Sumo Logic features, with a credit allocation of 1.25 credits a day. Credits can be used for logs, metrics, and traces, in any combination that meets your needs. The retention period for logs is 7 days. Free accounts allow up to 3 users.

:::note
[Data Management](/docs/manage/users-roles/roles/role-capabilities/#data-management) is not available for Free accounts.
:::

### Trial

<!-- are these numbers still accurate? -->

Trial accounts allow you to try all of Sumo Logic's advanced features to understand how Sumo Logic will fit within your organization before you buy. It includes a credit allocation to support a daily data volume limit of 1 GB per day providing approximately 500GB of search data volume daily or 15TB of search volume, 20 users, and 30 days of data retention. If you use up the credits allocated for the trial period before the period ends, Sumo Logic’s [standard throttling mechanism](/docs/manage/ingestion-volume/log-ingestion/#log-throttling) will be applied to your log ingest.

Trials are limited to 30 days. If you need to extend your trial period, contact our sales team to inquire about a Proof of Concept (PoC).

### Essentials

Essentials accounts scale to meet your growing needs for user licenses, data retention, and volume options. The Essentials plan includes options tailored to various needs:

* **Troubleshoot**. Foundational log analysis and troubleshooting.
* **Collaborate**. Advanced team collaboration features.
* **Orchestrate**. Designed for organizations requiring robust workflows and automation.

For details on upgrading to an Essentials plan or higher, see [Upgrade a Sumo Logic Flex Account](/docs/manage/manage-subscription/upgrade-account/upgrade-sumo-logic-flex-account). Essentials accounts can be upgraded to Enterprise Suite Flex accounts anytime.

### Enterprise Suite Flex

Enterprise Suite Flex accounts are optimized to address the most advanced data insight challenges. Enterprise Suite accounts include all of Sumo Logic’s industry-leading capabilities.

[Ingest Budgets](/docs/manage/ingestion-volume/ingest-budgets), which are only available for Enterprise Suite Flex accounts, control the capacity of daily log ingestion volume sent to Sumo Logic from collectors. For tips on how to monitor and limit the data you're sending to Sumo Logic, see [Log Ingestion](/docs/manage/ingestion-volume/log-ingestion/).

## How do features compare by plan type?​

The following table provides a summary list of key features by Flex package accounts.

| Feature | Free | Trial | Essentials | Enterprise Suite Flex |
|:------- | :--- | :---- | :------------- | :------------- |
| Advanced Span Analytics |  | &#10003; | | &#10003; |
| Anomaly Alerting |  | &#10003; | | &#10003; |
| Alerting Integrations (Slack, PagerDuty, ServiceNow, and so on) | &#10003; | &#10003; | &#10003; | &#10003; |
| Alert Response | &#10003; | &#10003; | &#10003; | &#10003; |
| Anomaly Detection |  | &#10003; | | &#10003; |
| Anomaly Rules |  | | | &#10003; |
| APM and Distributed Tracing |  | &#10003; | &#10003; | &#10003; |
| Application Observability | &#10003; | &#10003; | &#10003; | &#10003; |
| Audit Index | &#10003; | &#10003; | &#10003; | &#10003; |
| Automated Log-level Detection |  | | | &#10003; |
| Automated Playbooks | &#10003; | &#10003; | &#10003; | &#10003; |
| Automated Remediation |  | &#10003; | | &#10003; |
| Automation Service (playbooks for Insight enrichment, notifications, and containment actions) | &#10003; | &#10003; | &#10003; | &#10003; |
| AWS CloudTrail and Amazon Guard Duty Threat Benchmarking | | &#10003; | | &#10003; |
| Case Manager | |  | | &#10003; |
| Cloud Infrastructure Security |  | &#10003; | | &#10003; |
| Cloud Log Management | &#10003; | &#10003; | &#10003; | &#10003; |
| Cloud SIEM |  |  | | Activation required* |
| Cloud Security Posture Monitoring |  | &#10003; | | &#10003; |
| Cloud SOAR |  |  | | Activation required* |
| Collector Management API | &#10003; | &#10003; | &#10003; | &#10003; |
| Compliance and Audit Logging |  | &#10003; | | &#10003; |
| Customizable Dashboards | &#10003; | &#10003; | &#10003; | &#10003; |
| Data Forwarding | | &#10003; | &#10003; | &#10003; |
| Data Volume Index | | &#10003; | &#10003; | &#10003; |
| Enterprise Audit and Logging Dashboards |  | &#10003; | | &#10003; |
| Entity Normalization |  | &#10003; | |&#10003; |
| Entity Relationship Graph |  | | | &#10003; |
| Entity Timeline |  |  | | &#10003; |
| Field Extraction | &#10003; | &#10003; | &#10003; | &#10003; |
| Geo IP Lookups | | &#10003; | | &#10003; |
| Global Intelligence Service apps |  |  | | &#10003; |
| Historical and Live Streaming Dashboards | &#10003; | &#10003; | &#10003; | &#10003; |
| Ingest Budgets |  | &#10003; | | &#10003; |
| Insight Global Confidence Scores |  |  | | &#10003; |
| Insight Rules Engine (including 900+ out-of-the-box rules) |  |  | | &#10003; |
| Insight Trainer |  |  | | &#10003; |
| Kubernetes Observability | &#10003; | &#10003; | &#10003; | &#10003; |
| Live Tail for Streaming Logs | &#10003; | &#10003; | &#10003; | &#10003; |
| LogReduce®, LogCompare, and LogExplain | &#10003; | &#10003; | &#10003; | &#10003; |
| Log Data Continuous Volume | &#10003; | &#10003; | &#10003; |  |
| Log Data Frequent Tier Volume | | &#10003; | &#10003; |  |
| Log Data storage  | &#10003; | &#10003; | &#10003; | &#10003; |
| Log Search and Visualizations | &#10003; | &#10003; | | &#10003; |
| Log Search API |  |  | | &#10003; |
| Lookup Tables |  | &#10003; | &#10003; | &#10003; |
| Management APIs | &#10003; | &#10003; | &#10003; | &#10003; |
| Metrics | &#10003; | &#10003; | &#10003; | &#10003; |
| Metrics based SLOs |  | | |&#10003; |
| Metrics data retention | &#10003; | &#10003; | &#10003; | &#10003; |
| Metrics Predict Operators |  |  | |&#10003; |
| Metrics volume | &#10003; | &#10003; | &#10003; | &#10003; |
| MITRE ATT&CK Coverage Explorer |  | | | &#10003; |
| Monitors | &#10003; | &#10003; | &#10003; | &#10003; |
| Multi-Cloud Observability (AWS, Azure GCP) | &#10003; | &#10003; | &#10003; | &#10003; |
| OTel Data Onboarding | &#10003; | &#10003; | &#10003; | &#10003; |
| OTel for K8s Logs and Events |  |  | |&#10003; |
| Partitions | &#10003; | &#10003; | &#10003; | &#10003; |
| PCI Compliance Apps and Dashboards for Audit Readiness | | &#10003; | | &#10003; |
| Playbooks (including complete Sumo Logic playbook catalog) |  |  | | &#10003; |
| Predictive Analytics and Outlier Detection | &#10003; | &#10003; | &#10003; | &#10003; |
| Progressive Automation |  |  | | &#10003; |
| Real User Monitoring (RUM) |  | &#10003; | &#10003; |&#10003; |
| Reliability Management (SLIs/SLOs) |  | | |&#10003; |
| Risk Assessment |  | &#10003; | |&#10003; |
| Scheduled Alert Muting | |  | |&#10003; |
| Scheduled Views | &#10003; | &#10003; | &#10003; | &#10003; |
| Service Maps |  | &#10003; | |&#10003; |
| Single sign-on (SSO) with SAML | &#10003; | &#10003; | &#10003; | &#10003; |
| Software Development Optimization | &#10003; | &#10003; | &#10003; | &#10003; |
| Sumo Logic Apps | &#10003; | &#10003; | &#10003; | &#10003; |
| Support | &#10003; | &#10003; | &#10003; | &#10003; |
| Threat Intelligence |  | &#10003; | &#10003; | Cloud SIEM required** |
| Traces | &#10003;<br/>Up to 1.5GB per day* | &#10003;<br/>Up to 5GB per day | &#10003;<br/>5GB per day| &#10003;<br/>Up to 5GB per day |
| Scan Budget |  |  | | &#10003; |
| Organization Usage Limits | &#10003; | &#10003; | &#10003; | &#10003; |
| User and Role APIs | &#10003; | &#10003; | &#10003; | <br/>Up to 5GB per day |
| War Room | |  | | &#10003; |

\* Contact your account manager to customize your account to meet your organization's needs.

\*\* The **Threat Intelligence** tab is available only to Cloud SIEM users. Without Cloud SIEM, you will not see this menu option, but can still use Sumo Logic's global threat intelligence feeds in log searches. See [Find Threats with Log Queries](/docs/security/threat-intelligence/find-threats/).

## Account overview

:::info Required permissions
- To view this tab, your role must include the [View Account Overview](/docs/manage/users-roles/roles/role-capabilities#data-management) role capability. 
- To view, create, and manage the **Create Usage Alerts**, you must have the [Manage Monitors](/docs/manage/users-roles/roles/role-capabilities/#alerting) role capability.
:::

The **Account Overview** tab provides a detailed view of your Sumo Logic account, including organization details, subscription type, contract periods, credit usage, live dashboards, and real-time alerts. Account owners can also reassign the Account Owner role from this page.

To access the **Account Overview** tab:  
* **[New UI](/docs/get-started/sumo-logic-ui)**. Navigate to **Administration > Account > Account Overview**, or use the search bar at the top of the screen and enter **Account Overview**.
* **[Classic UI](/docs/get-started/sumo-logic-ui-classic)**. Navigate to **Administration > Account > Account Overview**.  

<img src={useBaseUrl('/img/manage/account/account-usage-fields-flex.png')} alt="flex-account-overview-credits" style={{border:'1px solid gray'}} width="800"/>  

### Key features  

* Review credit usage by categories and types.  
* Track credit consumption against plan baselines over time (day, week, or month).  
* Visualize usage with line or column charts.  
* Download usage reports or CSV files.  
* Hover over charts for detailed data insights.  
* Usage data updates frequently to reflect near real-time account status, while storage usage updates daily and may take up to 24 hours to appear.
* Create alerts for 70% and 90% credit breach.

### Organization information panel  

* **Organization**. Displays your organization’s name and hexadecimal ID.  
* **Plan**. Shows your subscription type (for example, Trial, Enterprise Suite Flex).  
* **Contract period**. Lists the start and end dates of your contract.  
* **Credit blocks in Contract**. If your account has more than one active credit block, shows the number of blocks. See [What are credit blocks?](#what-are-credit-blocks) for details. Accounts with a single credit block do not show this field.
* **Live Dashboard Panels and Real-Time Alerts Count**. Displays the count of live dashboards and real-time alerts.
* **Create Usage Alert**. Click this button to create a monitor that sends a warning alert when 70% of credits are used and a critical alert when 90% of credits are used. This opens the **New Monitor** pane with a prefilled query. In the **Trigger Type** section, select the alert severity you want to configure, **Warning** or **Critical**, based on the percentage of credits consumed. You can then add your preferred notification channels, such as email, Slack, or webhooks, and save the monitor to create the alert. For more customization, refer to [Create a New Monitor](/docs/alerts/monitors/create-monitor/#step-1-set-trigger-conditions).


### Total credit usage panel  

* **Credits Used**. Shows total and percentage used since the start of the contract.  
* **Credits Remaining**. Displays remaining credits and percentage consumed.  
* **Total Credits Usage breakdown**. Includes consumed contract and promotional credits.

If your account has a single credit block, this panel shows the total and percentage of credits consumed for that block. If your account has more than one credit block, such as Promotional Credit Block - 1, Paid Credit Block - 1, and Paid Credit Block - 2, this panel shows the combined total and percentage across all blocks. Hover over the bar to see the amount of credits consumed by each individual credit block.

### Usage forecast panel

The usage forecast gives you an opportunity to see the potential end of the current credits and an estimate on when those credits will end.

* **Upgrade Plan**. Links to the upgrade account page to request an account upgrade.  
* **Forecasted use**. Predicts credit usage by the end of the contract period.  
* **Credits exhaustion**. Displays the expected depletion date based on usage trends.  
* **Dynamic forecast**. Allows you to view usage predictions based on 7, 30, or 90-day trends.

### Details of credit usage panel  

This panel provides analytics to monitor and compare usage against contract capacity - graphs and tables showing credit usage by data tiers, storage, and services. It includes:  
* **Usage Categories**.
   * **Flex Scan Upfront**. Reserved log search volume.  
   * **Flex Scan Metered**. Log search volume beyond reserved capacity.  
   * **Flex Storage**. Credits used for log storage.  
   * **Tracing Ingest**. Credits used for tracing.  
   * **Cloud SIEM Ingest**. Credits used for logs in Cloud SIEM.  
   * **Metrics Ingest**. Credits used for metrics.  
   * **Promotional Categories**. See [What are promotional credits?](#what-are-promotional-credits).  
* **Usage % Change**. Highlights changes in usage over selected time intervals.  
* Track credit consumption against the plan’s baseline usage.  
* Drill into specific time intervals (day, week, or month) for granular insights.  
* Visualize consumption using line or column time series charts.  
* Hover over charts for detailed information.  
* Download usage reports or credit usage data as CSV files.  

If your account has more than one credit block, a **Viewing** dropdown appears in this panel. Use it to switch between combined usage (all blocks combined) and an individual credit block, to see usage broken out by product variable for that block. Downloaded usage reports also include a separate line per product variable for each credit block. <br/><img src={useBaseUrl('img/manage/account/viewing-dropdown.png')} alt="Viewing dropdown for individual credit blocks" style={{border: '1px solid gray'}} width="300" />

:::info
If your account has a single credit block, the **Viewing** dropdown does not appear, and downloaded usage reports are unchanged.
:::

#### What are promotional credits?

There are times when Sumo Logic promotes services and consumables through the provision of promotional credits. Promotional credits are non-transferrable and auto-expire at the end of the promotion period. In other words, if the promotional credits are not used within the promotion period, they do not carry over. They are of a "use it or lose it" nature. Promotional credits are specific to a promotion and cannot be used for any service. The criteria, including promotion period, are listed in your contract. Promotional credit consumption is calculated separately from the credits you paid for in your contract period. Promotional credits are utilized as the priority credit for the specified credit variable.

For example: If you have 10,000 promotional credits for "Metrics" in a 100,000-credit contract, the first 10,000 credits for Metrics will use promotional credits before switching to paid credits.  

To filter and focus on promotional credits:  
* Deselect all other usage categories.  
* Refine further by deselecting specific credit types (for example, Continuous Ingest, Storage).  

#### What are credit blocks?

If you purchase additional credits mid-subscription at a different burn rate, Sumo Logic creates a separate credit block for the new credits so your existing credits keep burning at their original rate instead of being repriced. Older credit blocks are consumed before newer ones.

#### Drilling into usage data  

* Use the **View By** dropdown to switch between day, week, or month intervals.  
* Toggle usage categories on/off using checkboxes in the **Usage Details** panel.  
* Drag your cursor over graph intervals to analyze specific data.  
* Use the Pan feature (magnifying glass icon) to scroll through data.  
* Hover over chart sections for detailed information.  

<img src={useBaseUrl('/img/manage/account/account-overview-flex.png')} alt="Account overview Flex" style={{border:'1px solid gray'}} width="800"/>  

<img src={useBaseUrl('/img/manage/subscriptions/flex-usage-categories.png')} alt="Flex usage categories" style={{border:'1px solid gray'}} width="800"/>

## FAQ

### What are the Sumo Logic Flex account types?

Sumo Logic offers four Flex account types: Free, Trial, Essentials, and Enterprise Suite Flex. Each provides a different credit allocation, feature set, and retention period.

### How are Flex credits consumed?

For Flex accounts, credits are consumed based on log data volume scanned, along with storage, metrics, and tracing usage, rather than data ingested.

### Where can I monitor my Flex credit usage?

Use the **Account Overview** tab (**Administration > Account > Account Overview**) to review credit usage by category, track consumption against your plan baseline, and set up usage alerts at 70% and 90% credit thresholds.

### Can I upgrade a Free or Trial Flex account?

Yes. Essentials accounts can upgrade to Enterprise Suite Flex at any time, and you can request an upgrade from any account type through [Upgrade a Sumo Logic Flex Account](/docs/manage/manage-subscription/upgrade-account/upgrade-sumo-logic-flex-account).

### Do promotional credits carry over if you do not use them?

No. Promotional credits are non-transferable and auto-expire at the end of the promotion period. If you do not use them within that period, they do not carry over to the next one.
