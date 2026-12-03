---
id: mobot-sidebar-preview
title: Mobot Sidebar
description: Use the Mobot sidebar to ask questions and create, analyze, and debug dashboards, queries, monitors, and more from any page without losing your place.
keywords:
  - mobot
  - mobot sidebar
  - dojoai
  - ai assistant
  - sidebar
  - page context
---

<head>
  <meta name="robots" content="noindex" />
</head>

import useBaseUrl from '@docusaurus/useBaseUrl';

<p><a href={useBaseUrl('docs/preview')}><span className="preview-extended">Extended Preview</span></a></p>

:::info
This feature is in Extended Preview. To participate, contact your Sumo Logic account team.
:::

The Mobot sidebar brings [Mobot](/docs/dojo-ai/mobot) to the page you are already working on. Instead of switching to a separate chat window and copying queries, errors, and screen details into it, you open Mobot beside your work. Mobot sees the page you are on and can use that context to answer your questions.

With the sidebar, you can:

* **Keep your place**. Ask Mobot about the page in front of you without leaving it.
* **Use page context automatically**. Mobot starts with the context of your current page, such as the dashboard you are viewing.
* **Get an AI collaborator for your workflows**. Mobot helps you analyze, create, and debug as you work, across the pages you use.

## Open the sidebar

1. Click **Ask Mobot** in the top nav bar on any page.
1. Use the agent selector at the bottom right of the question field to choose who you talk to:
   * Mobot, as a personal assistant.
   * A Dojo Studio agent, such as the SOC Analyst Agent, Root Cause Agent, or a custom agent.
1. Type a question in the **Ask Something** field and press Enter or click the send button.

Mobot runs the analysis and returns the results, including the queries it ran and a summary of what it found, in the sidebar.

<img src={useBaseUrl('img/dojo-ai/mobot/mobot-sidebar-open.png')} alt="Mobot sidebar open beside a page, with the Ask Mobot button highlighted in the top navigation bar" style={{border: '1px solid gray'}} width="400" />

For example, while viewing a dashboard of Amazon Bedrock AgentCore gateway metrics, you ask `Why do invocations drop on Nov 8th?` Mobot queries the invocations metric around that date, shows hourly invocation counts in a table, and explains that the drop reflects a weekend traffic pattern rather than an outage.

## Page context

Mobot uses the page you are on as context for your conversation. Every page provides context, though the depth of what Mobot can do may differ by page. A **Context** chip at the bottom of the sidebar, above the question field, shows the name of the page Mobot is using, for example **Log Search**.

To stop Mobot from using the page as context, click the **X** on the chip.

<img src={useBaseUrl('img/dojo-ai/mobot/mobot-sidebar-context-chip.png')} alt="Mobot sidebar with the Context chip, showing the Learn page, highlighted above the question field" style={{border: '1px solid gray'}} width="400" />

When you move to another page:

* **In an ongoing conversation**, the context changes to the new page, and the chip updates. The conversation history from the previous page carries over, so Mobot has the context of both pages.
* **To start fresh on the new page**, start a new conversation and select the agent you want to use.

## Manage conversations

The top of the sidebar shows the title of the current conversation, with controls to:

<img src={useBaseUrl('img/dojo-ai/mobot/mobot-sidebar-controls.png')} alt="Mobot sidebar header with the menu (a), plus (b), layout (c), and close (d) icons labeled" style={{border: '1px solid gray'}} width="400" />

* **a. Menu icon**. View your conversation history.
* **b. Plus icon**. Start a new conversation.
* **c. Layout icon**. Change the view. Under **Switch to**, select **Floating**, **Sidebar**, or **Full screen**.
* **d. Close icon**. Close the sidebar.

## What Mobot can do from the sidebar

Mobot can analyze, create, and debug as you work on any page. For example, you can ask about a dashboard, a query, a monitor, or a collector.

Mobot asks for the same confirmation before creating content as it does on the Mobot page. After Mobot creates or changes content from the sidebar, refresh the page to see the updated content.

## Example: investigate a latency spike from a dashboard

Ask Mobot about a dashboard while you view it. Mobot uses the dashboard as context, so you don't switch to Log Search, a separate chat window, or another page.

**Scenario**: The **Kubernetes - Checkout Service Health** dashboard shows a p99 latency spike on Nov 18. You need to know whether the cause was a traffic increase, a failing dependency, or a change your team made. Once you know, you want a monitor that catches it sooner next time.

### Compare the workflows

| Task | Without the sidebar | With the sidebar |
|:--|:--|:--|
| Set context | Match the time range and service in Log Search, then describe them again in chat | Mobot uses the open dashboard |
| Find the cause | Write and run queries by pod, status code, and service | Ask one question, and Mobot runs the queries |
| Check the answer | Compare results across tabs | Review the queries Mobot shows |
| Ask a follow-up | Write new queries, or re-paste into chat | Ask in the same conversation |
| Create a monitor | Leave the dashboard and build the monitor yourself | Ask Mobot in the same conversation |

### Steps

1. Click **Ask Mobot** in the top navigation bar (callout 1).
1. Check that the **Context** chip shows **Kubernetes - Checkout Service Health** (callout 2).
1. At the bottom right of the question field, select an agent. This example uses **Personal Assistant** (callout 3).
1. In **Ask Something**, enter `why did p99 latency spike on nov 18th` and press Enter (callout 4).
1. Review the queries and summary Mobot returns (callout 5).
1. In the same conversation, ask Mobot to create a monitor on p99 latency for the checkout service.
1. Confirm when Mobot asks.

<img src={useBaseUrl('img/dojo-ai/mobot/mobot-sidebar-example-dashboard.png')} alt="Mobot sidebar open beside the Kubernetes - Checkout Service Health dashboard, with numbered callouts 1 to 5 on the Ask Mobot button, Context chip, Personal Assistant selector, question, and Mobot summary, matching the steps" style={{border: '1px solid gray'}} width="800" />

**Result**: The spike came from a deploy, not a traffic increase. Version 2.14.3 of payment-gateway used up its database connection pool, and latency returned to normal after the rollback. Mobot creates the monitor from these findings, and you stay on the dashboard.

## Limitations

* The depth of functionality differs by workflow and page.
* After Mobot creates or changes content from the sidebar, you need to refresh the page to see the update.

## FAQ

### How is the sidebar different from the Mobot page?

Both use the same agent architecture. The sidebar stays open beside the page you are working on and uses that page as context, so you do not need to copy information into a separate chat window.

### Can I turn off Mobot?

Yes. Contact your Sumo Logic account team or open a support ticket to opt out, the same way you can for other DojoAI capabilities. See [Opt out of DojoAI features](/docs/dojo-ai/about#opt-out-of-dojoai-features)

## Additional resources

* [Sumo Logic Mobot](/docs/dojo-ai/mobot). Learn how Mobot answers log questions and how-to questions.
* [Mobot Example Prompts](/docs/dojo-ai/mobot/example-prompts). Find starting points grouped by task.
* [AI and Machine Learning with Sumo Logic](/docs/dojo-ai). See how Mobot fits alongside the DojoAI agents.
