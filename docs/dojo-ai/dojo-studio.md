---
id: dojo-studio
title: Dojo Studio
sidebar_label: Configure Agents in Dojo Studio ✨
description: Use Dojo Studio to create and configure Sumo Logic agents, including their instructions, knowledge, memories, access, integrations, and tasks.
keywords:
  - Dojo Studio
  - Dojo AI
  - SOC Analyst Agent
  - Root Cause Agent
  - custom agents
  - agent instructions
  - agent knowledge
---

import useBaseUrl from '@docusaurus/useBaseUrl';

Dojo Studio is the part of Sumo Logic Dojo AI where you create, configure, and manage the AI agents that work as teammates on your team. To open it, go to **Dojo AI** > **Studio**. Each agent runs the tasks you give it, such as investigating observability alerts and Cloud SIEM Insights. Sumo Logic provides two agents, the SOC Analyst Agent and the Root Cause Agent, and you can also create your own [custom agent](/docs/dojo-ai/configure-agents/custom-agents), which is in public preview.

DojoAI is on by default. If an administrator has turned off **AI features** in [Feature Management](/docs/dojo-ai/about/#feature-management), Dojo Studio and all agents are unavailable until it's turned back on. Your agent settings are preserved while it's off.

In Dojo Studio, you set up each agent's identity, context, access, and operations. Tune how it works with your own instructions, knowledge, and integrations, and add tasks as its responsibilities grow.

<img src={useBaseUrl('img/dojo-ai/dojo-studio/studio.png')} alt="Dojo Studio page showing the SOC Analyst Agent and Root Cause Agent cards" style={{border: '1px solid gray'}} width="800" />

## How an agent works

An agent has four parts, which you set up in Dojo Studio:

| Part | What it does | Settings |
|:--|:--|:--|
| **Identity** | Who the agent is, and whether it is on. | [General settings](#general-settings) |
| **Context** | What the agent knows and how it works. | [Instructions](/docs/dojo-ai/configure-agents/instructions), [Knowledge](/docs/dojo-ai/configure-agents/knowledge), [Memories](/docs/dojo-ai/configure-agents/memories), [Skills](/docs/dojo-ai/configure-agents/skills) |
| **Access** | Who can use or manage the agent, and what it can reach. | [Permissions](/docs/dojo-ai/configure-agents/access#permissions), [Sharing](/docs/dojo-ai/configure-agents/access#sharing), [Integrations](/docs/dojo-ai/configure-agents/integrations) |
| **Operations** | When the agent runs, and how much. | [Tasks](/docs/dojo-ai/configure-agents/tasks), [Volume and overage](/docs/dojo-ai/configure-agents/tasks#volume-and-overage) (SOC Analyst Agent only) |

Together, these decide how an agent investigates. Its tasks decide when it runs, its context shapes what it does, and its access limits what it can reach.

To set up an agent, work through the parts in this order:

1. [Create or choose an agent](#types-of-agents).
1. Give it context: [instructions](/docs/dojo-ai/configure-agents/instructions), [knowledge](/docs/dojo-ai/configure-agents/knowledge), and [skills](/docs/dojo-ai/configure-agents/skills).
1. Set its access: [owner](/docs/dojo-ai/configure-agents/access#permissions), [sharing](/docs/dojo-ai/configure-agents/access#sharing), and [integrations](/docs/dojo-ai/configure-agents/integrations).
1. Add a [task](/docs/dojo-ai/configure-agents/tasks) so it runs on the alerts or Insights you choose.

## Types of agents

Sumo Logic provides two agents, and you can create your own:

* **SOC Analyst Agent**. Investigates and triages security signals, such as Cloud SIEM Insights, and recommends next steps.
* **Root Cause Agent**. Investigates observability alerts and delivers an evidence-backed root cause.
* **Custom agents**. Agents you build for your own team's work, in public preview. You can start from scratch or from a template, and you can edit the name, description, and avatar. Learn more in [Custom agents](/docs/dojo-ai/configure-agents/custom-agents).

You can configure how each Sumo Logic-provided agent works, but you cannot change its name, description, or avatar.

## Open an agent's settings

To open an agent's settings:

1. Go to **Dojo AI** > **Studio**.
1. Click an agent, such as **SOC Analyst Agent** or **Root Cause Agent**.

The settings page shows the agent's **Status**, **Owner**, and **Publisher** at the top. The left navigation groups the settings by the four parts in [How an agent works](#how-an-agent-works).

## General settings

The **General** page shows the agent's basic profile information, visible to your team. For any agent, Sumo Logic-provided or custom, you can change the following settings:

* **Enabled**. Turns the agent on or off. A disabled agent stops chatting and running its tasks. Its settings and activity history are preserved.
* **Memory**. Controls whether the agent uses and adds [memories](/docs/dojo-ai/configure-agents/memories). When off, the agent does not use or add memories. Existing memories are kept.

For Sumo Logic-provided agents, the name, description, and avatar are set by Sumo Logic and cannot be edited. For custom agents, you can edit them.

<img src={useBaseUrl('img/dojo-ai/dojo-studio/general.png')} alt="General settings page for the SOC Analyst Agent showing the Enabled and Memory toggles" style={{border: '1px solid gray'}} width="800" />

## Agent context

Context is what an agent knows and how it works. Instructions, knowledge, memories, and skills together make up an agent's context, and the agent uses it on each run to tailor its work to your environment and your team's practices.

Use this table to decide where to put something:

| | [Instructions](/docs/dojo-ai/configure-agents/instructions) | [Knowledge](/docs/dojo-ai/configure-agents/knowledge) | [Skills](/docs/dojo-ai/configure-agents/skills) |
|:--|:--|:--|:--|
| **Answers** | How should the agent behave? | What should the agent know? | How does the agent do this task? |
| **Applies** | Every run. | Retrieved at investigation time. | When relevant to the investigation. |
| **Cited in results** | No. | Yes. | No. |
| **Example** | "Lead every summary with the recommended next step." | "10.0.50.12 is our vulnerability scanner." | The steps to review an impossible-travel Insight. |

Memories are different: the agent writes them itself from its runs and your feedback. See [Memories](/docs/dojo-ai/configure-agents/memories).

## Example: set up an agent end to end

To set up a working agent, create it, give it context, set its access, and add a task. The following example builds an agent for a Checkout team that triages Checkout monitor alerts. Replace the names, services, and runbooks with your own.

**Goal**. When a Checkout monitor fires, the agent investigates and gives the on-call engineer a likely cause with evidence.

| Step | Where | What you enter in this example |
|:--|:--|:--|
| 1. Create the agent | **Dojo AI** > **Studio** > **Create Agent** | Name it `Checkout On-Call Triage`. Add a description and an avatar. Learn more in [Custom agents](/docs/dojo-ai/configure-agents/custom-agents). |
| 2. Add instructions | **Instructions** | Paste the [sample Root Cause Agent instructions](/docs/dojo-ai/configure-agents/instructions#sample-instructions-creating-a-new-agent-for-your-team-based-on-the-root-cause-agent), then change the services and runbooks to match yours. |
| 3. Add knowledge | **Knowledge** > **Add Knowledge** > **Add text** | Add the facts the agent cannot guess, such as your [change correlation, change window, and entity name mapping entries](/docs/dojo-ai/configure-agents/knowledge#example-knowledge-sources). |
| 4. Add a skill | **Skills** > **Add Skill** | Add the [Post-deploy regression check](/docs/dojo-ai/configure-agents/skills#observability-examples) skill, so the agent checks deploys and feature flag changes first. |
| 5. Set the owner and connect integrations | **Permissions** and **Integrations** | Make sure the owner has the access the agent needs, then connect Slack as the owner. Learn more in [Permissions](/docs/dojo-ai/configure-agents/access#permissions) and [Integrations](/docs/dojo-ai/configure-agents/integrations). |
| 6. Add a task | **Tasks** > **Add Task** | Pick **Investigate new alerts**, add a condition so it runs only for the alerts you want, turn on **Enabled**, and click **Save**. Learn more in [Tasks](/docs/dojo-ai/configure-agents/tasks). |
| 7. Share the agent | **Sharing** > **Share** | Remove **Use** access for **Your Entire Organization**, give the Checkout team **Use** access, and give the people who maintain the agent **Manage** access. Learn more in [Sharing](/docs/dojo-ai/configure-agents/access#sharing). |

After the task runs on an alert, open the alert and scroll down in the agent's analysis. The **Knowledge used** section lists the knowledge entries the agent applied. Learn more in [How to add an agent knowledge source](/docs/dojo-ai/configure-agents/knowledge#how-to-add-an-agent-knowledge-source) and [Memories](/docs/dojo-ai/configure-agents/memories).

## SOC Analyst settings in Dojo Studio

The SOC Analyst Agent settings you previously managed in Cloud SIEM are moving to Dojo Studio:

* **SOC Analyst Settings link**. Clicking **SOC Analyst Settings** on the **Insights** page now takes you to the SOC Analyst Agent in Dojo Studio.
* **Triggers, volume, and overage**. Your current settings migrate to [Tasks](/docs/dojo-ai/configure-agents/tasks) and [Volume and overage](/docs/dojo-ai/configure-agents/tasks#volume-and-overage).
* **Enable or disable the agent**. The separate **SOC Analyst Agent** toggle in **Feature Management** is gone. Turn the agent on or off with the **Enabled** setting in [General settings](#general-settings). The agent is available only while **AI features** is on. If you had turned off the SOC Analyst Agent before, it stays off.
* **Permissions**. Users with the Administrator role or the Manage SOC Analyst Settings capability get Manage access to the SOC Analyst Agent in Dojo Studio. By default, all users with the View CSE capability get Use access.

## Free tier and limits

Dojo Studio is free. You can create, configure, and share agents at no charge. Agent usage is governed by limits based on the task type, and each agent has configuration limits.

### Agent usage by task type

| Task type | What counts as usage | How it is governed |
|:--|:--|:--|
| Investigations | Alerts and Cloud SIEM Insights that an agent investigates, whether automatically or manually. | A daily allowance, with overage drawing from your credit pool. See [Volume and overage](/docs/dojo-ai/configure-agents/tasks#volume-and-overage). |
| Prompts | Prompts you send to agents in Mobot. | Daily free prompts, or the shared DojoAI Credits pool. See [DojoAI Credits](/docs/dojo-ai/about/#dojoai-credits). |

### Agent configuration limits

| Item | Limit |
|:--|:--|
| Custom agents per org | 1,000 |
| Knowledge sources per agent | 50 |
| Skills per agent | 50 |
| Tasks per agent | 10 |
| Integrations per agent | No limit |
| Size of one knowledge file | 10 MB |

## FAQ

### Is Dojo Studio free?

Yes. Creating and configuring agents in Dojo Studio is free. Agent usage, such as investigations and prompts, is governed by limits. See [Free tier and limits](#free-tier-and-limits).

### How many custom agents can I create?

Your org can have up to 1,000 custom agents. Each agent can have up to 50 knowledge sources, 50 skills, and 10 tasks, and there is no limit on integrations. See [Agent configuration limits](#agent-configuration-limits).

## Additional resources

* [SOC Analyst Agent](/docs/dojo-ai/agents/soc-analyst-agent/). The agent that knowledge extends.
* [Mobot](/docs/dojo-ai/mobot). The conversational interface for Sumo Logic's AI agents.
* [AI and Machine Learning with Sumo Logic](/docs/dojo-ai). How the SOC Analyst Agent fits alongside Mobot, the Sumo Logic MCP server, and Sumo Logic's classical machine learning capabilities.
