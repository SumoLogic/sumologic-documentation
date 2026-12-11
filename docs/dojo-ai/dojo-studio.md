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

Dojo Studio is the part of Sumo Logic Dojo AI where you create, configure, and manage the AI agents that work as teammates on your team. To open it, go to **Dojo AI** > **Studio**. Each agent runs the tasks you give it, such as investigating observability alerts and Cloud SIEM Insights. Sumo Logic provides two agents, the SOC Analyst Agent and the Root Cause Agent, and you can also create your own [custom agent](#custom-agents), which is in public preview.

DojoAI is on by default. If an administrator has turned off **AI features** in [Feature Management](/docs/dojo-ai/about/#feature-management), these capabilities are unavailable until it's turned back on.

In Dojo Studio, you set up each agent's identity, context, access, and operations. Tune how it works with your own instructions, knowledge, and integrations, and add tasks as its responsibilities grow.

<img src={useBaseUrl('img/dojo-ai/dojo-studio/studio.png')} alt="Dojo Studio page showing the SOC Analyst Agent and Root Cause Agent cards" style={{border: '1px solid gray'}} width="800" />

## How an agent works

An agent has four parts, which you set up in Dojo Studio:

| Part | What it does | Settings |
|:--|:--|:--|
| **Identity** | Who the agent is, and whether it is on. | [General](#general-settings) |
| **Context** | What the agent knows and how it works. | [Instructions](#instructions), [Knowledge](#knowledge), [Memories](#memories), [Skills](#skills) |
| **Access** | Who can use or manage the agent, and what it can reach. | [Permissions](#permissions), [Sharing](#sharing), [Integrations](#integrations) |
| **Operations** | When the agent runs, and how much. | [Tasks](#tasks), [Volume & Overage](#volume-and-overage) (SOC Analyst Agent only) |

Together, these decide how an agent investigates. Its tasks decide when it runs, its context shapes what it does, and its access limits what it can reach.

To set up an agent, work through the parts in this order:

1. [Create or choose an agent](#types-of-agents).
1. [Give it context](#agent-context): instructions, knowledge, and skills.
1. [Set its access](#agent-access): owner, sharing, and integrations.
1. [Add a task](#agent-operations) so it runs on the alerts or Insights you choose.

## Types of agents

### Sumo Logic-provided agents

Sumo Logic provides two agents:

* **SOC Analyst Agent**. Investigates and triages security signals, such as Cloud SIEM Insights, and recommends next steps.
* **Root Cause Agent**. Investigates observability alerts and delivers an evidence-backed root cause.

You can configure how each agent works, but you cannot change its name, description, or avatar. Select an agent in Dojo Studio to open its settings.

### Custom agents

:::info
Custom agents are in public preview.
:::

Custom agents are agents you build for your own team's work, alongside the Sumo Logic-provided SOC Analyst Agent and Root Cause Agent. For example, you might create an agent that triages alerts for one service or follows your team's escalation process. You can start from scratch or from an existing template. To decide whether you need one, see [When to create a custom agent](#when-to-create-a-custom-agent). For example scenarios, see [Examples of custom agents](/docs/dojo-ai/dojo-studio-examples/#examples-of-custom-agents).

Like the Sumo Logic-provided agents, a custom agent has its own instructions, knowledge, memories, skills, integrations, tasks, permissions, and sharing settings. Unlike them, you can also edit its name, description, and avatar.

#### Use a custom agent

To talk to a custom agent, open Mobot anywhere in the Sumo Logic UI, then select the agent from the agent selector dropdown menu at the top of the conversation. The selector lists the agents you have access to, including custom agents. It works the same way wherever you open Mobot. Learn more in [Mobot](/docs/dojo-ai/mobot).

#### When to create a custom agent

Create a custom agent when a team, business unit, or customer environment needs an agent dedicated to its own domain and access boundaries.

If you only want an existing agent to handle additional workloads, such as monitoring more alerts or posting to another channel, update that agent's [tasks](#tasks) or [integrations](#integrations) instead.

A custom agent is a good fit when:

* **Your team owns a specific domain**. When a team manages distinct services or customer environments with dedicated runbooks, escalation paths, and triage criteria, a custom agent works from those rules rather than generic defaults.
* **Your team needs independent control**. A team can update its agent's instructions, knowledge, skills, and integrations as practices evolve, without coordinating changes with other teams that share a Sumo Logic-provided agent.
* **Investigations benefit from focused memory**. Agents automatically retain memories from past runs. Keeping runs scoped to one domain keeps learned patterns relevant to that team's systems instead of mixing them with unrelated workloads.
* **You need isolated data and tool access**. Separate customers, regions, or business units often need strict boundaries around what an agent knows and can access. Each custom agent has its own knowledge, memories, and integrations, and runs automated investigations with its owner's Sumo Logic role permissions. For how permissions work in interactive chats, see [Permissions](#permissions).

#### Roles and permissions

By default, everyone in your org can create custom agents. To control who can create them, an administrator can turn on the **Dojo AI role-based access** setting in **Administration** > **Feature Management**.<br/><img src={useBaseUrl('img/dojo-ai/dojo-studio/feature-management.png')} alt="Feature Management page with the Dojo AI role-based access feature enabled" style={{border: '1px solid gray'}} width="800" />

The setting is a toggle with two states:

* **Off (default)**. Everyone in your org can create agents.
* **On**. You need the **Administer Dojo AI** capability to create a custom agent. You can find it under **Users and Roles** > **DojoAI**.<br/><img src={useBaseUrl('img/dojo-ai/dojo-studio/administer-dojo-ai-role.png')} alt="Create New Role panel with the Administer Dojo AI capability selected under Dojo AI" style={{border: '1px solid gray'}} width="548" />

#### Create a custom agent

1. Go to **Dojo AI** > **Studio** > **Create Agent**.
1. Add a name, description, and avatar image. Optionally, start from an existing template.<br/><img src={useBaseUrl('img/dojo-ai/dojo-studio/create-agent.png')} alt="Create Agent dialog with Name, Description, optional Template, and Avatar fields and the Create button" style={{border: '1px solid gray'}} width="500" />
1. Click **Create**.

After you create the agent, set up its context and access and add a task. See [How an agent works](#how-an-agent-works).

## Agent settings

To open an agent's settings:

1. Go to **Dojo AI** > **Studio**.
1. Click an agent, such as **SOC Analyst Agent** or **Root Cause Agent**.

The settings page shows the agent's **Status**, **Owner**, and **Publisher** at the top. Settings are grouped in the left navigation by the four parts in [How an agent works](#how-an-agent-works). The **General** page covers the agent's identity. The sections after it cover [context](#agent-context), [access](#agent-access), and [operations](#agent-operations).

### General settings

The **General** page shows the agent's basic profile information, visible to your team. For any agent, Sumo Logic-provided or custom, you can change the following settings:

* **Enabled**. Turns the agent on or off. A disabled agent stops chatting and running its tasks. Its settings and activity history are preserved.
* **Memory**. Controls whether the agent uses and adds [memories](#memories). When off, the agent does not use or add memories. Existing memories are kept.

For Sumo Logic-provided agents, the name, description, and avatar are set by Sumo Logic and cannot be edited. For custom agents, you can edit them.

<img src={useBaseUrl('img/dojo-ai/dojo-studio/general.png')} alt="General settings page for the SOC Analyst Agent showing the Enabled and Memory toggles" style={{border: '1px solid gray'}} width="800" />

## Agent context

Context is what an agent knows and how it works. Instructions, knowledge, memories, and skills together make up an agent's context, and the agent uses it on each run to tailor its work to your environment and your team's practices.

Use this table to decide where to put something:

| | Instructions | Knowledge | Skills |
|:--|:--|:--|:--|
| **Answers** | How should the agent behave? | What should the agent know? | How does the agent do this task? |
| **Applies** | Every run. | Retrieved at investigation time. | When relevant to the investigation. |
| **Cited in results** | No. | Yes. | No. |
| **Example** | "Lead every summary with the recommended next step." | "10.0.50.12 is our vulnerability scanner." | The steps to review an impossible-travel Insight. |

Memories are different: the agent writes them itself from its runs and your feedback. See [Memories](#memories).

### Instructions

:::note
Account administrators and users with manage access to the agent can add instructions.
:::

Instructions tell an agent how your team works, such as escalation paths, conventions, and what to avoid. The agent follows your instructions on every run. Sumo Logic also gives each agent built-in instructions, including safety guardrails. These are always applied and are not shown or editable.

To add instructions:

1. Open the agent's settings and click **Instructions**.
1. In **Additional instructions**, enter your guidance.
1. **Save** your changes.

<img src={useBaseUrl('img/dojo-ai/dojo-studio/instructions.png')} alt="Instructions page showing the Additional instructions text box with a sample rule" style={{border: '1px solid gray'}} width="800" />

For guidance on writing instructions and for full samples, see [Write effective instructions](/docs/dojo-ai/dojo-studio-examples/#write-effective-instructions) and [Sample instructions](/docs/dojo-ai/dojo-studio-examples/#sample-instructions).

#### Instructions and knowledge

Use instructions for behavior, and use [knowledge](#knowledge) for reference material. To decide where something belongs, ask whether it changes how the agent behaves or gives the agent something to look up. For a procedure you want the agent to follow the same way each time, use a [skill](#skills). The table in [Agent context](#agent-context) compares all three.

### Knowledge

:::note
Adding, changing, or deleting knowledge requires the Administrator role or Manage access to the agent. For the SOC Analyst Agent, the Manage SOC Analyst Settings (`cseManageSocAnalystSettings`) role capability also works.
:::

Agent Knowledge lets administrators and users with Manage access give DojoAI agents the facts, patterns, and practices that normally live only in your team's heads. You teach the agent once, and it keeps that context across sessions and applies it to every investigation. Agent Knowledge is part of Dojo Studio, where you manage your DojoAI agents. It is available for the SOC Analyst Agent, the Root Cause Agent, and custom agents (public preview).

Without knowledge, an agent reasons from your telemetry and the model's general knowledge alone, so it cannot know your environment, such as which IP address is your vulnerability scanner or which service names refer to the same system.

Knowledge applies to any agent, including the SOC Analyst Agent, the Root Cause Agent, and custom agents, in two places:

* **Auto-investigation**. The knowledge is applied automatically as the agent investigates each alert or Insight that triggers one of its tasks.
* **Manual investigation**. When a user manually triggers an investigation, such as from a Cloud SIEM Insight, the same knowledge is in context.

<img src={useBaseUrl('img/dojo-ai/dojo-studio/knowledge.png')} alt="Knowledge page showing the item count, suggestions for what to add, and a table of knowledge items" style={{border: '1px solid gray'}} width="800" />

#### What you can teach your DojoAI agents

You can teach your DojoAI agents organizational information you want it to remember going forward, such as the following:

* **Environment**. The standing facts about how your organization is set up, how it normally behaves, and what it is required to meet. [See example entries](/docs/dojo-ai/dojo-studio-examples/#your-environment).
* **Operational workflows**. The procedures and standards your team follows when it investigates and resolves incidents. [See example entries](/docs/dojo-ai/dojo-studio-examples/#operational-workflows).
* **Historical learning and team judgment**. Specific past incidents, and the recurring patterns your team has learned to recognize. [See example entries](/docs/dojo-ai/dojo-studio-examples/#historical-learning-and-team-judgment).

Start with the facts that most often send an investigation the wrong way: which internal IP addresses, accounts, and services are expected to behave unusually, your maintenance and deploy windows, and the alert patterns your team already knows the cause of. Then add the runbooks that define how your team investigates. If you want a procedure followed the same way each time, save it as a [skill](#skills).

#### How to add an agent knowledge source

To add knowledge:

1. In the left navigation, click **DojoAI** > **Studio**, then click the agent, such as **SOC Analyst Agent**, **Root Cause Agent**, or a custom agent.
1. Click **Knowledge** > **Add Knowledge**, then select a source type: text input or a file (TXT, MD, PDF, or CSV). On this page, you can also view, edit, and delete existing knowledge sources.
1. If you choose text input (**Add text**), enter a **Name**, then under **Content**, type the fact, pattern, or practice. Click **Save** when you're done.
1. If you choose a file (**Upload file**), select a TXT, MD, PDF, or CSV file from your computer, then click **Save**.

See [Example knowledge sources](#example-knowledge-sources) for more sample knowledge source entries.

Whenever your knowledge shapes an investigation, the agent surfaces which entries it drew on so a verdict is never a black box. Open the alert or Insight the agent investigated and scroll down in the agent's analysis, such as the **AI Analysis** panel of a Cloud SIEM Insight. A **Knowledge used** section lists every entry the agent applied, with a short description of each. Click any entry to page through the full set.

<img src={useBaseUrl('img/dojo-ai/dojo-studio/knowledge-used.png')} alt="Cloud SIEM Insight with the Knowledge used section listing the knowledge entries the agent applied" style={{border: '1px solid gray'}} width="500" />

#### How knowledge changes take effect

Knowledge does not retrain the agent's model. It is retrieved and applied as context at investigation time, so you can update or remove an item and the next investigation reflects the change. New knowledge takes effect on the next investigation that runs after you save it. Saving knowledge does not re-run past investigations.

#### Example knowledge sources

For sample entries for each category, see [Example knowledge sources](#example-knowledge-sources).

#### Limitations

* **Plain text entry limit**. For the **Add text** source option, only plain text is supported. Up to 10,000 characters per entry. Each knowledge source item works best when it covers one concept and references specific names, IPs, patterns, or procedures your team actually uses.
* **File types and limits**. For the **Upload file** source option, only TXT, MD, PDF, and CSV files are supported. Up to 5 MB per file and up to 50 files in total.
* **Security guardrails**. Security guardrails on knowledge content are planned for upcoming phases.
* **No containment actions**. The agent does not take or execute containment or remediation actions based on knowledge. See [Can the agent take containment actions on its own?](/docs/dojo-ai/agents/soc-analyst-agent/#can-the-agent-take-containment-actions-on-its-own) in the SOC Analyst Agent documentation.
* **Scoped to the agent**. Knowledge belongs to the agent you add it to, and only that agent can use it. For example, if your organization has a custom Root Cause Agent for the payments service and another for the platform service, knowledge added to one is not available to the other. To use the same information in more than one agent, add it to each agent.
* **Audit logging for knowledge**. A comprehensive record of who added or changed a fact, and when, is not yet available. Planned for a later phase.

### Memories

:::info
This feature is in Public Preview. It is available to all customers, but it may not behave as described in every case.
:::

Memories are what an agent learns from its runs and from feedback. When memory is on, the agent adds memories as it works and uses them in future runs. When a memory shapes an investigation, the agent cites it under **Knowledge used** in its analysis, so you can see when one influenced a result. **Knowledge used** lists both the knowledge you added and the memories the agent learned.

* **Memory creation notifications**. When the agent creates a memory, you are notified in the agent experience, both during auto-investigations and in conversations. If the agent creates a memory while investigating an alert or Insight, a **Memory created** section appears alongside **Knowledge used** in the agent's analysis. The **Memory created** card shows the memory title and summary, the date it was saved, and **Update** and **Forget** actions.
* **Verify and correct**. Check what the agent learned and correct it. Click **Update** or **Forget** on the card when the memory is created, or manage memories later in Dojo Studio.
* **Available in conversations**. An agent's memories are available when you talk to that agent, including in Mobot, the personal assistant.
* **Scoped to the agent**. Each agent uses only the memories it created.

<img src={useBaseUrl('img/dojo-ai/dojo-studio/memory-created.png')} alt="Memory created card showing the memory title, summary, saved date, and Update and Forget buttons" style={{border: '1px solid gray'}} width="400" />

To review what an agent has learned, ask directly in conversation with an agent, or go to **DojoAI** > **Studio**, click the agent, and then click **Memories** in the left navigation. The **Memories** page on Dojo Studio shows an AI-generated summary of what the agent has learned over time, organized by topic. Click the refresh icon to refresh the summary. To explore or change what the agent has learned, click **Ask Mobot**, or select a suggested question, such as "What has it learned this week?" or "Are any of its memories out of date?" In the Mobot conversation, you can ask Mobot to update or delete a memory.

<img src={useBaseUrl('img/dojo-ai/dojo-studio/memories.png')} alt="Memories page showing an AI summary of what the agent has learned and suggested questions to ask Mobot" style={{border: '1px solid gray'}} width="800" />

:::note
To stop an agent from using and adding memories, turn off **Memory** in [General settings](#general-settings).
:::

### Skills

A skill packages a procedure your team repeats, so the agent follows your approach whenever it is relevant instead of working out the steps on its own.

Without a skill, the agent decides for itself which checks to run first and how to present the result, so two investigations of the same kind can take different routes. A skill tells the agent which route your team prefers.

Skills are read as context when the agent runs. They do not change the underlying model, and your data is not used to adjust it.

Skills add value in three ways:

* **Consistency**. The agent is guided to start with the same first check and to answer in the same shape, so analysts and on-call engineers know where to look. The agent still uses judgment, so results will not be identical on every run.
* **Scope**. A skill is used when it is relevant to the investigation. A 10-step procedure for one scenario does not take up room in instructions that apply to every run.
* **Maintainability**. Your team can name, review, and update a procedure in one place.

To compare skills with instructions and knowledge, see the table in [Agent context](#agent-context). A useful test: knowledge is what the agent looks up, and a skill is what the agent carries out. Skills can point to knowledge, so the facts stay in one place. For example, a skill can say "compare the ASN to the approved VPN ranges in knowledge" without copying the ranges.

#### View and add skills

The **Skills** page lists the skills available to the agent, along with each skill's origin, scope, and last update.

<img src={useBaseUrl('img/dojo-ai/dojo-studio/skills.png')} alt="Skills page listing the Sumo Logic Core skill managed by Sumo Logic" style={{border: '1px solid gray'}} width="800" />

* **Sumo Logic Core**. Managed by Sumo Logic and available to all agents. It covers capabilities every agent draws on for security and observability work. Sumo Logic maintains and expands it over time. You cannot edit it.
* **Custom skills**. Skills you write yourself. Click **Add Skill**, then enter a name, a short description, and what the skill does.

#### Who can manage skills

Adding, changing, or deleting a skill requires the Administrator role or Manage access to the agent. This is the same access you need to edit the agent's other settings. For the SOC Analyst Agent, the Manage SOC Analyst Settings (`cseManageSocAnalystSettings`) role capability also works.

#### Skill limits

* **Length**. A skill can be up to 12,000 characters.
* **Scoped to the agent**. A skill belongs to the agent you add it to, and only that agent can use it. To use the same skill in more than one agent, add it to each agent. The Sumo Logic Core skill is the exception, because it is available to all agents.

#### Example skills

For sample skills for security and observability, see [Example skills](#example-skills).

For guidance on turning a runbook into a skill and writing effective skills, see [Turn a runbook into a skill](/docs/dojo-ai/dojo-studio-examples/#turn-a-runbook-into-a-skill) and [Write effective skills](/docs/dojo-ai/dojo-studio-examples/#write-effective-skills).

#### What skills do not do

A skill tells the agent what to do, not what it is allowed to do. It is guidance the agent reads, not a rule the system enforces, so the agent may adapt the steps to what it finds. A skill also cannot give the agent access it does not already have: a step that needs a tool still depends on the integration being connected and the tool being permitted, and the agent still runs within its owner's permissions. For hard limits such as "never change a flag," rely on those settings, not skill text.

## Agent access

Access decides who can use or manage an agent, and what the agent can reach. An agent never has more access than the person it acts for.

### Permissions

The **Permissions** page shows the roles an agent works with in Sumo Logic and the permissions those roles grant. To control who can use or manage an agent, see [Sharing](#sharing).

<img src={useBaseUrl('img/dojo-ai/dojo-studio/permissions.png')} alt="Permissions page for the Root Cause Agent showing the owner, the Change Ownership button, and a table of roles and permissions" style={{border: '1px solid gray'}} width="800" />

An agent never has more access than the person it acts for:

* **Scheduled and triggered runs**. These use the owner's permissions, so they can never see or do more than the owner can.
* **Chat**. In a Mobot conversation, the agent uses the permissions of the person chatting.
* **Visibility of results**. Anyone who can see an alert or Insight can see the agent's investigation and trace for it, including the context the agent used. They cannot interact with the agent unless it is shared with them.

Each agent has exactly one owner. The owner is the only person who can connect [integrations](#integrations). Users with the Administrator role can manage all agents by default.

By default, the SOC Analyst Agent and Root Cause Agent run with system-wide access. To control what an agent can access, assign an owner. The agent then inherits the owner's permissions when it investigates an alert or Insight.

#### Change the owner

Anyone with Manage access to the agent or the Administrator role can claim ownership. To change the owner of an agent, click **Permissions** > **Change Ownership**.

:::note
Before you claim ownership, make sure you have all the access the agent needs to perform investigations, because the agent runs with your permissions.
:::

<img src={useBaseUrl('img/dojo-ai/dojo-studio/change-ownership.png')} alt="Change Ownership dialog showing the current owner, the new owner, and a warning that the agent's integrations are disconnected" style={{border: '1px solid gray'}} width="800" />

### Sharing

The **Sharing** page shows who can use or manage the agent. Each person or role has one of two access levels:

* **Manage**. Edit all of the agent's settings, such as instructions, knowledge, skills, and tasks, and manage who has access. You can limit manage access to a small group of people.
* **Use**. Converse with the agent in Mobot and view its settings, read-only.

By default, **Your Entire Organization** has **Use** access, and the owner has **Manage** access.

<img src={useBaseUrl('img/dojo-ai/dojo-studio/sharing.png')} alt="Sharing page for the Root Cause Agent listing the owner, the entire organization, and other users with their access levels" style={{border: '1px solid gray'}} width="800" />

To share an agent:

1. Click **Sharing** > **Share**.
1. In **Add people or roles**, select the users or roles to add.
1. Select **Manage** or **Use** from the access dropdown menu.
1. Click **Done**.

<img src={useBaseUrl('img/dojo-ai/dojo-studio/share-agent.png')} alt="Share Agent dialog with the Manage and Use access levels in the dropdown menu" style={{border: '1px solid gray'}} width="500" />

To change someone's access, select a different level in the **Access** column of the **See who has access** list in the Share dialog. To remove a user's or role's access, click **Sharing** > **Share**, then remove them from the **See who has access** list. To transfer ownership of the agent, click **Change Ownership** next to the owner. Learn more in [Permissions](#change-the-owner).

### Integrations

:::info
This feature is in Public Preview. It is available to all customers, but it may not behave as described in every case.
:::

Integrations connect an agent to third-party systems, so the agent can access data and tools outside Sumo Logic. The **Integrations** page lists all the installed integrations available in the App Catalog, including both API and MCP integrations. Integrations are set per agent, so connect them separately for each agent that needs them.

:::note
Only the agent's owner can connect integrations. Other users with manage access can edit the agent's other settings but cannot add integrations. To connect an integration when you are not the owner, [change ownership](#change-the-owner) first. Changing ownership disconnects the agent's existing integrations.
:::

:::note
The **Integrations** tab is not available in Fed environments. Users in Fed environments do not see it in any agent.
:::

To connect an integration to an agent:

1. Open the agent's settings and click **Integrations**.
1. Click the integration you want to connect.
1. Select the resource to use:
   * If you already set up the integration in the App Catalog, select its resource and connect.
   * If you have not, click **Configure integration** to open the App Catalog page. Add the integration there, return to the agent, and select the resource.

For MCP-based integrations, you can connect directly to the third-party system and share access. The same connection also applies to that integration's page in the App Catalog.

#### Integration FAQs

##### Who can connect integrations for an agent, and whose resources does the agent use?

Only the agent's owner can add and connect integrations. The resources the owner provides are used only when the agent runs ambiently (on its own, without a user in the conversation).

When users talk to the agent through Mobot, the agent does not use the owner's resources. It acts with the permissions of the person in the conversation. Sharing an agent never gives other users access to the owner's connected accounts.

##### How do tool permissions work?

You can set a permission for each tool in an integration:

* **Always allow**. The agent uses the tool during ambient runs with no human approval.
* **Ask for approval**. The agent pauses and waits for a person to approve before it uses the tool.
* **Deny**. The agent cannot use the tool.

These settings apply only to ambient runs. In Mobot conversations, a human always approves actions, whatever the tool's setting.

##### How will I know if an integration connection fails?

If credentials expire, a connection drops, or an integration fails for any other reason, the agent does not show an alert. Sumo Logic is adding these failures to the audit logs so you can find them. To search the audit logs, use `_index=sumologic_audit_events`. Until the failures are logged, check your integration connections from time to time, especially for agents that run ambiently.

## Agent operations

Operations decide when an agent runs and how much it can run.

### Tasks

Tasks are the jobs an agent runs. Each task has its own instructions and trigger. Sumo Logic provides two built-in tasks, **Investigate new alerts** and **Triage new Insights**, and manages them for you. The **Tasks** page lists each task with its trigger, when it last ran, whether it is enabled, and when it was last updated.

<img src={useBaseUrl('img/dojo-ai/dojo-studio/tasks.png')} alt="Tasks page listing a custom task and a task managed by Sumo Logic, with the Edit and Delete menu open" style={{border: '1px solid gray'}} width="800" />

* **Sumo Logic-managed tasks**. These show a **Managed by Sumo** label. You can edit only the trigger, for example to run the task only when an alert or Insight matches conditions you set.
* **Custom tasks**. To have an agent do more than a built-in task does, add a task based on a built-in task and provide additional instructions. For example, "When the investigation is complete, send a message to the #soc-alerts Slack channel."

#### Add a task

To add a task:

1. Click **Tasks** > **Add Task**.
1. Pick a pre-defined task from the library, then click **Next**.<br/><img src={useBaseUrl('img/dojo-ai/dojo-studio/add-task-library.png')} alt="Add Task dialog showing the task library with the Investigate new alerts and Triage new insights tasks" style={{border: '1px solid gray'}} width="500" />
1. Enter a **Name** for the task. In **Instructions**, add anything you want the agent to do on top of Sumo Logic's built-in instructions for the task. Your instructions run after the built-in instructions, which are not shown, and can be up to 12,000 characters.<br/><img src={useBaseUrl('img/dojo-ai/dojo-studio/add-task-details.png')} alt="Add Task dialog showing the Name and Instructions text boxes and the trigger" style={{border: '1px solid gray'}} width="500" />
1. Set the **Trigger**, which is the event that starts the task. Choose how to apply it:
   * **Only run when matched**. The task runs only for alerts or Insights that match the conditions you add.
   * **Run on everything except**. The task runs on every alert or Insight except those that match the conditions you add.<br/><img src={useBaseUrl('img/dojo-ai/dojo-studio/add-task-trigger.png')} alt="Add Task dialog showing trigger options Only run when matched and Run on everything except, with the Add condition button and the Enabled toggle" style={{border: '1px solid gray'}} width="500" />
   * Click **Add condition** to add a condition. Select the condition field and its value from the dropdown menus. For example, the SOC Analyst Agent can run only when the Insight severity is Critical or High.<br/><img src={useBaseUrl('img/dojo-ai/dojo-studio/add-task-trigger-condition.png')} alt="Edit Task panel with a trigger set to run only when the Insight severity equals Critical or High" style={{border: '1px solid gray'}} width="800" />
1. Turn on **Enabled** to start running the task. New tasks are off by default.
1. Click **Save**.

Some tasks include a skill. When you add one, the task adds a bundled skill to the agent's skills, and the built-in instructions reference that skill by name.

If you leave the trigger empty, the task runs on every alert or Insight.

Tasks cannot have conflicting triggers. For example, if a task already runs on Critical Insight severity, you cannot create another task with the same trigger, and Dojo Studio shows an error. This keeps two tasks from running on the same event. To run only your version of a built-in task, enable your custom task and turn off the Sumo Logic-managed one.

#### Edit or delete a task

To edit or delete a task, click the three-dot menu at the end of its row, then click **Edit** or **Delete**. In the **Edit Task** panel you can change the name, instructions, and trigger of a custom task, or click **Delete** to remove it.

<img src={useBaseUrl('img/dojo-ai/dojo-studio/edit-task.png')} alt="Edit Task panel showing the name and instructions of a custom task with Delete, Cancel, and Save buttons" style={{border: '1px solid gray'}} width="500" />

### Volume and overage

:::note
Volume and overage tracking is available for the SOC Analyst Agent only.
:::

For the SOC Analyst Agent, the **Volume & Overage** page tracks how many Cloud SIEM Insights the agent investigates. It also controls whether the agent may exceed its committed investigation volume, and by how much.

* **Daily allowance**. Your plan includes a daily allowance of Investigated Insights, metered per org. The allowance does not roll over, and it resets at midnight PST.
* **Automatic investigations**. When auto-investigation is on, the agent investigates Insights in the order they are generated, starting at the beginning of each day. After the daily allowance is reached, you can still investigate additional Insights manually.
* **Overage**. Investigations beyond the daily allowance draw credits from your existing subscription credit pool at your contract rate. All Investigated Insights consume credits, whether they are triggered automatically or manually, and regardless of the verdict.

:::note
To limit usage, you can restrict who can trigger manual investigations with the **Can trigger manual investigation** role capability, and you can add instructions or task triggers that keep the agent from running on low-signal Insights.
:::

### SOC Analyst settings in Dojo Studio

The SOC Analyst Agent settings you previously managed in Cloud SIEM are moving to Dojo Studio:

* **SOC Analyst Settings link**. Clicking **SOC Analyst Settings** on the **Insights** page now takes you to the SOC Analyst Agent in Dojo Studio.
* **Triggers, volume, and overage**. Your current settings migrate to [Tasks](#tasks) and [Volume and overage](#volume-and-overage).
* **Enable or disable the agent**. The SOC Analyst Agent toggle in **Feature Management** moves to the **Enabled** setting in [General settings](#general-settings).
* **Permissions**. Users with the Administrator role or the Manage SOC Analyst Settings capability get Manage access to the SOC Analyst Agent in Dojo Studio. By default, all users with the View CSE capability get Use access.

## FAQ

### What is the difference between a Sumo Logic-provided agent and a custom agent?

Sumo Logic provides the SOC Analyst Agent and the Root Cause Agent, which you can configure but not rename or restyle. A custom agent is one you build for your team, and you can also edit its name, description, and avatar. See [Types of agents](#types-of-agents).

### How do I create a custom agent?

Go to **Dojo AI** > **Studio** > **Create Agent**. See [Create a custom agent](#create-a-custom-agent).

### Who can create custom agents?

By default, everyone in your org can. An administrator can limit it to users with the **Administer Dojo AI** capability. See [Roles and permissions](#roles-and-permissions).

### How do I talk to a custom agent?

Open Mobot anywhere in the Sumo Logic UI and select the custom agent from the agent selector dropdown menu. You see agents you own or that have been [shared](#sharing) with you.

### Who can add, edit, or delete a skill?

Users with the Administrator role or Manage access to the agent. See [Who can manage skills](#who-can-manage-skills).

### What are the limits for skills?

A skill can be up to 12,000 characters, and skills belong to a single agent. See [Skill limits](#skill-limits).

### What is the difference between instructions and knowledge?

Instructions are rules for how an agent behaves, such as priorities, escalation paths, and what to avoid, and they apply on every run. Knowledge is reference material the agent looks up at investigation time, such as runbooks, approved scanners, and maintenance windows, and the agent cites the entries it uses. For a procedure the agent should follow the same way each time, see [What is the difference between knowledge and skills?](#what-is-the-difference-between-knowledge-and-skills).

### What is the difference between knowledge and skills?

Knowledge is what the agent looks up, such as facts, patterns, and runbooks, and the agent cites the entries it uses. A skill is a procedure the agent carries out, and the agent uses it when it is relevant to the investigation. Skills can point to knowledge, so facts such as VPN ranges stay in one place. See [Skills](#skills).

### Can I use the same knowledge in more than one agent?

Knowledge is scoped to the agent you add it to, so only that agent can use it. To use the same information in more than one agent, add it to each agent.

### How do I stop an agent from using and adding memories?

Turn off **Memory** in the agent's **General** settings. The agent then stops using and adding memories, and existing memories are kept.

### Can an agent access more than I can?

No. An agent never has more access than the person it acts for. Scheduled and triggered runs use the owner's permissions, and chat in Mobot uses the permissions of the person chatting.

### How do I control which alerts or Insights an agent investigates?

Edit the trigger of the agent's task on the **Tasks** page. You can set the task to run only when an alert or Insight matches conditions you add, or to run on everything except those that match.

## Additional resources

* [SOC Analyst Agent](/docs/dojo-ai/agents/soc-analyst-agent/). The agent that Knowledge extends.
* [Mobot](/docs/dojo-ai/mobot). The conversational interface for Sumo Logic's AI agents.
* [AI and Machine Learning with Sumo Logic](/docs/dojo-ai). How the SOC Analyst Agent fits alongside Mobot, the Sumo Logic MCP server, and Sumo Logic's classical machine learning capabilities.
