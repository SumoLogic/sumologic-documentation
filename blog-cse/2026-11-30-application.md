---
title: November 30, 2026 - Application Update
image: https://assets-www.sumologic.com/company-logos/_800x418_crop_center-center_82_none/SumoLogic_Preview_600x600.jpg?mtime=1617040082
keywords:
  - insights
  - soc analyst agent
  - investigation trace
  - recommended actions
  - mobot
  - cloud siem
hide_table_of_contents: true
---

import useBaseUrl from '@docusaurus/useBaseUrl';

## SOC Analyst Agent: Investigation trace

You can now see how the SOC Analyst Agent reached its verdict on an insight. On the insight's **AI Investigation** tab, click **View Full Investigation Process** to see each step the agent took and what it found. [Learn more](/docs/cse/get-started-with-cloud-siem/soc-analyst-agent/#view-the-investigation-trace).

## SOC Analyst Agent: Recommended actions

After investigating an insight, the SOC Analyst Agent now suggests **Recommended Actions** you can use to respond. You can review them in Cloud SIEM. Running a recommended action is in [Private Preview](/docs/cse/get-started-with-cloud-siem/soc-recommendation-and-response/). [Learn more](/docs/cse/get-started-with-cloud-siem/soc-analyst-agent/#recommended-actions).

## SOC Analyst Agent: Settings moved to Dojo Studio

You now manage SOC Analyst Agent settings in Dojo Studio, including tasks, triggers, volume, and overage. The **SOC Analyst Settings** tab on the Cloud SIEM Workflow Configuration page is no longer used. [Learn more](/docs/cse/get-started-with-cloud-siem/soc-analyst-agent/#configure-soc-analyst-agent-settings).

## Insights Summary card

The Insights page now shows a **Summary** card above the Insights list. It gives you an at-a-glance view of insight volume and, when the [SOC Analyst Agent](/docs/cse/get-started-with-cloud-siem/soc-analyst-agent/) is enabled, the agent's activity. [Learn more](/docs/cse/get-started-with-cloud-siem/about-cse-insight-ui/#summary-card).

When the SOC Analyst Agent is enabled, the card shows these widgets:
- **AI Investigations**. The number of insights the agent investigated in the selected date range.
- **Verdict Breakdown**. The percentage of agent verdicts that are Malicious, Suspicious, Benign, or Inconclusive.
- **Time to Verdict**. The average time the agent takes to deliver a verdict.
- **Agent Coverage**. The percentage of insights the agent investigated.

The date range defaults to the last 30 days. Use the date picker at the top right of the card to change it, and all widgets update.

:::note
You need the **View Value Overview** or **Manage Value Overview** permission to see the card.
:::
