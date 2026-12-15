---
title: Updated AWS Cost Explorer Source With Role-Based Access and Cost Groupings (Collection)
image: https://assets-www.sumologic.com/company-logos/_800x418_crop_center-center_82_none/SumoLogic_Preview_600x600.jpg?mtime=1617040082
keywords:
  - aws-cost-explorer
  - cloud-to-cloud
  - collection
hide_table_of_contents: true
---

The Sumo Logic source for AWS Cost Explorer now collects daily AWS cost and usage data with role-based access and configurable cost groupings, so you can break down spend by service, account, region, and more. [Learn more](/docs/send-data/hosted-collectors/cloud-to-cloud-integration-framework/aws-cost-explorer-source/).

**What's new:**
* Role-based access (recommended) with a generated CloudFormation template, or key access with an access key and secret.
* Seven cost groupings, such as service by account, service by region, and service by usage type, plus optional cost by cost allocation tag.
* Selectable cost metrics: Unblended, Amortized, Blended, Net Unblended, and Net Amortized Cost.
* Filters for linked accounts and regions.
* Up to 395 days of history on first run, and a 12-hour or 24-hour polling interval.

AWS charges $0.01 for each Cost Explorer API request, and most settings change the number of requests. See [AWS API cost](/docs/send-data/hosted-collectors/cloud-to-cloud-integration-framework/aws-cost-explorer-source/#aws-api-cost) to estimate your monthly cost.
