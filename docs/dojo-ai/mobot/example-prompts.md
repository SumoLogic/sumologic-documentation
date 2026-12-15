---
id: example-prompts
title: Mobot Example Prompts
sidebar_label: Mobot Example Prompts ✨
description: A library of example prompts for Sumo Logic's Mobot, covering security and observability investigations, platform administration, and how-to questions.
keywords:
  - mobot
  - example prompts
  - dojoai
  - log analysis
  - natural language queries
---

import useBaseUrl from '@docusaurus/useBaseUrl';

<img src={useBaseUrl('img/icons/operations/mobot.png')} alt="Mobot icon" width="45"/>

Use these prompts as starting points. After Mobot responds, refine the result through follow-up questions. For examples of complete multi-turn conversations, see [Example end-to-end conversation](/docs/dojo-ai/mobot/about#example-end-to-end-conversation) in the Mobot documentation.

:::note
Keyword searches are case-sensitive.
:::

## Sumo Logic how-to questions

* `What is Mobot?`
* `How do I configure OpenTelemetry for my service?`
* `How do I add a Collector for AWS CloudTrail?`
* `What's the difference between a scheduled search and a real-time alert?`
* `Why isn't my Collector sending data?`
* `What are the API endpoints for Sumo Logic?`

## Security investigations

* `Look into any unusual login attempts from yesterday.`
* `Are there any signs of data exfiltration in our environment today?`
* `Have any IP addresses or domains in my logs been flagged by threat intelligence?`
* `Check this file hash against threat intel`
* `Count logs by action and sort the results.`
   * Follow up with `Filter results where action contains Malicious.`
* `Count logs by action, URL, and user.`
   * Follow up with `Sort the results and filter where action contains Malicious.`
* `Analyze the risk and severity of network activity.`
   * Follow up with `Identify the top application categories accessed.`

### Cloud and identity threats

* `Someone may have compromised an AWS IAM account. Can you tell me what they did and how far they got?`
* `Are there any signs of credential stuffing or brute force against our cloud accounts right now?`
* `Are there any users, hosts, or services exhibiting unusual patterns of activity in the last 24 hours that deviate significantly from their historical baseline?`
* `Did anyone access or exfiltrate data from our S3 buckets recently that looks unusual?`
* `GuardDuty fired an alert. How serious is it and what's the full story behind it?`

### Network, perimeter, and endpoint

* `Is there any lateral movement happening inside our network right now?`
* `Several external IPs are showing up repeatedly in our logs, are they malicious?`
* `Are there any signs of reconnaissance or scanning activity against our infrastructure?`
* `Something suspicious is running on one of our Linux hosts, can you figure out what it is and whether it's a threat?`
* `Are any of our Windows systems showing signs of credential harvesting or keychain access?`
* `Has anyone been running unusual commands or escalating privileges on our Kubernetes nodes?`

### Kubernetes and container security

* `Are there any containers in our cluster running with dangerous privileges or misconfigurations?`
* `Did anyone create or modify cluster-admin bindings recently, and should I be worried?`
* `Our Kubernetes security posture feels off. What are the most critical misconfigurations we have right now?`

### Identity, access, and threat hunting

* `A Duo MFA authentication came from a suspicious location. Is this account compromised?`
* `Are there any service accounts or IAM roles with more permissions than they should have?`
* `Has anyone been creating new IAM users or access keys in the last 24 hours?`
* `I want to hunt for signs of the ZeroLogon exploit in our environment. Has anyone tried it?`
* `Are there any signs of a supply chain or insider threat in our recent activity?`
* `What's the most suspicious thing that happened in our AWS environment this week?`
* `Walk me through everything that happened in our environment in the last 24 hours that could be security-relevant.`

## Observability investigations

* `Are there any error spikes in the last 15 minutes? Investigate the cause.`
* `Show me services with the highest error rates in the last hour.`
* `Analyze latency anomalies or slow requests in the last hour.`
* `Find any services where latency has degraded more than 50% compared to last week.`
* `Are there any timeouts or connection failures in the last hour?`
* `Calculate 95th percentile latency by service and API.`
* `Find any pods that have been restarting repeatedly in the last hour.`
* `Which services have the highest request volume right now?`
* `Show me upstream services that spiked in errors right before a downstream service degraded.`

### API and compute

* `Our API Gateway latency spiked in the last hour. What's causing it and which endpoints are affected?`
* `Are any of our pods crash-looping, and why?`
* `Something seems wrong with our RDS database. How long has it been degraded and what's the impact?`

### Services and deployments

* `Our ECS services are throwing errors. Can you trace it back to the root cause?`
* `A deployment went out an hour ago and things feel off. Did it break anything?`
* `Are there any GCP Cloud Functions failing silently that we should know about?`

### App and service health

* `Our application has been slow all morning but no alerts fired. Can you find out why?`
* `Which of our services has the highest error rate right now and what's driving it?`
* `What's the most concerning thing happening in our infrastructure right now?`

## Data volume

The Data Volume Skill requires the [Data Volume Index](/docs/manage/ingestion-volume/data-volume-index/) to be enabled.

* `How much data did I ingest last week?`
* `What are my top 10 source categories by volume?`
* `Show me daily ingest trends for the last 30 days.`
* `How much is going to the Infrequent tier?`
* `Which collector is ingesting the most?`
* `What's my metrics data points usage?`
* `How much tracing data did I ingest yesterday?`
* `Compare my ingest volume this week versus last week.`

## Platform administration

* `What data sources are available?`
* `Have any Collectors gone silent in the last few hours?`
* `Show me the users who scanned the most data last week.`

## Dashboard panel creation

* `Add a panel showing request count by geo location on a map.`
* `Create a line chart showing API latency spikes for the checkout service over the last 3 hours.`
* `Add a panel showing error rate by service as a bar chart.`
* `Create a single value panel showing total failed logins today.`
* `Add a heatmap panel showing response time distribution by endpoint.`
* `Add a panel showing top 10 source IPs by request count to the Network Overview dashboard.`
* `Create a dashboard with a panel for error rate, a panel for request latency, and a panel for top status codes.`

For more information, see [Create Dashboard Panels with Mobot](/docs/dashboards/create-panel-with-mobot).

## Monitor creation

* `Alert me when the payment-service query has more than 20 errors in a 5-minute window.`
* `Create a monitor that notifies me by email when login failures exceed 100 in 10 minutes.`
* `Change the trigger threshold from 20 to 15 and the time window to 7 minutes.`

For more information, see [Create a Monitor with Mobot](/docs/alerts/monitors/create-monitor-with-mobot).

## Playbook creation

* `Create a playbook that creates tickets and sends notifications.`
* `Create a playbook that sends a Slack message to #security-alerts when a new Critical insight is created.`
* `Build a playbook to enrich an insight's IP entities with VirusTotal and add the results as a comment.`
* `Add a step to this playbook that posts to Slack before the Jira ticket is created.`
* `Change the notification channel in this playbook from Email to Microsoft Teams.`
* `Update this playbook to use the Jira Cloud integration instead of Jira V2.`
* `Summarize what this playbook does, step by step.`
* `What integrations does this playbook use, and what does each step do?`
* `Explain what would happen if this playbook ran on a Critical insight right now.`

For more information, see [Create Playbooks with Mobot](/docs/platform-services/automation-service/playbooks/create-playbooks-with-mobot).

## Rule creation

* `Create a match rule that fires when a user logs in from a country they haven't logged in from before.`
* `Create a threshold rule that fires when a single IP address has 10 failed logins within 5 minutes.`
* `Create a chain rule that detects a failed login followed by a successful login from the same user within 10 minutes.`
* `Create a rule that detects when an AWS IAM user creates a new access key for another user.`
* `Create a High severity rule that detects PowerShell running with an encoded command.`
* `Change the severity of this rule from Medium to High.`
* `Update this rule's expression to exclude service accounts.`
* `Increase the threshold in this rule from 10 to 20 and the time window to 15 minutes.`
* `Summarize what this rule detects, step by step.`

For more information, see [Create Rules with Mobot](/docs/cse/rules/create-rules-with-mobot/).

## Advanced prompt patterns

After you are comfortable with the basic prompts, use these patterns to get more from Mobot. They work best when your org has well-organized saved content, such as dashboards, searches, and monitors, because Mobot can use that content as context. For the best results, assign Mobot a role such as security architect or platform administrator, give it full context about the task, and specify the output you want, such as an executive summary or a ranked table.

### Prompt architect

Ask Mobot to write or refine a prompt for a specific task. Mobot can review existing content in your org, such as a dashboard, and turn it into a reusable prompt.

* `Review the searches in the Network Overview dashboard and write a standalone prompt that a security analyst could use to report on risky network activity.`
* `Help me improve this prompt: "Tell me about errors." I want a report on the top five error sources in the last 24 hours, with suggested fixes.`
* `Start with the searches in the dashboard named Checkout Service Health, then write a reusable prompt that analyzes their results and summarizes them in a table.`

### Profile a new log source

Use Mobot to understand an unfamiliar log source before you build content for it.

* `Profile the logs in the source category prod/okta. Sample recent events and identify the key fields.`
* `Which collector and partition handle prod/okta, and how is the data collected?`
* `What dashboards, searches, and monitors already use the prod/okta source category?`

### Business impact evaluation

Ask Mobot to review your saved content and search activity and report on how your org uses Sumo Logic.

Prompts about search activity require the [Search Audit Index](/docs/manage/security/audit-indexes/search-audit-index/), which is not enabled by default.

* `Review our dashboards, monitors, and scheduled searches. Group them into use case themes, and describe what each theme monitors and which data sources it uses.`
* `Analyze search activity from the last 7 days. Which teams and applications drive the most usage, and what telemetry do they depend on? Write the results as an executive report.`

### Training lab creation

Build training content from your own log data and search practices.

The second prompt requires the [Search Audit Index](/docs/manage/security/audit-indexes/search-audit-index/), which is not enabled by default.

* `Create a hands-on training lab for new analysts using our AWS CloudTrail logs. Include step-by-step exercises and follow query best practices.`
* `Review the queries other users run against our AWS CloudTrail logs and the metadata standards we use. Write a beginner guide to scoping and writing effective searches.`

### Optimize billable scans

Find the searches that drive your billable scan costs and reduce them. Which scans are billable depends on your account type, so include whether you use Flex or tiered pricing in your prompt.

These prompts require the [Search Audit Index](/docs/manage/security/audit-indexes/search-audit-index/), which is not enabled by default.

* `Which users had the most billable scan volume in the last 7 days, and what is driving those scans?`
* `For the top scanning users, find searches that cover many partitions, scan long time ranges, or repeat through automation. Recommend how to reduce the scan for each.`

### Audit Cloud SIEM detection coverage

Surface gaps in your detection rules.

* `Act as a security architect. Audit our Cloud SIEM detection coverage. Map the telemetry we ingest to categories such as endpoint, identity, and cloud audit, and identify gaps in rule coverage.`
* `Which log sources do we ingest into Sumo Logic but do not send to Cloud SIEM?`
* `Which telemetry categories have records in Cloud SIEM but no rules generating signals or insights?`