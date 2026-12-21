---
id: migration-strategy-v2x-to-v3x-automate-zero-loss
title: Migrate AWS Observability from v2.x to v3.1.0 with Zero Data Loss using CloudFormation
sidebar_label: Automate (near-zero loss)
description: Learn how to migrate your existing AWS Observability CloudFormation stack from v2.x to v3.1.0 with near-zero data loss, using the near-zero data loss migration script.
---

import useBaseUrl from '@docusaurus/useBaseUrl';

This documentation walks you through migrating an existing AWS Observability CloudFormation stack from v2.x to v3.1.0 with the near-zero data loss migration script. The script deploys v3.1.0 next to your running v2.x stack, moves each data pipeline to v3.1.0, and deletes v2.x last.

The [automated migration](/docs/observability/aws/deploy-use-aws-observability/migration/cloudformation/migration-strategy-v2x-to-v3x-automate/) deletes your v2.x stack before it deploys v3. Nothing collects data between the delete and the end of the deployment, and some of that data can't be recovered. Use the near-zero data loss script when you can't accept that gap.

:::danger
- This guide supports only active AWSO versions listed [here](/docs/observability/aws/deploy-use-aws-observability/changelog/#awso-lifecycle)
- Migration script generates a params or state file. Please do not delete or lose this file until the migration is complete.
- Ensure that the account aliases used in your v2.x.x deployment are carried over during migration. The same aliases will be reused in v3.1.0.
- During the migration of the AWSO solution, the allowlist for login and APIs must remain disabled. Please refer to the [documentation](/docs/observability/aws/deploy-use-aws-observability/v3.0.0/before-you-deploy#prerequisites) for the required prerequisites and [instructions on disabling the allowlist](/docs/manage/security/create-allowlist-ip-cidr-addresses/#disable-allowlist-settings).
:::

:::warning
This migration deletes your v2.x CloudFormation stack in its last steps. Your Sumo Logic collector, sources, and S3 buckets are kept. The stack deletion can't be undone.
:::

:::note
- If you prefer a manual approach, see [Manually Migrate AWS Observability from v2.x to v3.1.0 using CloudFormation](/docs/observability/aws/deploy-use-aws-observability/migration/cloudformation/migration-strategy-v2x-to-v3x-manual/).
- Verify that Sumo Logic IPs are allowlisted in your AWS environment.
- If you are already on v3.0.0, upgrade to v3.1.0 instead. You don't need this migration.
- This guide is for CloudFormation-based deployments only. If you deployed using Terraform, refer to [Migration Strategy using Terraform](/docs/observability/aws/deploy-use-aws-observability/v3.1.0/deploy-with-terraform/migration-strategy-using-terraform/).
:::


Two near-zero data loss migration scripts are available depending on your deployment type:

| Deployment type | Script |
|:--|:--|
| Single CloudFormation stack (one account, one region) | `MigrateAWSOStackToV3ZeroLoss.sh`, see [here](#single-stack-migrationsingle-account-and-region) |
| CloudFormation StackSet (multiple accounts and/or regions, including AWS Control Tower deployments) | `MigrateAWSOStackSetToV3ZeroLoss.sh`, see [here](#stackset-migrationmulti-regions-and-accounts) |

Both scripts pause for your approval before they change anything.

## Single-stack migration—single account and region

Use this script [MigrateAWSOStackToV3ZeroLoss.sh](https://raw.githubusercontent.com/SumoLogic/sumologic-solution-templates/master-v3x/cloudformation-sumologic-aws-observability/scripts/MigrateAWSOStackToV3ZeroLoss.sh) when AWSO was deployed via a CloudFormation Stack 

### What stays the same

- Your Sumo Logic collector (same name and ID).
- All Sumo Logic sources (reused by name, same IDs).
- Your S3 log buckets, bucket policies, and existing log data.

### What changes

- The v3.1.0 stack has been successfully created, and the v2.x stack has been deleted.
- AWSO [Field Extraction Rules](/docs/manage/field-extractions/) are renamed to `v215_backup_<name>` and disabled, not deleted. *(Only when Install Apps is `Yes`.)*
- Four AWSO [Metric Rules](/docs/metrics/metric-rules-editor/) are deleted and recreated by v3.1.0. *(Only when Install Apps is `Yes`.)*
- Source IAM role ARNs are updated to the v3.1.0 role.
- CloudWatch Logs subscription filters that point at v2.x are re-pointed to v3.1.0 (optional, see [Phase 9](#phase-9-re-point-leftover-log-group-subscriptions)).
- A few v2.x resources are kept after the stack is deleted, so you must clean them up yourself. See [Clean up after the migration](#clean-up-after-the-migration).

:::warning
This migration permanently deletes your v2.x CloudFormation stack. If the v3.1.0 deployment fails, use [resume mode](#if-the-v310-deployment-fails) to retry the deployment without deleting the stack again.
:::

### Phase overview

| Phase | Name | What it does | If it fails |
|:--|:--|:--|:--|
| 0 | Validate Prerequisites | Checks tools, AWS and Sumo Logic credentials, the stack and its version, and the field extraction rule (FER) quota. | Nothing changed. |
| 1 | Snapshot AWS State (read-only) | Reads your collector, and the sources and bucket names of the region you migrate, from Sumo Logic. Records load balancer logging settings, bucket policies, bucket notifications, the CloudTrail trail, and the CloudWatch Logs destination. | Nothing changed. |
| 2 | Map Parameters and Confirm | Maps the v2.x parameters to v3.1.0 and asks you to approve. | Nothing changed. |
| 3 | Ensure RemoveOnDeleteStack=false | Updates the v2.x stack so Sumo Logic resources survive its deletion. | v2.x still running. |
| 4 | Protect v2 Resources | Sets `DeletionPolicy: Retain` on the resources whose deletion would destroy data. | v2.x still running. |
| 5 | FER and Metric Rules Cleanup | Renames and disables AWSO FERs, deletes four AWSO metric rules. Skipped when Install Apps is `No`. | v2.x still running. |
| 6 | Check v2 CloudTrail Trail | Checks the v2.x trail exists and is logging. Nothing is created or deleted. | v2.x still running. |
| 7 | Deploy v3.1.0 Stack | Creates the v3.1.0 stack next to v2.x. | v2.x still running. The script restores what the failed deployment may have changed. |
| 8 | Verify Deployment and Patch Source Role ARNs | Confirms the v3.1.0 resources and sources are healthy, and points the sources at the v3.1.0 IAM role. | v2.x still running. |
| 9 | Re-point Leftover Log Group Subscriptions | Optional. Points CloudWatch Logs subscription filters that still target v2.x at v3.1.0. | v2.x still running. |
| 10 | Drain v2 (Firehose and DLQ) | Waits for the v2.x Firehose stream to empty and moves dead letter queue messages to v3.1.0. | v2.x still running. |
| 11 | Confirm v3 Is Delivering Before Deleting v2 | Runs five checks that v3.1.0 delivers. | v2.x still running. |
| 12 | Delete v2 Stack | Deletes the v2.x stack. The protected resources stay. | Resume continues. |
| 13 | Confirm Nothing Was Lost, Repair If Needed | Checks load balancer logging and bucket policies against the snapshot and repairs any difference. | Warns with the repair command. |
| 14 | Migration Summary | Prints the result and the follow-up tasks. | — |

Up to Phase 11, v2.x is still delivering, so you can stop the script at any point without losing data.

### Phase details

#### Phase 4: Protect v2 resources

Deleting the v2.x stack runs delete handlers that can destroy data. The script sets `DeletionPolicy: Retain` on these resources first, so CloudFormation skips their delete handlers:

- The common S3 bucket and its bucket policy.
- The dead letter queue of the Lambda forwarder.
- The ALB and Classic ELB auto-enable resources. Their delete handler disables access logging on load balancers.

The resources stay in your account after the v2.x stack is gone.

#### Phase 6: CloudTrail

The v3.1.0 template names its trail `Aws-Observability-<alias>-<first part of the stack GUID>`, so it never has the name of the v2.x trail (`Aws-Observability-<alias>`). Both trails write to the same bucket until the v2.x stack is deleted. You can see CloudTrail events twice during that time, and never zero times. Phase 11 requires the v3.1.0 trail to be logging before v2.x is deleted.

#### Phase 9: Re-point leftover log group subscriptions

Deleting v2.x doesn't remove CloudWatch Logs subscription filters. A filter that still points at the v2.x destination delivers nothing once v2.x is gone.

This phase checks every log group in the region. For each filter whose destination is the v2.x destination, it puts the same filter name and pattern again with the v3.1.0 destination. The v2.x destination still exists at that point, so nothing is missed.

Phase 9 is optional. Answer it with `--repoint-subscriptions YES|NO`, or the script asks you in the phase:

| Answer | What happens                                                                                                                                                                                             |
|:--|:---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `YES` | Checks every log group in the region and re-points each filter that targets v2.x. Takes about 20 minutes for every 1000 log groups (measured: 52 minutes for 2500), longer when AWS throttles the calls. |
| `NO` | Skip the scan. Log groups still on v2 stop delivering once v2 is deleted, unless v3's connector subscribes them.                                                                                         |

Use `NO` only when the v3.1.0 connector covers every log group that v2.x subscribed. The default is to ask.

With `YES`, the script logs its progress every 500 log groups, with the average time for one log group over the last 500 and over the whole pass, and prints the total time and the average at the end:

```
  ...500 log groups checked, 1 re-pointed, avg 1.20s per log group (last 500), 1.20s overall
Sweep time: 52m7s, avg 1.25s per log group.
```

The script doesn't count the log groups first, because counting a large region takes minutes of its own. A log group that is deleted while the pass runs is ignored. Any other lookup error is counted, and the pass stops at the end if a filter could not be read.

#### Phase 10: Drain v2 (Firehose)

Before v2.x is deleted, the script empties the two places where it can still hold data.

**Firehose delivery stream.** The script waits twice the buffer interval of the v2.x stream, so records already in flight can be delivered. It then checks the `IncomingRecords` metric every minute, and it needs two checks in a row with no incoming records. It tries at most 20 times. If the stream still receives records after that, the script stops with `v2 Firehose still receiving records` and leaves v2.x as it is. Run it again with `--resume` later.

The Firehose wait is skipped in two cases:
- v2.x sent CloudWatch Logs through the Lambda forwarder, not through Firehose.
- You answered `NO` in [Phase 9](#phase-9-re-point-leftover-log-group-subscriptions). The log groups were not re-pointed, so the v2.x stream can still receive records, and the script logs a warning instead of waiting.

#### Phase 11: Checks before the delete

The script stops, leaving v2.x intact, unless all five checks pass. The log shows each check as `Check n/5`, with a ✓ when it passes, or the reason when it is skipped:

1. `Check 1/5` S3 bucket notifications target the v3 topic.
2. `Check 2/5` the v3 SNS topic has a confirmed subscription.
3. `Check 3/5` a CloudTrail trail other than the v2.x trail is logging. Skipped when v2.x owned no trail.
4. `Check 4/5` the v3 CloudWatch metric stream is running. Skipped when there is none.
5. `Check 5/5` load balancer access-log settings equal the Phase 1 snapshot.

When all pass, the log ends with `v3 is delivering, safe to delete v2 ✓ (5 checks, skipped ones are listed above)`. Otherwise it says how many checks failed and that v2.x is intact.

### Prerequisites

#### Tools

| Tool | How to install |
|:--|:--|
| `bash` | Pre-installed on macOS and Linux. |
| `aws` CLI v2 | [AWS CLI installation guide](https://docs.aws.amazon.com/cli/latest/userguide/install-cliv2.html) |
| `jq` | `brew install jq` (macOS) or `apt install jq` (Linux). |
| `curl` | Pre-installed on macOS and Linux. |
| `python3` with PyYAML | `pip install pyyaml`. |

#### AWS permissions

Run the script with credentials that can do the following in the account and region of the stack:

- Read, update, create and delete CloudFormation stacks and nested stacks, and read their templates and events.
- Read and write S3 bucket policies and notification configurations, and read and write objects under the `awso-migration/` prefix of the AWSO bucket. The script stages patched templates there and removes them in Phase 12.
- Read and modify the logging attributes of Application and Classic Load Balancers (`elasticloadbalancing:DescribeLoadBalancers`, `DescribeLoadBalancerAttributes`, `ModifyLoadBalancerAttributes`).
- Read and delete CloudTrail trails and read their status and event selectors.
- Read CloudWatch metric streams and metric statistics.
- Read Firehose delivery streams and Lambda functions.
- Read CloudWatch Logs log groups and subscription filters (`logs:DescribeLogGroups`, `DescribeSubscriptionFilters`, and `PutSubscriptionFilter` for Phase 9).
- Disable the v2.x log group connector EventBridge rule (`events:DisableRule`).
- Read, send and delete messages and read attributes of the dead letter queues (`sqs:*` on those queues).
- Read SNS subscriptions of the topics.

#### Sumo Logic credentials

You need a Sumo Logic **Access ID** and **Access Key** with the Administrator role. To create them see [Access Keys](/docs/manage/security/access-keys/#create-an-access-key). You also need your **Org ID**, found at **Administration > Account Overview > Org ID**.

#### Back up your Field Extraction Rules and Metric Rules

:::note
Skip this section when you migrate with `--install-apps No`. Phase 5 is skipped, and no FERs or metric rules are touched.
:::

- Export your [Field Extraction Rules](/docs/manage/field-extractions/) from **Manage Data > Logs > Field Extraction Rules**. The script renames them instead of deleting them, but keep a backup.
- Record the four AWSO [Metric Rules](/docs/metrics/metric-rules-editor/) that the script deletes, in **Manage Data > Metrics > Metric Rules**. v3.1.0 recreates them.

#### Verify the FER quota

v3.1.0 creates 17 new Field Extraction Rules, while the renamed v2.x rules still exist. You need at least **17 free FER slots** before you start. Check the quota indicator at **Manage Data > Logs > Field Extraction Rules**. If fewer than 17 are free, delete or consolidate unused rules. When the quota is too low, the script stops with exit code 2 and lists the rules to remove. v2.x is still running, and you can resume after you free the quota.

#### Check the v3.1.0 templates

The script reads the v3.1.0 template from S3 before it changes anything, and stops if the trail in it would have the same name as the v2.x trail. The v3.1.0 templates must be published at the template URL the script uses.

### Running the migration

Download the script and make it executable. The StackSet script needs the single-stack script in the same folder.

```bash
curl -O https://raw.githubusercontent.com/SumoLogic/sumologic-solution-templates/master-v3x/cloudformation-sumologic-aws-observability/scripts/MigrateAWSOStackToV3ZeroLoss.sh
chmod +x MigrateAWSOStackToV3ZeroLoss.sh
```

#### Dry run first

A dry run prints the mapped parameters (Section 1 to Section 9, secrets masked) and a summary of what it found, and changes nothing. It leaves only the log file, and deletes its state file when it finishes:

```bash
./MigrateAWSOStackToV3ZeroLoss.sh \
  -d <deployment> -i <access_id> -o <org_id> \
  -s <v2x_stack_name> -r <aws_region> \
  --dry-run
```

#### Run the migration

```bash
./MigrateAWSOStackToV3ZeroLoss.sh \
  -d <deployment> \
  -i <access_id> \
  -o <org_id> \
  -s <v2x_stack_name> \
  -r <aws_region> \
  -n <v3_stack_name>
```

The script asks for your access key and hides what you type. It doesn't go into your shell history. When you don't pass `-n`, the v3.1.0 stack is named `<STACK_NAME>-v3`.

Run one region at a time. A Sumo Logic collector holds the sources of every region of the account and alias, so the script limits every lookup and every patch to the region you pass with `-r`. To migrate another region, run the script again with that region and stack.

#### Script parameters

**Required**

| Flag | Description | Example |
|:--|:--|:--|
| `-d DEPLOYMENT` | Your Sumo Logic deployment. | `us1`, `us2`, `kr`, `eu`, `de`, `au`, `jp`, `ca`, `ch`, `fed`, `esc` |
| `-i ACCESS_ID` | Sumo Logic access ID. | `suXXXXXXXXXXXX` |
| `-o ORG_ID` | Sumo Logic org ID. | `00000000XXXXXXXX` |
| `-s STACK_NAME` | Name of your v2.x CloudFormation stack. | `my-awso-production` |
| `-r REGION` | AWS region of the stack. | `us-east-1` |

**Optional**

| Flag | Description | Default |
|:--|:--|:--|
| `-k ACCESS_KEY` | Sumo Logic access key. | Prompted, hidden input. |
| `-n NEW_STACK_NAME` | Name of the v3.1.0 stack. It must differ from `-s`. | `<STACK_NAME>-v3` |
| `-v VERSION` | Source version: `2.12`, `2.13`, `2.14`, `2.15`. | Detected. |
| `-p AWS_PROFILE` | AWS CLI profile. | `default` |
| `--install-apps YES\|NO` | Install the Sumo Logic apps. `No` skips FER and metric rule cleanup. | The value of the v2.x stack. |
| `--repoint-subscriptions YES\|NO` | Answers the [Phase 9](#phase-9-re-point-leftover-log-group-subscriptions) question up front. | Asked in Phase 9. |
| `--dry-run` | Prints the mapped parameters and changes nothing. | Off |
| `--resume` | Continues an interrupted run. Requires `--state-file`. Pass the same `-s` and `-n` as the first run. | Off |
| `--state-file FILE` | The state file of the run to continue. | — |

#### Confirmation screens

The script asks for approval before it changes anything, and again before the v3.1.0 deployment.

##### Phase 2: migration summary

The script prints the v3.1.0 parameters in template order (Section 1 to Section 9, secrets masked), the old and new stack, the collector, the buckets it found, and the changes it will make. Type `yes` to continue. Anything else stops with nothing changed.

:::warning
The bucket names come from your **Sumo Logic source configurations**, not from the CloudFormation stack. If a source references a stale bucket, v3.1.0 is deployed with the wrong one and no logs arrive. Check each bucket before you type `yes`:

```bash
aws s3 ls s3://<bucket> --region <region>
```
:::

If a source for a service wasn't installed in v2.x, its bucket parameter is empty and v3.1.0 doesn't create that source either.

##### Phase 7: deployment parameters

Before it creates the v3.1.0 stack, the script prints every parameter again (access ID and key masked) and asks you to type `yes`.

##### Phase 9: subscription filters

If you didn't pass `--repoint-subscriptions`, the script asks `Re-point subscription filters? [yes/no]` and saves your answer in the state file.

### Log and state files

Every run writes two files to the directory where you start the script. They share a timestamp:

| File | Purpose |
|:--|:--|
| `./awso_zeroloss_stack_migration_<YYYYMMDD_HHMMSS>.log` | Plain-text log of the run. Keep it for Sumo Logic support. |
| `./awso_zeroloss_stack_migration_<YYYYMMDD_HHMMSS>.json` | State file (mode 600): phases done, the Phase 1 snapshot, the mapped parameters, and your Sumo Logic access key. Needed to resume. |

Delete the state file after the migration is complete, because it contains your access key.

### If the script stops

Every phase is saved in the state file when it completes. Run the same command again with `--resume --state-file`:

```bash
./MigrateAWSOStackToV3ZeroLoss.sh \
  -d <deployment> -i <access_id> -o <org_id> \
  -s <v2x_stack_name> -r <aws_region> -n <v3_stack_name> \
  --resume --state-file ./awso_zeroloss_stack_migration_<timestamp>.json
```

The script skips the finished phases and continues at the phase that stopped. A resumed run rebuilds the bucket names from the state file and doesn't read Sumo Logic again. If you resume after the v2.x stack was deleted, the script can no longer read `Section3aInstallObservabilityApps` from it and assumes `Yes`. Pass `--install-apps NO` if you migrated with it.

| Stopped in | State of your account |
|:--|:--|
| Phases 0 to 2 | Nothing changed. |
| Phases 3 to 6 | v2.x running. `RemoveOnDeleteStack` is `false` and the v2.x resources carry a retain policy. The FER rename is reversible. |
| Phase 7 failure | v2.x running. The script restores load balancer logging, bucket notifications, and the FER names, and marks Phase 5 as not done, so the next resume renames the FERs again before it deploys. Delete the failed v3.1.0 stack, fix the cause, then resume. |
| Phases 8 to 11 | v2.x and v3.1.0 both running, both delivering. |
| Phase 12 | The v2.x stack is partly deleted. The protected resources stay. Resume continues the delete. |
| Phase 13 | v2.x is gone and v3.1.0 is running. The phase only checks and repairs. |

#### If the v3.1.0 deployment fails

If Phase 7 ends with the stack in `ROLLBACK_COMPLETE` or `ROLLBACK_FAILED`, v2.x is still running and delivering. The script has put the FERs back under their original names, because v3.1.0 can't create its own while those names are in use. Delete the failed stack, then resume. The resume renames and disables the FERs again before it deploys, which you can see as `Found 17 active AWSO FER(s) — proceeding with cleanup` in the log:

```bash
aws cloudformation delete-stack --stack-name <v3_stack_name> --region <region>
aws cloudformation wait stack-delete-complete --stack-name <v3_stack_name> --region <region>
```

Then run the `--resume` command above.

### Clean up after the migration

The script keeps these v2.x resources after it deletes the stack, so no data is lost. Review them and delete the ones you no longer need:

- The v2.x common S3 bucket and its bucket policy. They hold your historical logs. v3.1.0 uses the same bucket.
- The v2.x dead letter queue of the Lambda forwarder.
- The v2.x auto-enable custom resources.
- Firehose failed-delivery backups, which are objects named `SumoLogic-Kinesis-Failed-*` in the failed-data bucket. Re-ingest them:

  ```bash
  aws s3 ls s3://<bucket>/ | grep SumoLogic-Kinesis-Failed
  ```

The summary at the end of the run lists the same follow-up tasks. To check that there's no gap in the data for the migration window, query each source category in Sumo Logic, for example:

```
_sourceCategory=<category> | timeslice 1m | count by _timeslice | sort by _timeslice
```

### Troubleshooting

| Error or warning | Cause | Resolution |
|:--|:--|:--|
| `Sumo Logic credentials invalid (HTTP 401)` | Wrong access ID or key, or the wrong deployment. | Check `-i`, `-k`, and `-d`. |
| `AWS credentials invalid` | The AWS session has expired. | Sign in again with `aws sso login` or export new session tokens. |
| `Not enough FER quota` and exit code 2 | Fewer than 17 free FER slots. | Delete or rename the FERs the script lists, then resume. v2.x is still running. |
| `The target template ... still names its trail Aws-Observability-<alias> like v2` | The v3.1.0 templates in S3 don't use the stack-id trail name. | Publish the v3.1.0 templates, then run again. v2.x is untouched. |
| `ROLLBACK_COMPLETE` or `ROLLBACK_FAILED` on the v3.1.0 stack | A template or parameter error during Phase 7. | Delete the failed stack (for `ROLLBACK_FAILED`, retain the resources that block the delete) and [resume](#if-the-v310-deployment-fails). The resume renames the FERs again. v2.x is still running. |
| Phase 9 stops with `Cut-over incomplete` | A put failed, or a filter could not be read. | Fix the cause and resume. The v2.x destination still exists, so filters can be pointed back. |
| Phase 9 asks for an answer and there's no terminal | The script runs without a terminal. | Resume with `--repoint-subscriptions YES` or `NO`. |
| Phase 11 stops | One of the five checks failed. | Read the failed check in the log, fix it, and resume. v2.x is still intact. |
| `Bucket name mismatch` or `Collector ID mismatch` | Sumo Logic sources and the stack disagree. | Check your credentials and source configuration before you continue. |
| `Stack DELETE_FAILED` in Phase 12 | A v2.x resource blocked the delete. | The script deletes again with `--retain-resources` for the blocked resources. If it can't, resume once AWS has finished. |

---

## StackSet migration—Multi Regions and Accounts

Use `MigrateAWSOStackSetToV3ZeroLoss.sh` when AWSO was deployed with a CloudFormation StackSet, typically through AWS Control Tower or manual StackSet management, across multiple accounts and regions. It needs `MigrateAWSOStackToV3ZeroLoss.sh` in the same folder, because it runs that script's phases for every instance.

:::note
- Multi-region and multi-account migrations take a long time. Plan to run the script in a pipeline or a long-lived session, and keep the state file.
- The script supports SELF_MANAGED StackSets only.
:::

:::danger
The script migrates **one instance at a time**, never in parallel. Parallel runs can exceed the Sumo Logic API rate limit and cause rate-limiting errors.
:::

The script:
- Lists every stack instance (account × region) of the StackSet and lets you migrate all of them or choose some.
- Creates a **new** v3.1.0 StackSet, named `sumologic-awso-v310` unless you pass `-n`. The v2.x StackSet isn't deleted.
- Migrates each instance completely before the next one starts: v3.1.0 is created while the v2.x instance keeps running, every pipeline is moved, and only then is the v2.x instance deleted.
- Stops at the first instance that fails. The instances after it are not touched and stay on v2.x.
- Runs the Field Extraction Rule (FER) and Metric Rule cleanup once, at the Sumo Logic org level.
- Reads your account aliases and per-region S3 bucket names from each deployed stack, and passes them as per-instance overrides.

### What stays the same

- Your Sumo Logic collectors (same names and IDs, one per account and alias).
- All Sumo Logic sources (reused by name, same IDs).
- Your S3 log buckets, bucket policies, and existing log data.
- The v2.x StackSet. The script never deletes it, and instances that you don't select or that aren't reached stay in it.

### What changes

- Each selected v2.x stack instance is deleted from the v2.x StackSet and replaced by an instance of the new v3.1.0 StackSet.
- AWSO [Field Extraction Rules](/docs/manage/field-extractions/) are renamed to `v215_backup_<name>` and disabled, not deleted. *(Only when Install Apps is `Yes`.)*
- Four AWSO [Metric Rules](/docs/metrics/metric-rules-editor/) are deleted and recreated by v3.1.0. *(Only when Install Apps is `Yes`.)*
- Source IAM role ARNs are updated to the v3.1.0 role of each instance.
- A few v2.x resources are kept after each instance is deleted. See [Clean up after the migration](#clean-up-after-the-migration).

### Phase overview

The script runs seven phases, numbered 0 to 6. Phases 0 to 4 run once, Phase 5 migrates the instances one at a time, and Phase 6 is the summary.

| Phase | Name | What it does | If it fails |
|:--|:--|:--|:--|
| 0 | Validate Prerequisites | Checks tools, Sumo Logic credentials, the management account, and the StackSet (it must be SELF_MANAGED and have no running operation). Checks that the v3.1.0 template names its trail from the stack ID. | Nothing changed. |
| 1 | Enumerate Stack Instances | Lists the instances, reads each one's version, and asks which to migrate. Skips instances that are already v3.x, on an unsupported version, or not in `SUCCEEDED` status. | Nothing changed. |
| 2 | Map Base Parameters and Confirm | Maps the v2.x StackSet parameters to v3.1.0, asks the instance phase 9 question once for all instances, and asks you to approve. | Nothing changed. |
| 3 | FER Cleanup, Metric Rules Cleanup | Renames and disables the AWSO FERs and deletes four metric rules, once. Skipped when Install Apps is `No`. | No instance touched. |
| 4 | Create v3 StackSet | Creates the new StackSet with the v3.1.0 template and the base parameters, and no instances. When it already exists, compares its parameters with this run's and updates the StackSet if they differ (see below). | No instance touched. |
| 5 | Migrate Instances | Migrates each instance completely, one after the other, with the instance phases below. The run stops at the first instance that fails. | Instances after it are not touched. |
| 6 | Migration Summary | Prints the progress and time of each instance and the follow-up tasks. | — |

**Instance phases (Phase 5)**

The script runs these for each instance, in this order. They are the phases of the [single-stack migration](#single-stack-migrationsingle-account-and-region) and keep its numbers, so the log calls them *Instance phase N*.

| Instance phase | Name                                         | What it does |
|:--|:---------------------------------------------|:--|
| 1 | Snapshot AWS State                           | Reads the collector, sources, and bucket names of this region, and records load balancer logging, bucket policies, notifications, the trail, and the CloudWatch Logs destination. |
| 3 | Ensure RemoveOnDeleteStack=false             | Updates this instance in the v2.x StackSet (`update-stack-instances`). |
| 4 | Protect v2 Resources                         | Sets `DeletionPolicy: Retain` on the resources whose deletion would destroy data. |
| 6 | Check v2 CloudTrail Trail                    | Checks the v2.x trail is logging. |
| 7 | Deploy v3.1.0 Instance                       | Creates this instance in the v3.1.0 StackSet (`create-stack-instances`) with its alias and its region's buckets. |
| 8 | Verify Deployment and Patch Source Role ARNs | Confirms the instance is healthy and points the sources of this region at the v3.1.0 role. |
| 9 | Re-point Leftover Log Group Subscriptions    | Optional. See [Phase 9](#phase-9-re-point-leftover-log-group-subscriptions). |
| 10 | Drain v2 (Firehose)                          | Waits for the v2.x Firehose stream to empty and moves dead letter queue messages to v3.1.0. |
| 11 | Confirm v3 Is Delivering Before Deleting v2  | Runs five checks. |
| 12 | Delete v2 Instance                           | Deletes this instance from the v2.x StackSet (`delete-stack-instances`). The protected resources stay. |
| 13 | Confirm Nothing Was Lost, Repair If Needed   | Checks load balancer logging and bucket policies against the snapshot and repairs any difference. |

Instance phases 3, 7 and 12 go through the StackSet. The others are the same as in the single-stack migration and run in the member account. Instance phase 3 runs before instance phase 4 on purpose: a StackSet update puts the StackSet's templates back on the nested stacks, and Phase 4 then changes them directly. No StackSet operation touches the v2.x instance between instance phases 4 and 12.

The time depends on the number of instances. Each one is migrated completely before the next starts, so allow for the v3.1.0 deployment (up to 45 minutes per instance) plus instance phase 9 (about 20 minutes for every 1000 log groups in the region, when you choose `YES`) for every instance.

### Prerequisites

#### Tools

| Tool | How to install |
|:--|:--|
| `bash` | Pre-installed on macOS and Linux. |
| `aws` CLI v2 | [AWS CLI installation guide](https://docs.aws.amazon.com/cli/latest/userguide/install-cliv2.html) |
| `jq` | `brew install jq` (macOS) or `apt install jq` (Linux). |
| `curl` | Pre-installed on macOS and Linux. |
| `python3` with PyYAML | `pip install pyyaml`. |

#### AWS permissions

Run the script from the **StackSet management account**. The credentials need:
- StackSet permissions: `cloudformation:DescribeStackSet`, `CreateStackSet`, `ListStackInstances`, `DescribeStackInstance`, `CreateStackInstances`, `UpdateStackInstances`, `DeleteStackInstances`, `ListStackSetOperations`, `DescribeStackSetOperation`, `ListStackSetOperationResults`.
- `iam:PassRole` on the StackSet administration role.
- `sts:GetCallerIdentity` and `sts:AssumeRole` on the execution role of each member account.

In each member account, the execution role the script assumes needs the permissions listed under AWS permissions in the single-stack section above.

#### Execution role in member accounts

Each member account must have the StackSet execution role (for example, `AWSControlTowerExecution`), and its trust policy must allow the management account to assume it. The script assumes it for every call it makes in that account, and assumes it again when the one-hour session is about to end, because one instance can take longer than that. Use `--execution-role` when the role has another name.

#### Sumo Logic credentials

You need a Sumo Logic **Access ID** and **Access Key** with the Administrator role, and your **Org ID**. See Sumo Logic credentials in the single-stack section above.

#### Back up your Field Extraction Rules and Metric Rules

Do the same backup as for a single stack. See [Back up your Field Extraction Rules and Metric Rules](#back-up-your-field-extraction-rules-and-metric-rules). The cleanup runs once for the whole org.

#### Verify the FER quota

You need at least **17 free FER slots** before you start. The script checks this before it changes anything.

### Running the migration

Download both scripts into the same folder and make them executable:

```bash
curl -O https://raw.githubusercontent.com/SumoLogic/sumologic-solution-templates/master-v3x/cloudformation-sumologic-aws-observability/scripts/MigrateAWSOStackToV3ZeroLoss.sh
curl -O https://raw.githubusercontent.com/SumoLogic/sumologic-solution-templates/master-v3x/cloudformation-sumologic-aws-observability/scripts/MigrateAWSOStackSetToV3ZeroLoss.sh
chmod +x MigrateAWSOStackToV3ZeroLoss.sh MigrateAWSOStackSetToV3ZeroLoss.sh
```

**Dry run first.** It lists the instances and the mapped parameters, and changes nothing:

```bash
./MigrateAWSOStackSetToV3ZeroLoss.sh \
  -d <deployment> -i <access_id> -o <org_id> \
  -r <home_region> -s <v2x_stackset_name> \
  --dry-run
```

**Run the migration**

```bash
./MigrateAWSOStackSetToV3ZeroLoss.sh \
  -d <deployment> \
  -i <access_id> \
  -o <org_id> \
  -r <home_region> \
  -s <v2x_stackset_name>
```

The script asks for your access key and hides what you type. If your StackSet isn't named `SUMO-LOGIC-AWS-OBSERVABILITY`, always pass `-s`.

**Example, with a named v3.1.0 StackSet and the instances chosen one by one**

```bash
./MigrateAWSOStackSetToV3ZeroLoss.sh \
  -d us2 \
  -i suXXXXXXXXXXXX \
  -o 00000000XXXXXXXX \
  -r us-east-1 \
  -s MY-AWSO-STACKSET \
  -n MY-AWSO-STACKSET-V310 \
  --select
```

We recommend you run a test StackSet with two instances in two regions of one account first.

#### Script parameters

##### Required

| Flag | Description | Example |
|:--|:--|:--|
| `-d DEPLOYMENT` | Your Sumo Logic deployment. | `us1`, `us2`, `kr`, `eu`, `de`, `au`, `jp`, `ca`, `ch`, `fed`, `esc` |
| `-i ACCESS_ID` | Sumo Logic access ID. | `suXXXXXXXXXXXX` |
| `-o ORG_ID` | Sumo Logic org ID. | `00000000XXXXXXXX` |
| `-r REGION` | AWS home region, where the StackSets are administered. | `us-east-1` |

##### Optional

| Flag | Description | Default |
|:--|:--|:--|
| `-k ACCESS_KEY` | Sumo Logic access key. | Prompted, hidden input. |
| `-s, --stackset-name NAME` | The v2.x StackSet. | `SUMO-LOGIC-AWS-OBSERVABILITY` |
| `-n, --new-stackset-name NAME` | The new v3.1.0 StackSet. It must differ from `-s`. | `sumologic-awso-v310` |
| `-v VERSION` | Source version: `2.12`, `2.13`, `2.14`, `2.15`. | Detected from the first selected instance. |
| `-p AWS_PROFILE` | AWS CLI profile of the management account. | `default` |
| `--admin-role-arn ARN` | StackSet administration role. | The one of the v2.x StackSet. |
| `--execution-role NAME` | Execution role in the member accounts. | The one of the v2.x StackSet, else `AWSControlTowerExecution`. |
| `--all` or `--select` | Migrate every instance, or choose them one by one. | Asked. |
| `--repoint-subscriptions YES\|NO` | Answer to the Phase 9 question (instance phase 9) for every instance. | Asked once. |
| `--install-apps YES\|NO` | Install the Sumo Logic apps. `No` skips FER and metric rule cleanup. On `--resume` it also replaces the saved value (see [Parameters of the v3.1.0 StackSet](#parameters-of-the-v310-stackset)). | The value of the v2.x StackSet. |
| `--dry-run` | Lists the instances and the mapped parameters, and changes nothing. | Off |
| `--resume` | Continues an interrupted run. Requires `--state-file`. The StackSet names, home region, roles, and your answers are read from the state file, so `-s`, `-n` and `-r` aren't needed again. | Off |
| `--state-file PATH` | The run state file to continue. | — |

### Instance selection

In Phase 1, after the instances are listed, the script asks:

```
  Migrate all instances or select specific ones? (all/select) [all]:
```

- **`all`** (or press Enter) migrates every eligible instance.
- **`select`** shows a numbered row for each account and region, and you answer `y` or `n` for each.

Instances that are already v3.x, on an unsupported version, or not in `SUCCEEDED` status are skipped and shown with the reason. If none is left, the script exits without changes.

Instances are migrated in the order shown. Start with an instance you can easily check, for example one in a test account.

### Confirmation screen

Before it changes anything, the script prints the base parameters of the new StackSet in template order (Section 1 to Section 9, secrets masked) and the instances in the order they are migrated:

```
  Instances, in the order they are migrated (each one completely before the next):
    1. 285573938264/us-east-1  v2.15
    2. 285573938264/us-east-2  v2.15
    3. 537124934508/us-east-1  v2.15
```

If you didn't pass `--repoint-subscriptions`, it then asks the [Phase 9](#phase-9-re-point-leftover-log-group-subscriptions) question (instance phase 9) once, for every instance. It lists the changes it will make and asks you to type `yes`:

```
Changes that will be made:
  - v3 StackSet 'sumologic-awso-v310' is created (no instances yet).
  - AWSO FERs are renamed and disabled, AWSO metric rules deleted (once, organisation wide).
  - For each instance above, one at a time: RemoveOnDeleteStack=false and DeletionPolicy: Retain on v2, v3 instance
    created, sources moved to v3's role, subscription filters re-pointed (Yes), v2 drained,
    checks, then the v2 instance deleted from 'SUMO-LOGIC-AWS-OBSERVABILITY' (bucket, bucket policy, DLQ retained).
  - Instances not reached keep running on v2. 'SUMO-LOGIC-AWS-OBSERVABILITY' itself is not deleted.

Proceed? Type 'yes' to continue:
```

Anything other than `yes` stops with nothing changed. Before each instance's v3.1.0 deployment, the script prints that instance's overrides: its alias and the three bucket names of its region.

### Parameters of the v3.1.0 StackSet

Every instance takes its parameters from the v3.1.0 StackSet. The script passes only the account alias, your Sumo Logic access ID and key, and the three bucket names of the instance's region as overrides. Everything else, including `Section3aInstallObservabilityApps`, comes from the StackSet, which gets the values from the first run.

When the StackSet already exists (a resumed run, or a second run), the script compares its parameters with the saved ones of this run on every run, before it creates an instance. If they differ, it lists the differences, updates the StackSet, and then continues:

```
The parameters of 'sumologic-awso-v310' differ from this run. New instances use the StackSet's values:
  Section3aInstallObservabilityApps: StackSet has "Yes", this run wants "No"
Updating the parameters of 'sumologic-awso-v310' (instances already in it are not changed by this run)...
```

- Editing the parameters in the state file has the same effect, because the script compares against the saved ones.
- It stops with an error while an operation is running on the StackSet, because the parameters can't be changed then. Wait for the operation to end, then resume.
- Instances that already exist keep the parameters they were created with. To change one, remove it with `aws cloudformation delete-stack-instances --stack-set-name <v3 StackSet> --accounts <account> --regions <region> --no-retain-stacks` and resume.

#### Change `--install-apps` when you resume

Pass `--install-apps YES` or `NO` again with `--resume` to change your answer. The script prints `--install-apps No given on resume: saved setting was 'Yes', applying it to the saved parameters too.`, and applies it to the saved setting, the saved base parameters, and the saved parameters of instances that aren't deployed yet. The StackSet parameter check above then updates the StackSet. With `NO`, the FER and metric rule cleanup is skipped.

### State file and resume support

Every run writes two files:

| File | Purpose |
|:--|:--|
| `./awso_zeroloss_stackset_migration_<YYYYMMDD_HHMMSS>.log` | Plain-text log of the whole run. Keep it for Sumo Logic support. |
| `./awso_zeroloss_stackset_migration_<YYYYMMDD_HHMMSS>.json` | State file (mode 600) for the whole run: the settings, the instances and the progress of each (`pending`, `in_progress`, `done`, `failed`), the base parameters, the timing, and, for each instance, the phases done, the snapshot, and the mapped parameters. |

The state file holds your Sumo Logic access key. Delete it when the migration is complete.

If the script stops, run it again with `--resume` and the run state file. The StackSet name, home region, roles, version, and your answer to the Phase 9 question (instance phase 9) are read from it. Flags you pass again take precedence.

```bash
./MigrateAWSOStackSetToV3ZeroLoss.sh \
  -d <deployment> -i <access_id> -o <org_id> \
  --resume --state-file ./awso_zeroloss_stackset_migration_<timestamp>.json
```

The script skips the steps that are done and the instances that are `done`, and continues at the first other instance, at its first unfinished phase.

### If an instance fails

The run stops at the first failed instance, marks it `failed`, and prints where it stopped. The instances after it aren't touched.

| Instance phases done when it stopped | What the message says | State of your account |
|:--|:--|:--|
| Instance phase 12 is done | v2.x is deleted and v3.1.0 is running. Only the post-delete checks are left. | v3.1.0 delivers. Resume runs instance phase 13. |
| Instance phase 7 is done, instance phase 12 isn't | v3.1.0 is running and v2.x is still running too. | Both deliver, no data is lost. |
| Neither | v2.x is still running and no v3.1.0 instance was created. | No data is lost. |

If the v3.1.0 deployment fails in instance phase 7, the script restores load balancer logging, bucket notifications, and the FER names. The failed instance stays in the v3.1.0 StackSet as a record, although its stack was rolled back and deleted. On the next resume the script checks it: an existing instance is used only when its status is `CURRENT/SUCCEEDED` and its stack exists. Otherwise it stops with the `delete-stack-instances … --no-retain-stacks` command to remove the record. Fix the cause, remove the record, and resume. If the saved v3.1.0 stack no longer exists although instance phase 7 is marked done, the script runs instance phases 7 to 11 again.

If the delete in instance phase 12 fails, the script deletes the stack in the member account with `--retain-resources` for the blocked resources, and then removes the instance record from the v2.x StackSet. It stops if the instance is still in the StackSet afterwards.

### Clean up

For each migrated instance, review the resources that are kept. See [Clean up after the migration](#clean-up-after-the-migration) in the single-stack section. The v2.x StackSet itself isn't deleted. Delete it yourself once it has no instance you still need.

### Troubleshooting

| Error or warning | Cause | Resolution |
|:--|:--|:--|
| `StackSet '...' not found in <region>` | Wrong StackSet name or home region. | Check `-s` and `-r` against the AWS Console. |
| `... is SERVICE_MANAGED; this script supports SELF_MANAGED StackSets only` | The StackSet uses service-managed permissions. | Use the [single-stack migration](#single-stack-migrationsingle-account-and-region) per instance, or contact Sumo Logic support. |
| `StackSet '...' has a running operation` | Another StackSet operation is in progress. | Wait for it to finish, then run again. |
| `AWS credentials invalid` | The AWS session expired, or you aren't in the management account. | Sign in again and run from the account that owns the StackSet. |
| `Sumo Logic credentials invalid (HTTP 401)` | Wrong access ID or key, or the wrong deployment. | Check `-i`, `-k`, and `-d`. |
| `Cannot assume arn:aws:iam::<account>:role/<role>` | The trust policy of the execution role doesn't allow the management account. | Allow `sts:AssumeRole` from the management account, or pass `--execution-role`. |
| `The v3 StackSet name must differ from the v2 one` | `-n` is the same as `-s`. | Pass a different `-n`. |
| `Not enough FER quota` and exit code 2 | Fewer than 17 free FER slots. | Free the quota as listed, then resume. No instance was touched. |
| `v3 instance <account>/<region> ended with FAILED` | The v3.1.0 stack could not be created in that account and region. | Read the failed events of the instance, remove it from the v3.1.0 StackSet, fix the cause, and resume. v2.x is still running. |
| `<account>/<region> is still in '<StackSet>' after the delete` | The instance record is still in the v2.x StackSet. | Check the StackSet operations, then resume. |
| `The v3 StackSet '...' already has an instance for <account>/<region>, but it is not usable` | A failed create left an instance record in the v3.1.0 StackSet, or its stack is gone. | Remove it with the `delete-stack-instances … --no-retain-stacks` command in the message, then resume. v2.x is still running. |
| `The parameters of '...' differ from this run` | The v3.1.0 StackSet was created with other values than this run, for example another `--install-apps`. | The script updates the StackSet and continues. Instances that already exist keep their values: remove them and resume to apply the change. |
| `An operation is running on '...', so its parameters cannot be changed now` | A StackSet operation, for example a create that is still running, is in progress on the v3.1.0 StackSet. | Wait for it to end, then resume. |
| `Instance <account>/<region> stopped (exit N) after phases [...]` | A per-instance phase failed. | Read the log for the phase that failed. See the troubleshooting table in the single-stack section for the phase messages. Then resume. |
