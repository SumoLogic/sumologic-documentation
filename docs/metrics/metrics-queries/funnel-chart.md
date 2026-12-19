---
id: funnel-chart
title: Create a Funnel Chart
sidebar_label: Funnel Chart
description: A funnel chart visualizes the status of a process with sequential steps.
---

import useBaseUrl from '@docusaurus/useBaseUrl';

A funnel chart visualizes categorical data. It’s useful for visualizing the status of a process with sequential steps. For example, in a development environment you could use a funnel chart to understand how many bugs are in each state of the bug tracking process, from “Triage” to “Closed”.

## Create a funnel chart

1. [Create a metrics query](/docs/metrics/metrics-queries/metrics-explorer/#create-a-metric-query) in the Metrics Search.
   :::note
   Do not include the [`outlier`](/docs/metrics/metrics-operators/outlier/) operator in your query, as it is not supported in this chart type.
1. Click the **Chart** tab.
1. Under **Panel Type**, click **Categorical**.
1. Under **Visual Settings**, choose **Funnel** in the **Chart Type** dropdown.
1. **Statistic Type**. Use the dropdown to select a statistic type: *Average*, *Count*, *Minimum*, *Sum*, or *Latest*.
1. **Color Palette**. Choose an alternative color palette, if you want.
1. **Fill Opacity**. You can adjust the opacity of the categories in the funnel chart by selecting or entering a decimal value greater than 0, and no greater than 1.
1. **Maximum number of Slices**. By default, a maximum of 10 categories are displayed. Enter a different value, if you want.
1. **Sort by**. By default, the categories in the chart are not sorted. To sort them, select *Label* or *Value* from the **Sort By** dropdown.
1. **Sort Direction**. This option appears when you choose a Sort By option other than none. The default value is *Ascending*. You can choose *Descending* from the dropdown.

## Example funnel chart

<img src={useBaseUrl('img/metrics/funnel-chart.png')} alt="Funnel chart" style={{border: '1px solid gray'}} width="800" />

:::note
* **Funnel width**. The width of the funnel reflects the number of data points at each stage of the process.
* **Category label**. The label for each category is the combination of the metric value, the percentage of the time series that fall into the category, and the field by which the time series are aggregated.
* **Sorting**. By default, the categories in the funnel chart are not sorted. You can sort them by the value of the metric or the label of the metric, either in ascending or descending order.
:::