---
id: time-compare
title: Time Compare
---


import useBaseUrl from '@docusaurus/useBaseUrl';


## Time Compare button

The **Time Compare** button becomes available in the **Aggregates** tab when you run an aggregate search, and allows you to run a compare operation automatically from your search results.

The **Time Compare** button uses the [`compare`](#compare-operator) operator automatically in a query with a click. The `compare` operator allows you to compare current search results with data from a past time period for aggregate searches. Compare can only be used in aggregate searches that use operators like `avg`, `count`, `pct`, or `sum`. For more information, see [Group or Aggregate Operators](/docs/search/search-query-language/group-aggregate-operators).

You can use Time Compare to:

* Evaluate the performance metrics of a website, such as the latency or the number of exceptions, before and after a deployment.  
* Track the root cause of a production issue quickly by tracking specific keywords, such as memory exceptions, and comparing them with historic data to find any anomalous trends.
* Compare the daily active or weekly active users on your website for strategic business insights.
* Identify malicious activity or attacks by comparing failed login attempts against past averages.

Use the compare operator in the following ways:

* Compare with a single time period in the past.
* Compare with multiple time periods in the past.
* Compare with an aggregate over multiple time periods in the past.

By default, results are displayed in the **Aggregates** tab on the **Search** page in a table. Each column of the output table contains results from one of the specified queries. The first column is the field being grouped by which contains results from the present time (or the time range specified in the time range field). Additional columns are suffixed by the time shift (the period shifted back in time) of the queries. From here, you can select a chart type to display results visually.

For example, if you were doing a comparison with yesterday, when you use the compare operator after the count operator, the aggregation table results will display the column names `_count` and `_count_1d`.

You can also customize the prefix for a query by specifying an alias. See the [Advanced](#advanced) section for details.

### Default Time Compare

Click the **Time Compare** button to run the default time shift comparison of one day. Or select another time shift comparison from the menu.

<img src={useBaseUrl('img/search/timecompare/time-compare-UI-option-aug-24-2021.png')} alt="Time Compare button" width="400"/>

The comparison results appear in a new column titled with the time shift.

<img src={useBaseUrl('img/search/timecompare/timecompare-results-aug-24-2021.png')} alt="Time compare results" width="400"/>

### Custom Time Compare

To create a custom Time Compare, select **Custom** from the menu, then make your selections in the Custom Time Compare query builder dialog.

You can retrieve time-shifted data up to the last 40 days. Earlier data is not supported.

<img src={useBaseUrl('img/search/timecompare/CustomTimeCompare.png')} alt="Customtimecompare" width="400"/>

1. Compare this query to a `[number] [hour, day, week]` historical time shift.
1. With `[number]` time period(s). If the number is bigger than 0:
1. Using `[Individual, Average, Min, or Max]` historical results.
    * **Individual**. Displays each time comparison separately, for example, on a different line.
    * **Average**. Takes the average of your historical comparisons.
    * **Min**. Takes the minimum of your historical comparisons.
    * **Max**. Takes the maximum of your historical comparisons.
1. Click **Run**.

For example, if you wanted to compare the behavior of backfill errors on continuous queries over the last seven days, use the following query:

```sumo
backfill error
| timeslice by 1m
| count _timeslice
```

:::note
Do not alias `timeslice`, because you'll use the `compare` operator.
:::

Then, from the **Time Compare** button, select **Custom**, and set the **Custom Time Compare** dialog settings to:

<img src={useBaseUrl('img/search/timecompare/7TimePeriod.png')} alt="Custom Time Compare dialog settings" width="400"/>

From the results in the **Aggregates** tab, you can select the line chart icon, and display your results as:

<img src={useBaseUrl('img/search/timecompare/compare-example.png')} alt="Compare example" style={{border: '1px solid gray'}} width="800" />

For more compare operator examples, see [Examples](./time-compare.md).

## Compare vs. LogCompare

The [`compare`](/docs/search/search-query-language/search-operators/compare) and [`logcompare`](/docs/search/behavior-insights/logcompare) operators are similar in syntax and functionality, but they handle different types of data:

* `compare` is used for aggregated numeric data (such as analyzing results from a [group by](/docs/search/search-query-language/group-aggregate-operators) query or a query with aggregation operators such as count, sum, and avg).
* `logcompare` is used for log signature counts (used right after the first pipe).

## Compare operator

The `compare` operator allows you to compare current search results with data from a past time period for aggregate searches. Compare can only be used in aggregate searches that use operators like avg, count, pct, or sum. For complete details, refer to [Group](/docs/search/search-query-language/group-aggregate-operators). It will also work with `outlier`, `timeslice`, and `transpose`. If you want to use compare with timeslice, do not alias timeslice.

### Syntax

#### Single comparison

Compare the present results with a single time period in the past. To make the comparison, specify the time interval you want to go back, in the form of number and time granularity:

```sumo
... | compare timeshift <number><time granularity>
```

The following query returns data from the present, along with results from yesterday. Here the parameter `1d` specifies the time interval we want to go back to get the data for the comparison.

```sumo
... | compare timeshift 1d
```

This comparison can be displayed visually as:

<img src={useBaseUrl('img/reuse/query-search/compare_single_diagram.png')} alt="Compare single diagram" width="300"/>

In another example, this query returns data from the present along with results from last week.

```sumo
... | compare timeshift 1w
```

#### Multiple comparisons

Compare the present results with multiple time periods in the past. The first parameter specifies the time interval between the present query and the most recent comparison point. The second parameter specifies how many comparison points to create.

```sumo
... | compare timeshift <number><time granularity> <number of timeshifts>
```

The following query returns results from the present, along with results from every day of the past week. The first parameter, `1d`, specifies the interval between the points of comparison, and the second parameter, `7`, specifies the number of comparisons.

```sumo
... | compare timeshift 1d 7
```

Which can be displayed visually as:

<img src={useBaseUrl('img/reuse/query-search/compare_multiple_diagram.png')} alt="Compare multiple diagram" style={{border: '1px solid gray'}} width="800" />

The following query returns result from the present with results from the same day in the last 3 weeks. So if today is Monday, then this query will show a result for today and the last three Mondays.

```sumo
... | compare timeshift 1w 3
```

#### Aggregate comparison

Aggregate the results from multiple past time periods using an aggregation operator (`avg`, `min`, or `max`).

```sumo
... | compare timeshift <number><time granularity> <number of shifts <avg/min/max>
```

The following query returns results from the present along with the average of the results from the last five days:

```sumo
... | compare timeshift 1d 5 avg
```

Which can be displayed visually as:

<img src={useBaseUrl('img/reuse/query-search/compare_aggregate_diagram.png')} alt="Compare aggregate" style={{border: '1px solid gray'}} width="800" />

Other examples:

* Maximum of the same day for last three weeks: `... | compare timeshift 1w 3 max`
* Minimum of the last four six-hour intervals: `... | compare timeshift 6h 4 min`

#### Advanced

You can also do multiple different comparisons queries under the same `compare` operator by using multiple `timeshift` phrases separated by commas.

```sumo
... | compare <comparison 1>, <comparison 2>, ...
```

For example:

```sumo
... | compare timeshift 12h, timeshift 1d 3 avg, timeshift 1w
```

You can specify an alias, and the columns generated use the name you specify.

```sumo
... | compare <comparison> as <alias>
```

For example:

```sumo
... | compare timeshift 1d as yesterday, timeshift 1w 4 as last_four_weeks
```

### Rules

* The `compare` operator needs to follow a group by aggregate operator, such as `count`, `min`, `max`, or `sum`.
* If you want to use `timeslice` with `compare`, do not alias `timeslice`.

### Limitations

* Compare cannot generate more than **seven** additional queries. An additional query is generated whenever a comparison in time is initiated. Note that multiple comparisons and aggregate comparisons will generate multiple queries. For example, the following queries are not allowed:

    ```sumo
    ... | compare timeshift 1d 14
    ```

    This query compares with the past 14 days data. It is not allowed as it
    generates 14 queries. 

    ```sumo
    ... | compare timeshift 1d 5 avg, timeshift 1w  4
    ```

    This query compares with the last five days, and the same day for the
    last four weeks. It is not allowed as it generates 9 queries. 

* Duplicate aliases are not allowed. For example, the following query is not allowed:

    ```sumo
    ... | compare timeshift 1d 7 as last_week, timeshift 1d 7 avg as last_week
    ```

* Real-time queries using time compare need to have at least three time slices within its time range. For example, if the time range is 10 minutes, your time slices need to be no longer than 3 minutes so that there are at least three of them.
* Compare is not supported in [Scheduled Views](/docs/manage/scheduled-views).
* Compare can only be used once in a search query.

## Examples

### Compare time series data with past data

Use compare to analyze the change in log counts between two days.

```sumo
error
| timeslice by 1h
| count by _timeslice
| compare timeshift 2d
```

The query returns results from both today and two days ago, with each day in its separate column. Today's results are represented by `_count`.

<img src={useBaseUrl('img/search/timecompare/Count-2d.png')} alt="Count 2d" style={{border: '1px solid gray'}} width="400" />

Create a line chart to visualize the results.

<img src={useBaseUrl('img/search/timecompare/count-2dLineChart.png')} alt="Count 2d line chart" style={{border: '1px solid gray'}} width="800" />

Using the multiple comparison feature, you can compare the number of logs against every ten minutes of the past hour:

```sumo
_sourceHost = prod
| timeslice by 1m
| count by _timeslice
| compare timeshift 10m 5
```

Each 10-minute period produces its own column in the output table:

<img src={useBaseUrl('img/search/timecompare/tenminute.png')} alt="Ten minute period" style={{border: '1px solid gray'}} width="800" />

Create a line chart to visualize the results.  

<img src={useBaseUrl('img/search/timecompare/TenMinuteLIneChart.png')} alt="Ten minute line chart" style={{border: '1px solid gray'}} width="800" />

Alternatively, you can compare against the average of all the ten minute periods:

```sumo
_sourceHost = prod
| timeslice by 1m
| count by _timeslice
| compare timeshift 10m 5 avg
```

<img src={useBaseUrl('img/search/timecompare/TenMinAvg.png')} alt="Ten Min Avg" style={{border: '1px solid gray'}} width="400" />

Create a line chart to visualize the results.  

<img src={useBaseUrl('img/search/timecompare/TenMinAvgLineChart.png')} alt="Ten Min Avg Line Chart" style={{border: '1px solid gray'}} width="800" />

### Compare categorical data parsed from logs

Use compare to analyze the change in delays on different `_sourceHosts` using parsed data from logs.

```sumo
"delay:"
| parse "delay: *" as delay
| avg(delay) as average_delay_in_millis by _sourceHost
| compare timeshift 30m
```

This example computes the average delay per `_sourceHost`, and compares with results from 30 minutes ago.

<img src={useBaseUrl('img/search/timecompare/DelayAvg.png')} alt="Delay Avg" style={{border: '1px solid gray'}} width="500" />

These results would create a line chart such as the following.

<img src={useBaseUrl('img/search/timecompare/DelayLineChart.png')} alt="Delay Line Chart" style={{border: '1px solid gray'}} width="800" />

### Compare after a transpose operation

You can use the `compare` operator after a transpose operation, such as the following:

```sumo
_sourceCategory=analytics
| timeslice 1m
| count by _timeslice, _sourceHost
| transpose row _timeslice column _sourceHost as %"nite-analytics-1", %"nite-analytics-2"
| compare with timeshift 15m
```

## Create an email alert

You can use the `compare` operator to create scheduled search email alerts.

For example, if you want to be alerted if there is a 15% spike in login failures compared to the average of the last seven days, you'd use the following query:

```sumo
_sourceCateogy=WebserverLogs "Bad username or password"
| timeslice 30m
| count _timeslice
| compare timeshift 1d 7 avg
| abs(_count - _count_7d_avg )/ _count_7d_avg as percentOver
| where percentOver\> 0.15
```

You can then use this query to build the scheduled search email alert.

1. On the Search page, under the query box, click **Save As**.
1. Click **Schedule this search**.
1. For **Run frequency**, select the time period at which you want to schedule this search. For this alert, we have selected **Every 2 Hours**.<br/><img src={useBaseUrl('img/search/timecompare/Save-Item.png')} alt="Save Item" style={{border: '1px solid gray'}} width="400" />
1. For **Send notification**, select **if the following condition is met**.
1. For **Alert condition**, select **Greater than >,** and for **Number of results **enter **5**.
1. For **Alert Type**, select **Email**.
1. Enter the email address you want the alert email to go to.
1. Click **Save**.

You'll be notified if there is a spike in login failures.  
