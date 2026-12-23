---
id: tasks
title: Agent Tasks, Volume, and Overage
sidebar_label: Tasks and volume
description: Add tasks that decide when a Dojo AI agent runs, set the trigger for alerts or Insights, and track SOC Analyst Agent volume and overage credits.
keywords:
  - agent tasks
  - Dojo Studio
  - Dojo AI
  - task trigger
  - volume and overage
---

import useBaseUrl from '@docusaurus/useBaseUrl';

Tasks decide when an agent runs. This page explains how to add, edit, and delete tasks, and how to track volume and overage for the SOC Analyst Agent.

## Tasks

Tasks are the jobs an agent runs. Each task has its own instructions and trigger. Sumo Logic provides two built-in tasks, **Investigate new alerts** and **Triage new Insights**, and manages them for you. The **Tasks** page lists each task with its trigger, when it last ran, whether it is enabled, and when it was last updated.

<img src={useBaseUrl('img/dojo-ai/dojo-studio/tasks.png')} alt="Tasks page listing a custom task and a task managed by Sumo Logic, with the Edit and Delete menu open" style={{border: '1px solid gray'}} width="800" />

* **Sumo Logic-managed tasks**. These show a **Managed by Sumo** label. You can edit only the trigger, for example to run the task only when an alert or Insight matches conditions you set.
* **Custom tasks**. To have an agent do more than a built-in task does, add a task based on a built-in task and provide additional instructions. For example, "When the investigation is complete, send a message to the #soc-alerts Slack channel."

### Add a task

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

### Edit or delete a task

To edit or delete a task, click the three-dot menu at the end of its row, then click **Edit** or **Delete**. In the **Edit Task** panel you can change the name, instructions, and trigger of a custom task, or click **Delete** to remove it.

<img src={useBaseUrl('img/dojo-ai/dojo-studio/edit-task.png')} alt="Edit Task panel showing the name and instructions of a custom task with Delete, Cancel, and Save buttons" style={{border: '1px solid gray'}} width="500" />

## Volume and overage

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

## FAQ

### How do I control which alerts or Insights an agent investigates?

Edit the trigger of the agent's task on the **Tasks** page. You can set the task to run only when an alert or Insight matches conditions you add, or to run on everything except those that match.

## Additional resources

* [Configure agents in Dojo Studio](/docs/dojo-ai/dojo-studio). Learn how an agent works and how to set one up.
* [SOC Analyst Agent](/docs/dojo-ai/agents/soc-analyst-agent/). Built-in tasks for the SOC Analyst Agent.
* [Root Cause Agent](/docs/dojo-ai/agents/root-cause-agent/). Built-in tasks for the Root Cause Agent.
