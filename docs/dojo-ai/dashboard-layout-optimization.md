---
id: dashboard-layout-optimization
title: Dashboard Layout Optimization
description: Dashboard layout optimization flags slow-loading dashboards and recommends layout changes you can preview, accept, or reject without leaving the dashboard.
keywords:
  - dashboard layout optimization
  - dojoai
  - recommendations
  - dashboard load time
  - slow dashboard
---

import useBaseUrl from '@docusaurus/useBaseUrl';

Dashboard layout optimization is a [DojoAI](/docs/dojo-ai/about) recommendation that finds slow-loading or bloated dashboards and suggests structural changes to speed up page load times. Faster dashboards help you get answers quickly, especially during an investigation.

Sumo Logic analyzes your dashboards in a daily background run. When it finds a dashboard that can load faster, it generates a recommendation. You review the recommended layout and decide whether to apply it. Nothing changes until you accept.

Dashboard owners and anyone who edits dashboards can use this feature. You do not need any other DojoAI feature turned on to view recommendations on a dashboard.

## How layout optimization works

A dashboard layout recommendation shows you a recommended arrangement of the dashboard, and the expected improvement in load time. The recommendation is based on usage history, so a dashboard needs enough usage before it is eligible.

You can see and act on these recommendations in two places:

* **On the dashboard**. An optimization icon appears in the dashboard toolbar when a recommendation is available. This page describes that workflow.
* **On the Recommendations page**. Layout recommendations are listed with other recommendation types as **Reduce Dashboard Load Time**. Learn more about the [Recommendations page](/docs/dojo-ai/dojoai-recommendations-preview).

## Review a layout recommendation

To review a layout recommendation on a dashboard:

1. Open the dashboard in [**Dashboards**](/docs/dashboards).
1. In the dashboard toolbar, click the optimization icon. The icon appears only when a recommendation is available for the dashboard.
1. Review the preview that opens. It shows the expected outcome of applying the change, a plain-language explanation of what changes and why, and a comparison of the current layout and the recommended layout.

## Accept or reject a recommendation

After you review the preview, choose what to do:

* **Accept**. Applies the recommended layout to the dashboard.
* **Reject**. Dismisses the recommendation. You can optionally select a reason first.

:::warning
Rejecting a recommendation makes it unavailable for your entire organization, not just for you. This action is irreversible.
:::

If you do not have edit access to the dashboard, you can still view the recommendation and its expected impact. Contact the dashboard owner to apply the change.

If you want to adjust the layout yourself instead of accepting the recommendation, open the dashboard in edit mode from the **Recommendations** page using **Change at Source**. Learn more about [applying a recommendation fix](/docs/dojo-ai/dojoai-recommendations-preview#apply-a-recommendation-fix).

## FAQ

### Will layout optimization change my dashboard automatically?

No. Every recommendation requires your review. Your dashboard changes only after you click **Accept**.

### How often do layout recommendations update?

Recommendations are generated during a daily background analysis. After you accept or reject a recommendation, it clears on the next refresh.

### Why do I not see the optimization icon on my dashboard?

The icon appears only when a recommendation exists for that dashboard. A dashboard might not have a recommendation if it already loads quickly, has not been used enough to analyze, or you have already accepted or rejected its recommendation.

### Do I need the Recommendations page to use this feature?

No. You can act on a layout recommendation directly from the dashboard. The **Recommendations** page lists the same recommendation alongside other types.

## Additional resources

* [About Dashboards](/docs/dashboards/about). Learn what you can do with Sumo Logic dashboards.
* [DojoAI Recommendations](/docs/dojo-ai/dojoai-recommendations-preview). Learn about all recommendation types and the **Recommendations** page.
* [Platform Optimization Agent](/docs/dojo-ai/agents/platform-optimization-agent). Learn about the DojoAI agent that generates recommendations.
