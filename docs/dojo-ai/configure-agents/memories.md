---
id: memories
title: Agent Memories
sidebar_label: Memories
description: Memories are what a Dojo AI agent learns from its runs and feedback. Learn how to review, update, and forget memories, and how to turn them off.
keywords:
  - agent memories
  - Dojo Studio
  - Dojo AI
  - agent memory
---

import useBaseUrl from '@docusaurus/useBaseUrl';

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
To stop an agent from using and adding memories, turn off **Memory** in [General settings](/docs/dojo-ai/dojo-studio#general-settings).
:::

## FAQ

### How do I stop an agent from using and adding memories?

Turn off **Memory** in the agent's **General** settings. The agent then stops using and adding memories, and existing memories are kept.

## Additional resources

* [Configure agents in Dojo Studio](/docs/dojo-ai/dojo-studio). Learn how an agent works and how to set one up.
* [Mobot](/docs/dojo-ai/mobot). The conversational interface for Sumo Logic agents.
