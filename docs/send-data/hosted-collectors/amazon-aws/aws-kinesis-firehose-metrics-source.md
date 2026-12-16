---
id: aws-kinesis-firehose-metrics-source
title: AWS Kinesis Firehose for Metrics Source
sidebar_label: AWS Kinesis Firehose Metrics
description: Learn how to use the AWS Kinesis Firehose for Metrics source to ingest CloudWatch metrics from the Amazon Kinesis Data Firehose.
---

import useBaseUrl from '@docusaurus/useBaseUrl';

<img src={useBaseUrl('img/send-data/aws-kinesis-firehose-metrics.png')} alt="AWS Kinesis Firehose Metrics icon" width="50"/>

This page has information about Sumo Logic’s AWS Kinesis Firehose for Metrics source.

You can use the AWS Kinesis Firehose for Metrics source to ingest CloudWatch metrics from the [Amazon Kinesis Data Firehose](https://aws.amazon.com/kinesis/data-firehose/?kinesis-blogs.sort-by=item.additionalFields.createdDate&kinesis-blogs.sort-order=desc). AWS CloudWatch Metrics can be streamed using AWS Metric Streams, a managed service that exports CloudWatch metrics data with low latency, and without management overhead or custom integration. With Metric Streams, you can create dedicated, continuous streams of metric data that can be delivered to Sumo Logic by Kinesis Data Firehose.

import TerraformLink from '../../../reuse/terraform-link.md';

:::tip
You can use Terraform to provide an AWS Kinesis Metrics source with the [`sumologic_kinesis_metrics_source`](https://registry.terraform.io/providers/SumoLogic/sumologic/latest/docs/resources/kinesis_metrics_source) resource.

<TerraformLink/>
:::

## How it works

The diagram below illustrates the metrics collection pipeline.

<img src={useBaseUrl('img/send-data/kinesis-metrics-architecture.png')} alt="Kinesis flow diagram" style={{border: '1px solid gray'}} width="800" />

1. AWS CloudWatch Metrics are streamed at a 1-minute resolution to the Metric Stream service.
1. The Metric Streams service delivers metrics to the Kinesis Data Firehose service.
1. The Kinesis Data Firehose service delivers the metrics to the AWS Kinesis Firehose for Metrics source for ingestion. The metrics are in the [OpenTelemetry](https://opentelemetry.io/) format.
1. You can query the metrics in the Sumo Logic Metrics Search.
1. Undelivered metrics are routed to a customer S3 bucket.

How long it takes for metrics to be delivered to Sumo Logic depends on the buffering settings configured for the Firehose stream—such buffering is expressed in maximum payload size or maximum wait time, whichever is reached first. If these are set to the minimum values, which are 60 seconds and 1MB respectively, the expected latency is within 3 minutes, if the selected resources have active metric updates.

## Kinesis Firehose source or CloudWatch source?

In addition to the new AWS Kinesis Firehose for Metrics source, Sumo Logic also provides the  Amazon CloudWatch Metrics source. 

The key difference between the sources is how they get metrics. The CloudWatch source polls CloudWatch on a periodic basis. The Kinesis Firehose source receives metrics in streaming mode from Kinesis Firehose. Streaming metrics offers lower latency and higher durability, and avoids your AWS accounts being throttled. 

The benefits of a streaming source over a polling source include:

* **No API throttling**. The Kinesis Firehose for Metrics source does not consume your AWS quota by making calls to the AWS CloudWatch APIs. This offers both efficiency and cost benefits.
* **Automatic retry mechanism**. Kinesis Firehose has an automatic retry mechanism for delivering metrics to the Kinesis Firehose for Metrics source. In the event of a glitch, the metrics are re-sent after the service is restored. If  that fails, Firehose stores all failed messages in a customer-owned S3 bucket for later recovery.
* **Consistent speed**. Latency is the same for all metrics, whether new, old, sparse, or continuous. This is a benefit over the AWS CloudWatch Metrics source, which does not reliably ingest old or sparsely published metrics.
* **High resolution**. The Kinesis Firehose streams all metrics at a 1-minute resolution. The AWS CloudWatch Metrics source supports scans as low as 1 minute, but that resolution can result in AWS account throttling and higher AWS bills

:::note
The AWS CloudWatch Metrics source uses AWS’s [GetMetricStatistics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_GetMetricStatistics.html) API and as a result, supports the `Unit` parameter. When a request includes the `Unit` parameter, only metrics with the unit specified, for example, bytes, Microseconds, and so on, are reported. The Kinesis Firehose for Metrics does not currently support the `Unit` parameter.
:::

## Step 1: set up the source

In this step, you create the AWS Kinesis Firehose for Metrics source.

1. [**New UI**](/docs/get-started/sumo-logic-ui). In the Sumo Logic main menu select **Data Management**, and then under **Data Collection** select **Collection**. You can also click the **Go To...** menu at the top of the screen and select **Collection**. <br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select **Manage Data > Collection > Collection**. 
1. Find your Sumo Logic hosted collector and click **Add Source**. 
1. Select **AWS Kinesis Firehose** for Metrics.
1. Enter a **Name** for the source.
1. (Optional) Enter a **Description**.
1. For **Source Category**, enter any string to tag the output collected from this source. Category metadata is stored in a searchable field called `_sourceCategory`.<br/><img src={useBaseUrl('img/send-data/kinesis-aws-source.png')} alt="Source category" style={{border: '1px solid gray'}} width="500"/>
1. For **AWS Tag Filters** (Optional) , enter keys and values to add filters to your metrics. AWS Tag filters are supported for AWS namespaces but not for custom namespaces.
**Example** <br/><img src={useBaseUrl('img/send-data/kinesis-aws-tag-filters.png')} alt="Kinesis AWS source" style={{border: '1px solid gray'}} width="500"/>
1. For **AWS Access** of a Kinesis Metric source, the role requires `tag:GetResources` permission. The Kinesis Log source does not require permissions.
1. Click **Save**.

## Step 2: set up AWS Metric Streams

In this step, you set up the AWS Metric Streams service to stream metrics to Kinesis Data Firehose using a [CloudFormation template](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-whatis-concepts.html#w2ab1b5c15b7):

1. Go to **Services > CloudFormation** in the AWS console.
1. On the **CloudFormation > Stack** page, click **Create stack**.<br/><img src={useBaseUrl('img/send-data/create-stack-icon.png')} alt="Create stack icon" style={{border: '1px solid gray'}} width="800" />
1. On the **Create stack** page:
   1. Click **Template is ready**.
   1. Click **Amazon S3 URL** and paste this URL into the URL field:  https://sumologic-appdev-aws-sam-apps.s3.amazonaws.com/KinesisFirehoseCWMetrics.template.yaml.
   1. Click **Next**.<br/><img src={useBaseUrl('img/send-data/step4a.png')} alt="Amazon S3 URL field" style={{border: '1px solid gray'}} width="<insert-pixel-number>" />
1. On the **Specify stack details** page:
   * **Stack name**. Enter a name for the stack. 
   * **Sumo Logic Kinesis Firehose Metrics Configuration.** (Required) Enter the URL of the AWS Kinesis Firehose for Metrics source.
   * **Select Namespaces to collect AWS CloudWatch Metrics**. Enter a comma-delimited list of the namespaces from which you want to collect AWS CloudWatch metrics.
   * **Failed Data AWS S3 Bucket Configuration**. Enter **Yes** to create a new bucket, or "No" if you want to use an existing bucket.
   * **AWS S3 Bucket Name for Failed Data**. Provide the name of Amazon S3 bucket to create, or the name of an existing bucket in the current AWS Account.
   * Click **Next**.<br/><img src={useBaseUrl('img/send-data/stack.png')} alt="Specify stack details" style={{border: '1px solid gray'}} width="800" />
1. Click **Create stack**.<br/><img src={useBaseUrl('img/send-data/final-create-icon.png')} alt="Create stack button" style={{border: '1px solid gray'}} width="800" />
1. The AWS console displays the resources in the newly created stack.<br/><img src={useBaseUrl('img/send-data/resources-in-stack.png')} alt="Resources in stack" style={{border: '1px solid gray'}} width="800" />

## Filter CloudWatch metrics during ingestion

You can choose metrics to send or not send to Sumo Logic by setting filters on the Metric Stream that sends the metrics or by using AWS Tag Filters above. While using filters on Metrics Streams in AWS, you can filter by AWS namespace, either by specifying namespaces from which you want to collect metrics from, or namespaces from which you do not. Once you configure namespaces to include or exclude, CloudWatch will only send metrics that match the rules. 

:::note
Inclusive and exclusive filters cannot be combined. You can choose namespaces to exclude or namespaces to include, but not both.
:::

### Include metrics by namespace

1. Open the [CloudWatch console](https://console.aws.amazon.com/cloudwatch).
1. In the navigation pane, choose **Metrics**.
1. Under **Metrics**, select **Streams**. <br/><img src={useBaseUrl('img/send-data/metric_stream_1.png')} alt="Select streams" style={{border: '1px solid gray'}} width="800" />
1. Select the metric stream and click **Edit**.<br/><img src={useBaseUrl('img/send-data/metric-stream_2.png')} alt="Edit stream" style={{border: '1px solid gray'}} width="800" />
1. Click **Selected namespaces**. <br/><img src={useBaseUrl('img/send-data/metric-stream_4.png')} alt="Selected namespaces" style={{border: '1px solid gray'}} width="800" />
1. From the list of AWS namespaces, select the namespaces whose metrics you want to receive. In the screenshot below “S3” and “Billing” are selected.<br/><img src={useBaseUrl('img/send-data/metric-stream-5.png')} alt="Select namespaces" style={{border: '1px solid gray'}} width="800" />
1. Click **Save changes** at the bottom of the page.<br/><img src={useBaseUrl('img/send-data/metric-stream-6.png')} alt="Save changes" style={{border: '1px solid gray'}} width="800" />

### Exclude metrics by namespace

1. Open the [CloudWatch console](https://console.aws.amazon.com/cloudwatch).
1. In the navigation pane, choose **Metrics**.
1. Under **Metrics**, select **Streams**.<br/><img src={useBaseUrl('img/send-data/metric_stream_1.png')} alt="Select streams" style={{border: '1px solid gray'}} width="800" />
1. Select the metric stream and click **Edit**.<br/><img src={useBaseUrl('img/send-data/metric-stream_2.png')} alt="Select Edit" style={{border: '1px solid gray'}} width="800" />
1. Click **All metrics** and select the **Exclude metric namespaces** option.
1. From the list of AWS namespaces, select the namespaces whose metrics you do not want to receive.
1. Click **Save changes** at the bottom of the page.

## Troubleshooting

### Metric streams output format

Currently, we support [OpenTelemetry 0.7.0](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-metric-streams-formats.html) output format for CloudWatch metric streams. If you see an error similar to the below:

```HTTP ERROR 400 Could not parse firehose input json```

Then it's likely that you have the incorrect output format selected in your CloudWatch metric stream.
