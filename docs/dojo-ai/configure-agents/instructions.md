---
id: instructions
title: Agent Instructions
sidebar_label: Instructions
description: Add instructions that tell a Dojo AI agent how your team works, and copy sample instructions for the SOC Analyst Agent and a custom Root Cause based agent.
keywords:
  - agent instructions
  - Dojo Studio
  - Dojo AI
  - sample instructions
---

import useBaseUrl from '@docusaurus/useBaseUrl';

Instructions tell an agent how your team works, such as escalation paths, conventions, and what to avoid. The agent follows your instructions on every run. Sumo Logic also gives each agent built-in instructions, including safety guardrails. These are always applied and are not shown or editable.

:::note
Account administrators and users with manage access to the agent can add instructions.
:::

To add instructions:

1. Open the agent's settings and click **Instructions**.
1. In **Additional instructions**, enter your guidance.
1. **Save** your changes.

<img src={useBaseUrl('img/dojo-ai/dojo-studio/instructions.png')} alt="Instructions page showing the Additional instructions text box with a sample rule" style={{border: '1px solid gray'}} width="800" />

For guidance on writing instructions and for full samples, see [Write effective instructions](/docs/dojo-ai/configure-agents/instructions#write-effective-instructions) and [Sample instructions](/docs/dojo-ai/configure-agents/instructions#sample-instructions).

## Instructions and knowledge

Use instructions for behavior, and use [knowledge](/docs/dojo-ai/configure-agents/knowledge) for reference material. To decide where something belongs, ask whether it changes how the agent behaves or gives the agent something to look up. For a procedure you want the agent to follow the same way each time, use a [skill](/docs/dojo-ai/configure-agents/skills). The table in [Agent context](/docs/dojo-ai/dojo-studio#agent-context) compares all three.

## Write effective instructions

Instructions have the highest priority among the context an agent uses, so keep them concise and specific. Instructions can be up to 12,000 characters, but shorter instructions are easier for the agent to follow and for your team to maintain.

Good instructions:

* **Describe behavior, not facts.** Tell the agent what to do, prioritize, or avoid.
* **Are specific and actionable.** "Escalate Critical Insights on production hosts to the on-call lead" works better than "Be careful with important alerts."
* **Stay consistent.** Instructions that conflict with each other make the agent's results less predictable.

The following are examples of instructions:

* "Put the recommended next step first in every summary, and write it in plain language."
* "If the likely cause is a third-party service, recommend opening a vendor ticket instead of escalating to the internal on-call engineer."

For full samples you can copy and adapt, see [Sample instructions](/docs/dojo-ai/configure-agents/instructions#sample-instructions).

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

## FAQ

### What is the difference between instructions and knowledge?

Instructions are rules for how an agent behaves, such as priorities, escalation paths, and what to avoid, and they apply on every run. Knowledge is reference material the agent looks up at investigation time, such as runbooks, approved scanners, and maintenance windows, and the agent cites the entries it uses. For a procedure the agent should follow the same way each time, see [What is the difference between knowledge and skills?](/docs/dojo-ai/configure-agents/skills#what-is-the-difference-between-knowledge-and-skills).

## Additional resources

* [Configure agents in Dojo Studio](/docs/dojo-ai/dojo-studio). Learn how an agent works and how to set one up.
* [Knowledge](/docs/dojo-ai/configure-agents/knowledge). Give the agent facts to look up.
* [Skills](/docs/dojo-ai/configure-agents/skills). Package a procedure the agent follows each time.
