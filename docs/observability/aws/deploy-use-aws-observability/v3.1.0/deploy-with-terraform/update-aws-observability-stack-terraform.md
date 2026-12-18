---
id: update-aws-observability-stack-terraform
title: Update the AWS Observability Stack with Terraform
sidebar_label: Update Observability Stack
description: Learn how to update the AWS Observability stack using Terraform.
---

The Sumo Logic AWS Observability Terraform Solution reside in GitHub and updates will be posted on the [Changelog](/docs/observability/aws/deploy-use-aws-observability/changelog/).

To update the deployed solution, choose one of the following methods depending on how you originally installed the solution.

## Option A: Update as a Terraform module (from [registry](https://registry.terraform.io/modules/SumoLogic/aws-observability/sumologic/latest))

If you installed the solution using the Terraform registry module, update the latest module version in your `main.tf` from registry page:

**`main.tf`**

```hcl
provider "aws" {
  region = "us-east-1"
}

module "aws_observability" {
  source                    = "SumoLogic/aws-observability/sumologic"
  version                   = "<LATEST_VERSION>"
  sumologic_environment     = "us1"
  sumologic_access_id       = "<YOUR SUMO ACCESS ID>"
  sumologic_access_key      = "<YOUR SUMO ACCESS KEY>"
  sumologic_organization_id = "<YOUR SUMO ORG ID>"
  aws_account_alias         = "<YOUR AWS ACCOUNT ALIAS>"
}
```

:::note
Set the `version` field to the latest release version of the `aws_observability` module. Check the [SumoLogic/terraform-sumologic-aws-observability releases](https://github.com/SumoLogic/terraform-sumologic-aws-observability/releases) for the current latest version.
:::

:::warning
If you collect CloudWatch logs with the Kinesis Firehose Log Source, read [Updating the Kinesis Firehose Log Source (S3 auto replay)](#updating-the-kinesis-firehose-log-source-s3-auto-replay) before you run `terraform apply`. By default, the update recreates the source with a new ID and URL.
:::

Run the Terraform commands to update:

```bash
terraform init -upgrade
terraform validate
terraform plan
terraform apply
```

## Option B: Update from the repository

If you installed the solution by cloning the repository, navigate to your working directory and pull the latest changes:

```bash
cd <your-terraform-aws-observability-directory>
git pull
```

:::note
Starting with v3.0.0, the AWS Observability Terraform module has moved to a new repository:
- **Old (v2.x):** `github.com/SumoLogic/sumologic-solution-templates` (path: `aws-observability-terraform/`)
- **New (v3.0.0):** `github.com/SumoLogic/terraform-sumologic-aws-observability`
:::

Review the changelog and configure any new parameters as needed. See [Deploy with Terraform](/docs/observability/aws/deploy-use-aws-observability/v3.1.0/deploy-with-terraform/) for how to configure parameters and override default values.

:::warning
If you collect CloudWatch logs with the Kinesis Firehose Log Source, read [Updating the Kinesis Firehose Log Source (S3 auto replay)](#updating-the-kinesis-firehose-log-source-s3-auto-replay) before you run `terraform apply`. By default, the update recreates the source with a new ID and URL.
:::

Run the Terraform commands to update the solution:

```bash
terraform init -upgrade
terraform validate
terraform plan
terraform apply
```

## Updating the Kinesis Firehose Log Source (S3 auto replay)

This release configures S3 auto replay on the Kinesis Firehose Log Source, so that Sumo Logic ingests the logs that Kinesis Firehose failed to deliver and stored in the failed logs bucket. To configure replay, the module now creates the source as a `sumologic_kinesis_log_source` resource. Earlier versions created it as a `sumologic_http_source` resource. For more information, see [Failed logs bucket for the Kinesis Firehose Log Source](/docs/observability/aws/deploy-use-aws-observability/v3.1.0/before-you-deploy/#failed-logs-bucket-for-the-kinesis-firehose-log-source).

If you collect CloudWatch logs with **Kinesis Firehose Log Source**, review the plan before you apply it. Terraform treats the two resource types as different resources, so by default the update **deletes the existing source and creates a new one**:

* The source gets a new ID and a new URL, and the Kinesis Firehose delivery stream is updated to the new URL in the same apply. Deliveries can fail briefly while this happens.
* Anything outside Terraform that uses the old source URL stops working.
* Log messages already ingested stay in Sumo Logic.

Replay is on by default. To keep your existing source, its ID, and its URL, move it in the Terraform state instead of recreating it. Do this before you run `terraform apply`:

1. Find the collector ID and source ID of your existing Kinesis Firehose Log Source. You can see both in the source's URL in the Sumo Logic UI, or see [View or Download Source JSON Configuration](/docs/send-data/use-json-configure-sources/local-configuration-file-management/view-download-source-json-configuration).
1. Remove the old source from the Terraform state. This does not change the source in Sumo Logic.

    ```bash
    terraform state rm 'module.aws_observability.module.collection-module.module.kinesis_firehose_for_logs_module["kinesis_firehose_for_logs_module"].sumologic_http_source.source'
    ```

1. Import the source as the new resource type, using `<collectorId>/<sourceId>`.

    ```bash
    terraform import 'module.aws_observability.module.collection-module.module.kinesis_firehose_for_logs_module["kinesis_firehose_for_logs_module"].sumologic_kinesis_log_source.source' <collectorId>/<sourceId>
    ```

1. Run `terraform plan`. The only change to the source should be added `path` and `authentication` settings, applied in place.
1. Run `terraform apply`.

The addresses above are for the registry module installed as `module "aws_observability"` (see [Option A](#option-a-update-as-a-terraform-module-from-registry)). If you cloned the repository (Option B), remove the leading `module.aws_observability.` from each address. If your module name is different, or you collect from more than one region, use `terraform state list | grep kinesis_firehose_for_logs_module` to find the exact addresses.

:::note
* Objects that Firehose wrote to the failed logs bucket before the update are not guaranteed to be replayed. Sumo Logic tracks which objects it has ingested for each source, so a new source can differ from the old one in what it picks up.
* The module creates an IAM role that Sumo Logic assumes to read the bucket. The first apply takes about 3 minutes longer than before, because the role must be available in AWS before Sumo Logic can use it.
* Setting `enable_s3_auto_replay` to `false` in `bucket_details` turns replay off, but the source is still created as a `sumologic_kinesis_log_source`. To avoid recreating the source, you still need the state steps above. See [cloudwatch_logs_source_details](/docs/observability/aws/deploy-use-aws-observability/v3.1.0/deploy-with-terraform/#cloudwatch_logs_source_details).
:::

## Verify the update

After the update completes:

1. Run `terraform plan` and confirm there are no unexpected pending changes.
    ```bash
    terraform plan
    ```

    Output
    ```text
    Plan: 0 to add, 15 to change, 0 to destroy.
    ```
1. Go to **Manage Data > Collection > Collection** in Sumo Logic and confirm all sources show a recent **Last Message Received** timestamp.
1. Go to **App Catalog > Installed Apps** and confirm all AWS Observability apps reflect the updated version.
