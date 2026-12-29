---
id: platform-optimization-agent
title: Platform Optimization Agent
description: The Platform Optimization Agent is the DojoAI agent that helps you troubleshoot issues, optimize queries, and understand data usage in Sumo Logic.
keywords:
  - platform optimization agent
  - dojoai
  - how-to questions
  - data volume
---

import useBaseUrl from '@docusaurus/useBaseUrl';

<head>
  <meta name="robots" content="noindex" />
</head>

<img src={useBaseUrl('img/icons/operations/platform-optimization-agent.png')} alt="Platform Optimization Agent icon" width="40"/>

<p><a href={useBaseUrl('docs/preview')}><span className="preview-extended">Extended Preview</span></a></p>

:::info
This feature is in Extended Preview. For more information, contact your Sumo Logic account representative.
:::

The Platform Optimization Agent is the [DojoAI](/docs/dojo-ai/about) agent that helps you get more from Sumo Logic. It monitors your environment and surfaces optimization recommendations.

The agent has the following skills:

- **Performance**
  - **Query optimization**. Identifies inefficient, resource-heavy searches and suggests rewritten queries for faster results and lower compute load.
  - **Dashboard layout optimization**. Highlights slow-loading or bloated dashboards and provides structural fixes to speed up page load times during critical investigations. Learn more about [dashboard layout optimization](/docs/dojo-ai/dashboard-layout-optimization).
- **Reliability**
  - **Data source gaps**. Scans your telemetry environment to pinpoint missing sources, ensuring complete observability across critical infrastructure and services.

## Availability

- The Platform Optimization Agent is available to everyone with DojoAI enabled. If your organization opted out of DojoAI, it is not available.

## FAQ

### Will I see the Platform Optimization Agent in the UI?

You do not see it as a separate item. It surfaces through the Recommendations page and DojoAI Studio.

### Will the Platform Optimization Agent make changes to my environment without asking?

No. In its proactive mode, every recommendation requires your explicit review and action before anything changes. See [DojoAI Recommendations](/docs/dojo-ai/dojoai-recommendations-preview) for details on the review-and-apply workflow.

## Additional resources

- [DojoAI Recommendations (Extended Preview)](/docs/dojo-ai/dojoai-recommendations-preview). Learn how the Platform Optimization Agent proactively recommends ways to improve your Sumo Logic environment.
- [Mobot](/docs/dojo-ai/mobot). Learn about Mobot's capabilities, limits, and security.
- [AI and Machine Learning with Sumo Logic](/docs/dojo-ai). See how DojoAI agents fit together.
