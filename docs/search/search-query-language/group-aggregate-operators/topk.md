---
id: topk
title: topk Grouping Operator
sidebar_label: topk
description: Use the topk operator to select top values from fields and group them by other fields, choosing the top of top.
---

import useBaseUrl from '@docusaurus/useBaseUrl';

The `topk` operator lets you select the top values from fields and group them by fields. It can replace the `top` operator and adds the ability to choose the top of top.

:::tip
If you're using [`top`](top.md), we recommend switching to `topk` for all your queries so that you can take advantage of its additional functionality.
:::

## Syntax

`topk(<#>, <top_field>[, <top_field_2>, ...]) [by <group_by_fields>]`

`#` is an integer equal to or greater than 1.

#### Response field

* `_rank` - the order number of the result.

## Example

#### Top five source hosts generating errors

Look at the top five source hosts generating the most errors and the number of errors for given time slices:

```sumo
error
| timeslice 1m
| count by _timeslice, _sourceHost
| topk(5, _count)
```

<img src={useBaseUrl('img/search/searchquerylanguage/group-aggregate-operators/topk/basic-error-ranking-results.png')} alt="basic error ranking results" style={{border: '1px solid gray'}} width="600" />

#### Top 2 results

Look at the top 2 results for a given category:

```sumo
error
| timeslice 1m
| count by _timeslice, _sourceHost
| topk(2,_count) by _sourceHost
```

Let's figure out what is the maximum error count for each sourceHost for the given time range by slightly changing our query. We’ll add a by clause to the given operator and provide sourceHost as an argument. This tells the system that we want to look for the top “x” counts for each source host.

<img src={useBaseUrl('img/search/searchquerylanguage/group-aggregate-operators/topk/basic-top-2-rank.png')} alt="Basic top 2 rank" style={{border: '1px solid gray'}} width="700" />

Find the top two source host, source category pairs.

```sumo
error
| timeslice 1m
| count by _timeslice, _sourceHost, _sourceCategory
| topk(2,_count) by _sourceHost, _sourceCategory
```

We can specify more than one argument to group by. In the preceding query, we are looking for the top 2 results for each source host, source category pairs.

<img src={useBaseUrl('img/search/searchquerylanguage/group-aggregate-operators/topk/basic-top-with-group-by.png')} alt="Basic top with group by" style={{border: '1px solid gray'}} width="800" />