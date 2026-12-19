---
id: about-search-basics
title: About Search Basics
description: Sumo Logic search syntax is based on a funnel or "pipeline" concept and it uses logical and familiar operators letting you to create ad hoc queries quickly.
---

import useBaseUrl from '@docusaurus/useBaseUrl';

Our search syntax is based on a funnel or "pipeline" concept. The wide mouth of the funnel begins with all your Sumo Logic data, and you narrow the funnel by entering keywords and operators separated by pipes (`|`). Each operator acts on the results from the previous operator so that you can progressively filter and pinpoint your search until you find what you’re looking for.

In the **Search** tab, a search query is typically formatted something like this:

`keyword search | parse | where | group-by | sort | limit`

Start with a basic search:

1. [**New UI**](/docs/get-started/sumo-logic-ui). In the main Sumo Logic menu, select **Logs > Log Search**. You can also click the **Go To...** menu at the top of the screen and select **Log Search**.  <br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). Go to the **Home** screen and select **Log Search**. 
1. Enter a simple key term like "error" in the search field, or type an asterisk wildcard (`*`) to find all messages. 
1. Press **Enter** or click **Start**.
1. Sumo Logic returns all the log entries containing the search term in the **Messages** tab.

Review a slightly more complex search query to see how queries are formed.

All queries begin with a keyword or string search. Wildcards are allowed including an asterisk (`*`) for zero or more characters and a question mark (`?`) for a single character. Strings can be parsed based on start and stop anchor points in messages, and then aliased as user-created fields. All operators are separated by the pipe symbol (`|`).

Here's an example:

`_sourceCategory=apache | parse "* --" as src_ip | count by src_ip | sort _count`

This query means:

<img src={useBaseUrl('img/reuse/query-search/query-syntax-new.png')} alt="A diagram illustrating a Sumo Logic query. " style={{border: '1px solid gray'}} width="500" />

As queries get longer and more complex, it is a best practice to format your queries by using a soft return before the pipes, such as:

```sumo
_sourceCategory=apache
| parse "* --" as src_ip
| count by src_ip | sort _count
```

This method lines up the pipes and makes your query much easier to read.

## Limitations

- Searches can be long and complex, but they are limited to a maximum of 15,000 characters.
- A maximum of 250 active concurrent search jobs is allowed per organization.

## Default data scope

The data that is used to execute the query when there is no `_index`, `_sourcecategory`, `_view` , or metadata fields in the source expression of a query is called Default scope data.

- For data tier customers, data in the Continuous tier is the default scope. For queries relying on the default scope, without `_index`, `_sourcecategory`, `_view` , or metadata fields, such as `error | count` or `*`, only Continuous tier data is considered, as Frequent and Infrequent tier data is excluded from the default scope.
- For [Flex customers](/docs/manage/partitions/flex/create-edit-partition-flex), you can modify the default scope by selecting or deselecting the **Include this partition in default scope** checkbox when you create or update the partition. For example, suppose you have three partitions: Partition A (Excluded), Partition B (Included), and Partition C (Included). When you run the query without referring to `_index`, for example `error | count` or `*`, only Partition B and Partition C will be considered for the query, as Partition A is excluded from the default scope.

## See also

* Learn [how to build a search](/docs/search/get-started-with-search/build-search).
* Expand the complexity of your search queries with [Sumo Logic search operators](/docs/search/search-query-language/group-aggregate-operators).
* [Save a search](save-search.md) to reuse later or to run as regularly [scheduled searches](/docs/alerts/scheduled-searches/schedule-search) that can be delivered to your email address.
* [Share a link](share-link-to-search.md) to the results of a search query, depending on each user's permissions. To share a link to a search, after your query has run, click **Share** under the search query box. This link will be available for three years after it is created. 
* See [Best Practices for Searches](/docs/search/get-started-with-search/build-search/best-practices-search) for tips on writing efficient searches.
