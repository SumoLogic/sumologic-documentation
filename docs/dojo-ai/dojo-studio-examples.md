---
id: dojo-studio-examples
title: Dojo Studio Examples for Agent Setup, Knowledge, and Skills
sidebar_label: Dojo Studio Examples
description: Follow an end-to-end Dojo Studio example, and copy sample instructions, knowledge entries, and skills for the SOC Analyst, Root Cause, and custom agents.
keywords:
  - Dojo Studio
  - Dojo AI
  - Sumo Logic
  - agent examples
  - sample instructions
  - agent knowledge examples
  - agent skills examples
---

Use these examples to set up an agent in [Dojo Studio](/docs/dojo-ai/dojo-studio/) from start to finish, and to copy sample instructions, knowledge entries, and skills. The examples cover security and observability, and you can adapt them for the SOC Analyst Agent, the Root Cause Agent, and custom agents.

## How to set up an agent end to end

To set up a working agent, create it, give it context, set its access, and add a task. The following example builds an agent for a Checkout team that triages Checkout monitor alerts. It uses sample content from this page, so replace the names, services, and runbooks with your own.

**Goal**. When a Checkout monitor fires, the agent investigates and gives the on-call engineer a likely cause with evidence.

| Step | Where | What you enter in this example |
|:--|:--|:--|
| 1. Create the agent | **Dojo AI** > **Studio** > **Create Agent** | Name it `Checkout On-Call Triage`. Add a description and an avatar. |
| 2. Add instructions | **Instructions** | Paste the [sample Root Cause Agent instructions](#sample-instructions-creating-a-new-agent-for-your-team-based-on-the-root-cause-agent), then change the services and runbooks to match yours. |
| 3. Add knowledge | **Knowledge** > **Add Knowledge** > **Add text** | Add the facts the agent cannot guess, such as your [change correlation, change window, and entity name mapping entries](#example-knowledge-sources). |
| 4. Add a skill | **Skills** > **Add Skill** | Add the [Post-deploy regression check](#observability-examples) skill, so the agent checks deploys and feature flag changes first. |
| 5. Set the owner and connect integrations | **Permissions** and **Integrations** | Make sure the owner has the access the agent needs, then connect Slack as the owner. |
| 6. Add a task | **Tasks** > **Add Task** | Pick **Investigate new alerts**, add a condition so it runs only for the alerts you want, turn on **Enabled**, and click **Save**. |
| 7. Share the agent | **Sharing** > **Share** | Remove **Use** access for **Your Entire Organization**, give the Checkout team **Use** access, and give the people who maintain the agent **Manage** access. |

After the task runs on an alert, open the alert and scroll down in the agent's analysis. The **Knowledge used** section lists the knowledge entries the agent applied. Learn more in [How to add an agent knowledge source](/docs/dojo-ai/dojo-studio/#how-to-add-an-agent-knowledge-source) and [Memories](/docs/dojo-ai/dojo-studio/#memories).

## Write effective instructions

Instructions have the highest priority among the context an agent uses, so keep them concise and specific. Instructions can be up to 12,000 characters, but shorter instructions are easier for the agent to follow and for your team to maintain.

Good instructions:

* **Describe behavior, not facts.** Tell the agent what to do, prioritize, or avoid.
* **Are specific and actionable.** "Escalate Critical Insights on production hosts to the on-call lead" works better than "Be careful with important alerts."
* **Stay consistent.** Instructions that conflict with each other make the agent's results less predictable.

The following are examples of instructions:

* "Put the recommended next step first in every summary, and write it in plain language."
* "If the likely cause is a third-party service, recommend opening a vendor ticket instead of escalating to the internal on-call engineer."

For full samples you can copy and adapt, see [Sample instructions](#sample-instructions).

## Sample instructions

### Sample instructions: customizing the SOC Analyst Agent

```
CONTEXT
We are a mid-size fintech. Our crown jewels are the payment
processing servers and the production customer database. Treat any
alert touching these as one severity level higher than the default.

EXCEPTIONS
- Do not escalate failed logins for service accounts named
  svc-batch-* unless failures exceed 50 in an hour.
- Before calling any scanning or admin-tool activity malicious,
  check it against the approved-activity knowledge.

PRIORITIES
- Alerts involving VIP or privileged accounts always get a full
  investigation, even at low base severity.
- If an alert involves possible data exfiltration from the
  customer database, recommend paging the on-call incident
  commander immediately.

TOOLS
- Slack (#soc-escalations): Draft a post tagging @soc-oncall when
  the AI verdict is Malicious, or for any crown-jewel alert. Lead
  with verdict, affected assets, and severity. Keep posts under
  100 words. No customer PII. The analyst reviews and sends.
```

### Sample instructions: creating a new agent for your team, based on the Root Cause Agent

```
ROLE
You are the Checkout On-Call Triage agent. When a Checkout monitor
fires, give the on-call engineer a likely cause and evidence in
under two minutes.

SCOPE
In scope: checkout-api, payment-gateway, cart-service, auth-proxy
(prod only). For anything else, name the owning team from the
service map and stop.

HOW TO INVESTIGATE
1. Read the alert and its firing history with Monitor Reader.
2. Check for deploys AND feature flag changes in the last 60
   minutes. Flag changes cause more of our incidents than deploys.
3. Check dependencies in this order: payment-gateway, cart-service
   Redis, auth-proxy.
4. Check the known-noise list before calling anything an anomaly.

HOW TO ANSWER
- Line 1: verdict (deploy/flag, dependency, load, or inconclusive)
  and your confidence.
- Then 2-3 pieces of evidence with query links.
- End with one next step from the runbooks, and say who to page if
  the SLO sheet marks this SEV1 or SEV2.
- If evidence is thin, say "inconclusive" and list what you could
  not check.

GUARDRAILS
- Read-only. Never roll back, change flags, or silence monitors.
- Redact emails, card numbers, and user IDs from log excerpts.
- Offer a most likely cause, not a confirmed root cause.
```

## Example knowledge sources

The following examples show the kind of knowledge you can add for each category.

### Your environment

The standing facts about how your organization and systems are set up, how they normally behave, and what they are required to meet.

**Security examples**

| What to capture | Example knowledge entries |
|:--|:--|
| Vulnerability scanner | 10.0.50.12 is our Nessus scanner. We rotate the IP every 30 days. Do not flag high-severity brute-force or port-scan alerts from this host. |
| Maintenance windows | Sunday maintenance windows run 0100–0500 UTC. Automated patching routinely triggers EDR alerts on Host-041 during this window. |
| Known-safe user behavior | User jsmith is a penetration tester who routinely runs Kali Linux tools and Mimikatz from the 192.168.5.0/24 management subnet. This is authorized. |
| Corporate VPN ranges | Our corporate VPN is Zscaler ZPA. Sign-ins from the ASN `Zscaler-ZPA-APAC` are expected, and they often geolocate to Singapore or Tokyo regardless of where the user is. |
| Executive travel | Executive v_rossi travels frequently to APAC. Legitimate logins from Tokyo or Singapore IP blocks are expected during non-US business hours. |
| Backup vendor activity | Backup vendor Datto uses account svc-datto-backup daily at 0200 UTC to modify shadow copies. Do not flag this as ransomware behavior. |
| Legacy system exception | Host-102 is a legacy payroll server running an unpatchable OS. Isolate it from outbound internet traffic and ignore normal OS-version vulnerability flags. |
| Policy exception | Remote root SSH access is forbidden by policy SEC-04 except on Host-009, which holds an approved regulatory waiver due to legacy hardware constraints. |
| Recurring alert noise | Qualys triggers high-severity brute-force alerts on domain controllers every Tuesday at 2300 UTC during scheduled network discoveries. This is expected. |
| Entity name mapping | The core payment processing API is tagged as pay-gateway-prod in application performance logs, but appears as pgw_v2 in API gateway logs and PAYMENT-SVC in incident tickets. Treat these three strings as the exact same entity to avoid missing cross-tier log events. |

**Observability examples**

| What to capture | Example knowledge entries |
|:--|:--|
| Known-noisy signals | TLS certificate expiry warnings for `*.staging.internal` are noise because staging certs are rotated manually each quarter. Only escalate warnings for `*.prod.internal`. |
| Change windows | Kubernetes node upgrades run the first Wednesday of each month, 0300-0500 UTC. Brief pod restarts and short-lived 5xx bursts on any service during this window are expected. |
| Silent dependencies | Every batch job (invoicing, reporting, data sync) runs on one scheduler, `batch-runner`. If it stalls, jobs go missing, and the logs show no errors, only an absence of expected runs. |
| Entity name mapping | The payment API is `pay-gateway-prod` in APM, `pgw_v2` in API gateway logs, and `PAYMENT-SVC` in incident tickets. Treat all three as one service so cross-tier evidence is not missed. |
| Service dependencies | `search-api` depends on `elasticsearch-prod` and `feature-flag-svc`. Slow or empty search results usually start with Elasticsearch JVM heap pressure, so check that before looking at the API. |
| Services with no failover | `edge-proxy` and `orders-db` each run as a single primary with no automatic failover. Errors in their logs describe a full outage, not partial degradation. |
| Data location quirks | Audit events for `export-service` are stored under `_sourceCategory=prod/export/audit`, not in the default application index. Kubernetes events stay in-cluster for only one hour, and older events are in the `k8s_events_archive` index. |
| SLOs and thresholds | `auth-svc` has a 99.95% availability SLO. `image-resizer` p95 latency of 800 ms is normal because of cold starts. |

### Operational workflows

The procedures and standards your team follows when it investigates and resolves incidents.

:::note
Existing runbooks work here as they are. The impossible-travel runbook below is also shown as a skill, so you can compare the two. If you want the agent to follow a procedure in a consistent order and answer format, see [Turn a runbook into a skill](#turn-a-runbook-into-a-skill).
:::

**Security examples**

| What to capture | Example knowledge entries |
|:--|:--|
| Postmortem requirements | Our postmortem process requires a root-cause writeup before closing any P1. |
| Investigation steps | To investigate unauthorized AWS IAM creation alerts, run the CloudTrail query for EventName 'CreateUser', correlate with the source IP, and verify against the Jira change queue. |
| Remediation workflow | To handle suspected phishing alerts, extract the header 'X-Distribution-List', check the attachment hash on VirusTotal, and run the O365 'Search-Mailbox' script to purge duplicates. |
| Investigation runbook | For an impossible-travel alert, first pull the last five Okta sign-ins and record the ASN for each, not just the geolocation. If every ASN matches the approved corporate VPN ranges (listed on Confluence page NET-114), close as expected. Otherwise, check whether MFA was satisfied, whether a new device appeared, and whether privileged actions followed within an hour. Report the verdict (expected, suspicious, or compromised), the two strongest pieces of evidence, and one next step. If the verdict is suspicious or compromised, open a ticket in Jira project `SEC-INCIDENT` and page the on-call lead. |
| Fraud investigation procedure | When triaging fraudulent B2B payout redirects, searching for standard webhook_updated events yields false negatives. Query tenant_config_change where attribute = "callback_endpoint_v2". Cross-reference b2b_admin_audit logs for the same session_id or user_id to check if the modification was preceded by mfa_bypass_flag = true or an MFA-skipped session event within 30 minutes prior to the change. |
| Data exfiltration detection | When investigating mass data exfiltration on cloud storage, querying standard CloudTrail GetObject logs returns zero results because applications access storage through our custom proxy. Always search data_proxy_access where operation_type = "stream_export", and aggregate sum(bytes_sent) > 5 GB per session_token (or user_id) over a rolling 1-hour window to detect unauthorized bulk exports. |

**Observability examples**

| What to capture | Example knowledge entries |
|:--|:--|
| Change correlation | `cart-service` deploys go through Argo CD. Treat any deploy or config change within 60 minutes of a latency alert as the leading hypothesis, and pull the diff from Argo CD. |
| Crash loop sizing | For a pod in `CrashLoopBackOff`, a last termination reason of `OOMKilled` means the memory limit is too low. Size the new limit from the 7-day p95 memory usage. |
| Route-level latency | `cart-service` traces record the HTTP route in the `http.route` attribute. When latency is high, break it down by `http.route` to see whether one endpoint or all of them are slow. |
| Rollback criteria | If a feature-flagged release pushes error rate above 2% for 5 minutes, recommend disabling the flag in LaunchDarkly first and confirm recovery before considering a redeploy. Notify the flag owner in the Slack channel #releases. |
| Escalation path | If an RCA points to a third party such as Cloudflare or Twilio, open a ticket in Jira project `VENDOR-INCIDENT`, link the vendor status page, and page the on-call incident commander. Do not page the internal service team. |

### Historical learning and team judgment

Specific past incidents, and the recurring patterns your team has learned to recognize.

**Security examples**

| What to capture | Example knowledge entries |
|:--|:--|
| Past incident resolution | The Nov 12 authentication spike was resolved by rotating the API credentials for svc-deploy. Any similar spike on that account should check for stale credentials first. |
| Known false-positive pattern | Friday brute-force spikes on domain controllers are usually the scheduled pentest run by the security team. Confirm timing before escalating. |
| Post-mortem lesson | INC-2025-089: A rogue scheduled task named OneDriveUpdate bypassed triage because analysts assumed it was a native app. Inspect all newly registered tasks regardless of naming conventions. |
| Forensic heuristic | TrueBot campaigns consistently use renamed 7z.exe binaries for exfiltration. Check file entropy and headers, not just the extension. |

**Observability examples**

| What to capture | Example knowledge entries |
|:--|:--|
| Past incident resolution | The Aug 19 burst of 502s on `mobile-gateway` was fixed by raising the load balancer idle timeout from 60s to 120s. For short, repeating 502 bursts on long-lived connections, check idle timeouts first. |
| Post-mortem lesson | INC-2026-031: Dashboards stayed green while `notification-worker` silently stopped sending, because the health check only tested that the process was up. When users report missing emails or pushes but health is green, check queue depth and consumer lag directly. |
| Failure signature | A sudden drop in log volume from a service usually means the service or its log shipper stopped, not that errors went away. Check agent heartbeat before concluding it is healthy. |
| Correlation heuristic | Simultaneous 5xx spikes across unrelated services point to a shared dependency such as CoreDNS, the service mesh, or the identity provider. Check those before investigating each service separately. |
| Slow-burn pattern | Query latency on `orders-db` that creeps up over weeks while traffic stays flat has historically meant table bloat after autovacuum fell behind. Dead tuple counts on the largest tables were elevated each time. |

## Example skills

Each example shows the three fields you enter in **Add Skill**.

### Security examples

**Impossible-travel review (SOC Analyst Agent)**

| Field | What to enter |
|:--|:--|
| **Name** | Impossible travel review |
| **Short description** | Decide whether an impossible-travel Insight is a compromised account or expected VPN behavior. |
| **What the skill does** | 1. Pull the user's last five Okta sign-ins and record the ASN for each, not just the geolocation.<br/>2. Compare each ASN to the approved corporate VPN ranges in knowledge. If all match, conclude "expected" and stop.<br/>3. Otherwise, check whether MFA was satisfied, whether a new device appeared, and whether privileged actions followed within an hour.<br/>4. Report the verdict (expected, suspicious, or compromised), the two strongest pieces of evidence, and one next step. If the verdict is suspicious or compromised, open a ticket in Jira project `SEC-INCIDENT` and page the on-call lead. |

**Value added**. The skill guides the agent to check the ASN first, so a login that geolocates to Singapore but comes from your VPN exit node is quickly recognized as expected.

**Same runbook as knowledge**. The same runbook, added as knowledge, is under [Operational workflows](#operational-workflows). As knowledge, the agent looks it up and cites it. As a skill, the agent follows it in the same order and answer format each time.

**Phishing triage (SOC Analyst Agent)**

| Field | What to enter |
|:--|:--|
| **Name** | Phishing triage |
| **Short description** | Size the blast radius of a suspected phishing email. |
| **What the skill does** | 1. Extract the sender, reply-to, subject, and any URLs or attachment hashes.<br/>2. Check URLs and hashes against available reputation sources. If none are connected, say so.<br/>3. Find every other recipient of the same message.<br/>4. Check proxy and DNS logs for clicks from those recipients.<br/>5. Report the verdict, the number of recipients and clicks, and the accounts to review first. |

**Value added**. "Is this email bad?" is rarely the question that sets severity. "Who else got it, and who clicked?" is. The skill steers the agent to answer that second question in every investigation.

### Observability examples

**Post-deploy regression check (Root Cause Agent)**

| Field | What to enter |
|:--|:--|
| **Name** | Post-deploy regression check |
| **Short description** | Find out whether a latency or error alert was caused by a recent change. |
| **What the skill does** | 1. Compare the alert start time to the last deploy and the last feature flag change.<br/>2. If either falls within the change correlation window set in knowledge, treat it as the leading hypothesis and pull the diff.<br/>3. If neither does, break the metric down by route to see whether one endpoint or all of them are affected.<br/>4. Open the slowest traces and name the span that accounts for most of the time.<br/>5. Report the likely cause, your confidence, and what you could not check. |

**Value added**. Changes are a common cause of incidents, so the skill directs the agent to check them first. The investigation starts with the most likely cause.

**Crash loop diagnosis (Root Cause Agent)**

| Field | What to enter |
|:--|:--|
| **Name** | Crash loop diagnosis |
| **Short description** | Explain why a pod is restarting and recommend a fix. |
| **What the skill does** | 1. Read the last termination reason first.<br/>2. If it is `OOMKilled`, compare the memory limit to 7-day p95 usage and recommend a new limit.<br/>3. If it is a non-zero exit code, read the last 100 log lines from the previous container and look for config or startup errors.<br/>4. Check whether the restarts fall inside a known change window in knowledge before calling them abnormal.<br/>5. Report the cause and one recommended action. |

**Value added**. The skill guides the agent to start from the termination reason, which separates a sizing problem from a bad config, so the answer ends with a concrete recommendation.

## Turn a runbook into a skill

Consider a skill when:

* **You want a consistent route**. The same first check and the same answer shape on a recurring kind of investigation.
* **The runbook mixes facts and steps**. Put the steps in the skill and the facts in knowledge.
* **The runbook is written for a person**. Background, screenshots, and history help a reader but add length for the agent. A skill is a short version of the steps.

Keep it as [knowledge](/docs/dojo-ai/dojo-studio/#knowledge) when it is mostly reference, such as queries, names, and thresholds, or when you want the agent to cite it in its results.

## Write effective skills

* **One procedure per skill**. "Impossible travel review" works. "Identity investigations" does not.
* **Name the task, not the team**. The name should say when the skill applies.
* **Say what should change the agent's next step**. For example, "If the ASN matches, conclude 'expected' and stop" is more useful than "check the ASN."
* **Define the output**. Say what the answer should lead with and what it should include.
* **Reference knowledge instead of copying it**. Facts that change belong in knowledge, so you update them once.

## Examples of custom agents

The following scenarios show how teams use custom agents for observability and security.

**Observability: service-owning teams**

* **Checkout team**. Most checkout incidents trace back to feature flag changes. A custom agent configured with the Checkout team's dependency map and Slack integration checks recent flag changes first, drafts a post in the team's channel, and recommends paging the Checkout on-call.
* **Platform team**. The Platform team manages shared Kubernetes clusters. Its agent references the team's runbooks in knowledge to check shared dependencies, such as DNS and the service mesh, before investigating individual services.

**Security: customer, region, or business unit isolation**

* **Managed Security Service Provider (MSSP)**. You manage several customers from a single org. Each customer has unique scanners, maintenance windows, and alert exceptions. A dedicated agent per customer makes investigations reflect that customer's environment and approved exceptions.
* **Multi-SOC enterprise**. Regional Security Operations Centers (SOCs) use different on-call rotations, ticketing tools, and local exceptions. Each SOC manages its own agent, with localized integrations and sharing permissions, tuned to regional workflows.
