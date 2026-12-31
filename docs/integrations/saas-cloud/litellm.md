---
id: litellm
title: LiteLLM
sidebar_label: LiteLLM
description: The Sumo Logic app for LiteLLM provides visibility into LLM proxy usage, cost, latency, deployment health, and performance across OpenAI, Bedrock, Groq, and other providers.
---

import useBaseUrl from '@docusaurus/useBaseUrl';

<img src={useBaseUrl('img/send-data/litellm-icon.png')} alt="LiteLLM icon" width="45"/>

The Sumo Logic app for LiteLLM provides preconfigured dashboards to monitor request volume, latency, token consumption, spend, budget and rate limits, deployment and fallback health, infrastructure (Redis, Postgres), and user or route visibility. Use the app to track cost by team or API key, identify slow models, detect failures and fallbacks, and ensure your LLM proxy is running smoothly.

[LiteLLM](https://docs.litellm.ai/) is an open-source proxy that provides a unified interface to call 100+ LLM APIs (OpenAI, Anthropic, AWS Bedrock, Groq, and more). It routes requests, manages fallbacks, tracks budgets, and exposes Prometheus metrics for observability.

## Log and metric types

The Sumo Logic app for LiteLLM collects logs and metrics to provide comprehensive observability.

### Logs

LiteLLM sends request and response logs to Sumo Logic via the `sumologic` callback, which POSTs log entries as JSON to an HTTP Logs and Metrics Source. These logs include:

* Request details (model, route, user, team, API key)
* Response metadata (tokens, latency, cost)
* Error information (exception class, status, messages)
* Security and compliance data (guardrails, PII detection, geographic access)
* MCP (Model Context Protocol) and RAG activity

### Metrics

LiteLLM exposes Prometheus metrics at `/metrics/` which are scraped by the OpenTelemetry Collector. Metrics include:

* Request counts (total, failed, by model/team/user)
* Latency metrics (total latency, API latency, time to first token)
* Token usage (input, output, total tokens)
* Cost tracking (spend by model, team, user)
* Budget metrics (remaining budget, hours until reset)
* Deployment health (success, failures, fallbacks, state)
* Rate limits (remaining requests, remaining tokens)
* Infrastructure metrics (Redis, Postgres, queue sizes)

For more details on metrics, see the [LiteLLM Prometheus documentation](https://docs.litellm.ai/docs/proxy/prometheus).

## Prerequisites

Before setting up the LiteLLM app, ensure the following:

* **LiteLLM Proxy** is installed and running. See [LiteLLM documentation](https://docs.litellm.ai/docs/proxy/quick_start) for installation instructions.
* **OpenTelemetry Collector** is installed on the same host as LiteLLM or can access the LiteLLM `/metrics/` endpoint. See [OpenTelemetry Collector Installation](/docs/send-data/opentelemetry-collector/install-collector/).
* **LiteLLM Prometheus metrics** are enabled in your LiteLLM configuration.
* **Sumo Logic Installation Token** for registering the OTel Collector.

## Collection setup

import ConfigAppInstall from '../../reuse/apps/opentelemetry/config-app-install.md';

<ConfigAppInstall/>

### Step 1: Set up OpenTelemetry collector

import SetupColl from '../../reuse/apps/opentelemetry/set-up-collector.md';

<SetupColl/>

:::note
Select **locally managed collector** option while creating new OpenTelemetry collector.
:::

<img src='https://sumologic-app-data-v2.s3.amazonaws.com/dashboards/Kafka-OpenTelemetry/Kafka-Collector.png' style={{border:'1px solid gray'}} alt="Collector" />

### Step 2: Configure integration

In this step, you'll configure LiteLLM for logs and metrics collection.

#### 1. LiteLLM configuration

Add the following to your LiteLLM proxy configuration file (`/app/config.yaml` or your equivalent `litellm-config.yaml` path):

```yaml
litellm_settings:
  # Enable Prometheus metrics, OTel tracing, and Sumo Logic log callback
  callbacks: ["prometheus", "otel", "sumologic"]
  # Enable system-level Prometheus metrics (Redis, Postgres, self latency)
  service_callback: ["prometheus_system"]
  # Required for provider rate-limit headers (remaining requests/tokens metrics)
  return_response_headers: true
  # Enable end-user cost tracking in Prometheus metrics
  enable_end_user_cost_tracking_prometheus_only: true
  # Store audit logs in the database
  store_audit_logs: true
  # Initialize budget metrics on startup
  prometheus_initialize_budget_metrics: true
```

Set the following environment variable:

| Variable | Required | Description |
|:--|:--|:--|
| `PROMETHEUS_MULTIPROC_DIR` | Yes | Directory for Prometheus multiprocess metric aggregation. Set to `/prometheus_multiproc`. The directory needs to exist before LiteLLM starts. Required when running LiteLLM with multiple workers. |

---

#### 2. Logs collection

LiteLLM sends logs directly to Sumo Logic via HTTP using the `sumologic` callback.

**Create HTTP Logs and Metrics Source in Sumo Logic**

1. [**New UI**](/docs/get-started/sumo-logic-ui). In the Sumo Logic main menu select **Data Management**, and then under **Data Collection** select **Collection**. You can also use the search bar at the top of the screen and enter **Collection**.<br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select **Manage Data > Collection > Collection**.
1. Click **Add Collector**.
1. Click **Hosted Collector**.
1. Provide a **Name** for the Collector. **Description** is optional.
1. **Category**. Enter any string to tag the logs collected from this Collector. This Source Category value is stored in a searchable metadata field called `_sourceCategory`.
1. Click the **+Add Field** link in the **Fields** section. Add any fields you want to associate with this Collector; each field needs a name (key) and value.
1. **Time Zone**. Set the default time zone when it is not extracted from the log timestamp.
1. Review your input and click **Save**.
1. In the Collectors page, click **Add Source** next to the hosted collector you just created.
1. Select **HTTP Logs & Metrics**.
1. Enter a **Name** to display for the Source. **Description** is optional.
1. **Source Category**. Enter a value such as `litellm/logs`. This value is stored in the `_sourceCategory` metadata field.
1. **Fields/Metadata**. Click **+Add** to define any additional fields you want to associate.
1. Click **Save**.
1. In the **HTTP Source Address** dialog box, copy the generated **Source URL**. You will use this as the value for `SUMOLOGIC_WEBHOOK_URL` in LiteLLM.

**Configure LiteLLM to send logs to HTTP endpoint**

Set the following environment variables for LiteLLM:

| Variable | Required | Description |
|:--|:--|:--|
| `SUMOLOGIC_WEBHOOK_URL` | Yes | HTTP Source URL copied from above. Used by the `sumologic` callback to POST log entries. |
| `GENERIC_LOGGER_ENDPOINT` | Yes | Set to the same value as `SUMOLOGIC_WEBHOOK_URL`. Required by the LiteLLM generic logger fallback. |

Add the environment variables to your `litellm-config.yaml`:

```yaml
environment_variables:
  SUMOLOGIC_WEBHOOK_URL: os.environ/SUMOLOGIC_WEBHOOK_URL
  GENERIC_LOGGER_ENDPOINT: os.environ/GENERIC_LOGGER_ENDPOINT
```

---

#### 3. Metrics collection

LiteLLM exposes Prometheus metrics at `/metrics/`, which are scraped by the OpenTelemetry Collector and forwarded to Sumo Logic.

**Configure Prometheus metrics in LiteLLM**

Configure the `prometheus_metrics_config` block to control which metrics and labels are exposed at `/metrics/`. Add the following to your `litellm-config.yaml`:

<details>
<summary><strong>Click to expand prometheus_metrics_config</strong></summary>

```yaml
prometheus_metrics_config:
  - group: "proxy_total_requests"
    metrics:
      - "litellm_proxy_total_requests_metric"
    include_labels:
      - "api_key_alias"
      - "end_user"
      - "hashed_api_key"
      - "requested_model"
      - "route"
      - "status_code"
      - "team"
      - "team_alias"
      - "user"
      - "user_email"

  - group: "proxy_failed_requests"
    metrics:
      - "litellm_proxy_failed_requests_metric"
    include_labels:
      - "api_key_alias"
      - "end_user"
      - "exception_class"
      - "exception_status"
      - "hashed_api_key"
      - "requested_model"
      - "route"
      - "team"
      - "team_alias"
      - "user"
      - "user_email"

  - group: "latency_metrics"
    metrics:
      - "litellm_request_total_latency_metric"
      - "litellm_llm_api_latency_metric"
    include_labels:
      - "api_key_alias"
      - "end_user"
      - "hashed_api_key"
      - "model"
      - "requested_model"
      - "team"
      - "team_alias"
      - "user"

  - group: "token_metrics"
    metrics:
      - "litellm_input_tokens_metric"
      - "litellm_output_tokens_metric"
      - "litellm_total_tokens_metric"
    include_labels:
      - "end_user"
      - "hashed_api_key"
      - "api_key_alias"
      - "requested_model"
      - "team"
      - "team_alias"
      - "user"
      - "model"

  - group: "team_budget_metrics"
    metrics:
      - "litellm_remaining_team_budget_metric"
      - "litellm_team_max_budget_metric"
      - "litellm_team_budget_remaining_hours_metric"
    include_labels:
      - "team"
      - "team_alias"

  - group: "spend_metrics"
    metrics:
      - "litellm_spend_metric"
    include_labels:
      - "end_user"
      - "hashed_api_key"
      - "api_key_alias"
      - "model"
      - "team"
      - "team_alias"
      - "user"

  - group: "api_key_budget_metrics"
    metrics:
      - "litellm_api_key_max_budget_metric"
      - "litellm_remaining_api_key_budget_metric"
      - "litellm_api_key_budget_remaining_hours_metric"
    include_labels:
      - "hashed_api_key"
      - "api_key_alias"

  # Note: api_key_rate_limit_metrics and callback_logging_metrics
  # are not available in the current LiteLLM version

  - group: "deployment_success_responses_metric"
    metrics:
      - "litellm_deployment_success_responses"
    include_labels:
      - "requested_model"
      - "litellm_model_name"
      - "model_id"
      - "api_base"
      - "api_provider"
      - "hashed_api_key"
      - "api_key_alias"
      - "team"
      - "team_alias"

  - group: "deployment_failure_responses_metric"
    metrics:
      - "litellm_deployment_failure_responses"
    include_labels:
      - "requested_model"
      - "litellm_model_name"
      - "model_id"
      - "api_base"
      - "api_provider"
      - "hashed_api_key"
      - "api_key_alias"
      - "team"
      - "team_alias"
      - "exception_status"
      - "exception_class"

  - group: "deployment_total_requests_metric"
    metrics:
      - "litellm_deployment_total_requests"
    include_labels:
      - "requested_model"
      - "litellm_model_name"
      - "model_id"
      - "api_base"
      - "api_provider"
      - "hashed_api_key"
      - "api_key_alias"
      - "team"
      - "team_alias"

  - group: "provider_rate_limit_metrics"
    metrics:
      - "litellm_remaining_requests_metric"
      - "litellm_remaining_tokens_metric"
    include_labels:
      - "model_group"
      - "api_provider"
      - "api_base"
      - "litellm_model_name"
      - "hashed_api_key"
      - "api_key_alias"

  - group: "deployment_state_metric"
    metrics:
      - "litellm_deployment_state"
    include_labels:
      - "litellm_model_name"
      - "model_id"
      - "api_base"
      - "api_provider"

  - group: "deployment_latency_per_output_token_metric"
    metrics:
      - "litellm_deployment_latency_per_output_token"
    include_labels:
      - "litellm_model_name"
      - "model_id"
      - "api_base"
      - "api_provider"
      - "hashed_api_key"
      - "api_key_alias"
      - "team"
      - "team_alias"

  - group: "deployment_cooled_down_metric"
    metrics:
      - "litellm_deployment_cooled_down"
    include_labels:
      - "litellm_model_name"
      - "model_id"
      - "api_base"
      - "api_provider"

  - group: "fallback_metrics"
    metrics:
      - "litellm_deployment_successful_fallbacks"
      - "litellm_deployment_failed_fallbacks"
    include_labels:
      - "requested_model"
      - "fallback_model"
      - "hashed_api_key"
      - "api_key_alias"
      - "team"
      - "team_alias"
      - "exception_status"
      - "exception_class"

  - group: "request_counting_metrics"
    metrics:
      - "litellm_requests_metric"
    include_labels:
      - "end_user"
      - "hashed_api_key"
      - "api_key_alias"
      - "model"
      - "team"
      - "team_alias"
      - "user"
      - "user_email"

  - group: "overhead_latency_metric"
    metrics:
      - "litellm_overhead_latency_metric"
    include_labels:
      - "model_group"
      - "api_provider"
      - "api_base"
      - "litellm_model_name"
      - "hashed_api_key"
      - "api_key_alias"

  - group: "time_to_first_token_metric"
    metrics:
      - "litellm_llm_api_time_to_first_token_metric"
    include_labels:
      - "model"
      - "hashed_api_key"
      - "api_key_alias"
      - "team"
      - "team_alias"

  - group: "system_health_metrics"
    metrics:
      - "litellm_pod_lock_manager_size"
      - "litellm_in_memory_daily_spend_update_queue_size"
      - "litellm_redis_daily_spend_update_queue_size"
      - "litellm_in_memory_spend_update_queue_size"
      - "litellm_redis_spend_update_queue_size"
```

</details>

:::note
The `prometheus_metrics_config` block controls which labels are emitted per metric group. Labels not listed in `include_labels` will be stripped from the metric series. Ensure all labels used in dashboard panel queries are included in the corresponding group.
:::

**Set up environment variable for OpenTelemetry Collector**

Set the following environment variable:

| Variable | Required | Description |
|:--|:--|:--|
| `SUMOLOGIC_INSTALLATION_TOKEN` | Yes | Installation token used by the `sumologic` extension to register the collector identity with Sumo Logic. Get this from Sumo Logic under **Manage Data > Collection > Collection**. |

**Configure OpenTelemetry Collector**

Create the OpenTelemetry Collector configuration file (`litellm.yaml`) with the following content. This configuration scrapes Prometheus metrics from LiteLLM and forwards them to Sumo Logic:

```yaml
extensions:
  sumologic:
    installation_token: ${SUMOLOGIC_INSTALLATION_TOKEN}
    collector_name: litellm-otel-collector

receivers:
  prometheus:
    config:
      scrape_configs:
        - job_name: 'litellm'
          scrape_interval: 30s
          metrics_path: '/metrics/'
          static_configs:
            - targets: ['localhost:4000']

processors:
  memory_limiter:
    check_interval: 1s
    limit_mib: 512
  resourcedetection/system:
    detectors: ["system"]
    system:
      hostname_sources: ["os"]
  resource/common:
    attributes:
      - key: sumo.datasource
        value: litellm-metrics
        action: upsert
      - key: _sourceCategory
        value: otel/litellm/metrics
        action: upsert
      - key: service.name
        value: litellm-proxy
        action: upsert
      - key: deployment.environment
        value: production
        action: upsert
  resource/sumologic:
    attributes:
      - key: cloud.availability_zone
        action: delete
      - key: k8s.pod.uid
        action: delete

exporters:
  sumologic:
    metric_format: prometheus
    sending_queue:
      queue_size: 2048000
      batch:
        flush_timeout: 5s
        min_size: 2048

service:
  extensions: [sumologic]
  pipelines:
    metrics:
      receivers: [prometheus]
      processors: [memory_limiter, resourcedetection/system, resource/common, resource/sumologic]
      exporters: [sumologic]
```

:::note
- Adjust the `targets` field if LiteLLM runs on a different host or port (default is `localhost:4000`)
- Do not change `_sourceCategory` (`otel/litellm/metrics`) or `deployment.environment` values unless you modify dashboard template variables
- The collector saves credentials in `/root/.sumologic-otel-collector`. Persist this directory across restarts
:::

This configuration file will be placed in the appropriate directory based on your platform in Step 3.

### Step 3: Send logs and metrics to Sumo Logic

import LogsIntro from '../../reuse/apps/opentelemetry/send-logs-intro.md';

<LogsIntro/>

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

<Tabs
  className="unique-tabs"
  defaultValue="Linux"
  values={[
    {label: 'Linux', value: 'Linux'},
    {label: 'Windows', value: 'Windows'},
    {label: 'macOS', value: 'macOS'},
    {label: 'Chef', value: 'Chef'},
    {label: 'Ansible', value: 'Ansible'},
    {label: 'Puppet', value: 'Puppet'},
  ]}>

<TabItem value="Linux">

1. Create the OTel collector configuration file at `/etc/otelcol-sumo/conf.d/litellm.yaml` with the configuration provided in Step 2.
2. Restart the collector using:
  ```sh
  sudo systemctl restart otelcol-sumo
  ```

</TabItem>
<TabItem value="Windows">

1. Create the OTel collector configuration file at `C:\ProgramData\Sumo Logic\OpenTelemetry Collector\config\conf.d\litellm.yaml` with the configuration provided in Step 2.
2. Restart the collector using:
  ```sh
  Restart-Service -Name OtelcolSumo
  ```

</TabItem>
<TabItem value="macOS">

1. Create the OTel collector configuration file at `/etc/otelcol-sumo/conf.d/litellm.yaml` with the configuration provided in Step 2.
2. Restart the otelcol-sumo process using the below command:
  ```sh
  otelcol-sumo --config /etc/otelcol-sumo/sumologic.yaml --config "glob:/etc/otelcol-sumo/conf.d/*.yaml"
  ```

</TabItem>
<TabItem value="Chef">

import ChefEnv from '../../reuse/apps/opentelemetry/chef-with-env.md';

<ChefEnv/>

</TabItem>

<TabItem value="Ansible">

import AnsEnv from '../../reuse/apps/opentelemetry/ansible-with-env.md';

<AnsEnv/>

</TabItem>

<TabItem value="Puppet">

import PuppetEnv from '../../reuse/apps/opentelemetry/puppet-with-env.md';

<PuppetEnv/>

</TabItem>
</Tabs>

import LogsOutro from '../../reuse/apps/opentelemetry/send-logs-outro.md';

<LogsOutro/>

## Viewing the LiteLLM dashboards

All dashboards have a set of filters that you can apply to the entire dashboard. Use these filters to drill down and examine the data to a granular level. You can change the time range for a dashboard or panel by selecting a predefined interval from a drop-down list, choosing a recently used time range, or specifying custom dates and times. Learn more.

You can use template variables to drill down and examine the data on a granular level. For more information, see [Filtering Dashboards with Template Variables](/docs/dashboards/filter-template-variables/).

Most Next-Gen apps allow you to provide the scope at the installation time and are comprised of a key (`_sourceCategory` by default) and a default value for this key. Based on your input, the app dashboards will be parameterized with a dashboard variable, allowing you to change the dataset queried by all panels. This eliminates the need to create multiple copies of the same dashboard with different queries.

### Overview

The **LiteLLM - Overview** dashboard provides the following view. Headline spend, request, token, user, reliability and cache indicators for the LiteLLM gateway, with explicit cost-recording status, metric definitions and data limitations. Request = one log record; Spend = sum of response_cost recorded by LiteLLM; Active user = distinct non-blank end_user.

<img src="https://sumologic-app-data-v2.s3.us-east-1.amazonaws.com/dashboards/Litellm/LiteLLM-Overview.png" alt="LiteLLM - Overview" style={{border: '1px solid gray'}} width="800" />

### Traffic and requests

The **LiteLLM - Traffic and Requests** dashboard provides the following view. Proxy request volume, route and status mix, LLM request mix by model, team, user and API key, and proxy failures with failure rate. Definitions: a request is one count of litellm_proxy_total_requests_metric_total and a failed request is one count of litellm_proxy_failed_requests_metric_total. Series without a user, team, route or model label (shown as None or blank) appear as their own group and are not dropped. Limitations: API requests are not conversation turns. The data has no session or conversation identifier, so turns per conversation cannot be measured. That needs a session or conversation id logged on every request. These request metrics carry no cost or token values, so spend is not shown here. Provider is not a label on these metrics, so there is no provider filter.

<img src="https://sumologic-app-data-v2.s3.us-east-1.amazonaws.com/dashboards/Litellm/LiteLLM-Traffic-and-Requests.png" alt="LiteLLM - Traffic and Requests" style={{border: '1px solid gray'}} width="800" />

### End user spend

The **LiteLLM - End User Spend** dashboard provides the following view. Attributes recorded LLM spend, requests and tokens to end users, teams and providers, with per-user distribution, dormancy and baseline-relative anomaly detection. Spend is the recorded response_cost (cache hits are recorded as 0 USD). Requests without an end user id are grouped as (unattributed), unknown models as (no model), and keys without a team as (no team).

<img src="https://sumologic-app-data-v2.s3.us-east-1.amazonaws.com/dashboards/Litellm/LiteLLM-End-User-Spend.png" alt="LiteLLM - End User Spend" style={{border: '1px solid gray'}} width="800" />

### Spend, token economics and deployment health

The **LiteLLM - Spend, Token Economics and Deployment Health** dashboard provides the following view. Spend visibility and cost control for LiteLLM. It covers recorded spend by model, user and team; daily trends against the prior day and week; per-user ranking; model token economics; detected anomalies against a rolling baseline; and deployment health by provider. Turns per conversation are NOT measured: the data has no session or conversation id, and API requests are not conversation turns.

<img src="https://sumologic-app-data-v2.s3.us-east-1.amazonaws.com/dashboards/Litellm/LiteLLM-Spend-Token-Economics-and-Deployment-Health.png" alt="LiteLLM - Spend, Token Economics and Deployment Health" style={{border: '1px solid gray'}} width="800" />

### Chargeback and cost integrity

The **LiteLLM - Chargeback and Cost Integrity** dashboard provides the following view. Compares original list cost with final chargeback cost after margins and discounts, and tracks requests where LiteLLM could not calculate a response cost. Billable totals use cost_breakdown values and exclude cache hits, which are not billed. Spend elsewhere means the recorded response_cost value. Missing team, user, model or provider values are shown as their own group.

<img src="https://sumologic-app-data-v2.s3.us-east-1.amazonaws.com/dashboards/Litellm/LiteLLM-Chargeback-and-Cost-Integrity.png" alt="LiteLLM - Chargeback and Cost Integrity" style={{border: '1px solid gray'}} width="800" />

### Usage attribution and traffic mix

The **LiteLLM - Usage Attribution and Traffic Mix** dashboard provides the following view. Attributes recorded spend (response_cost) to request tags, environments, key purpose, tier and service accounts, and shows the mix of call types, request routes and streaming modes. Tagging uses x-litellm-tags or the first request tag; automatic User-Agent tags are not counted as business tags. Turns per conversation cannot be measured: no session or conversation id is logged, so a session_id or conversation_id must be added to every request.

<img src="https://sumologic-app-data-v2.s3.us-east-1.amazonaws.com/dashboards/Litellm/LiteLLM-Usage-Attribution-and-Traffic-Mix.png" alt="LiteLLM - Usage Attribution and Traffic Mix" style={{border: '1px solid gray'}} width="800" />

### User agent analysis

The **LiteLLM - User Agent Analysis** dashboard provides the following view. Shows which client SDKs, runtimes, operating systems and versions call the LiteLLM proxy, their failure and retry behaviour, and the spend they drive. User agent comes from the top-level user_agent field, falling back to the request header; records without one are grouped as (no user agent). The approved client list used for flagging is an editable assumption.

<img src="https://sumologic-app-data-v2.s3.us-east-1.amazonaws.com/dashboards/Litellm/LiteLLM-User-Agent-Analysis.png" alt="LiteLLM - User Agent Analysis" style={{border: '1px solid gray'}} width="800" />

### Latency and performance

The **LiteLLM - Latency and Performance** dashboard provides the following view. Shows which layer slows LiteLLM requests: end-to-end, LLM provider, time to first token, proxy overhead, router, pre-call hooks, auth, Postgres, Redis, batch DB writes and internal self calls. Panels use histogram bucket shares because the latency _sum and _count series are dormant, so no averages or exact percentiles are shown. The data has no session or conversation id, so requests are not conversation turns and turns per conversation cannot be measured until a session or conversation id is logged on every request.

<img src="https://sumologic-app-data-v2.s3.us-east-1.amazonaws.com/dashboards/Litellm/LiteLLM-Latency-and-Performance.png" alt="LiteLLM - Latency and Performance" style={{border: '1px solid gray'}} width="800" />

### Performance and cache

The **LiteLLM - Performance and Cache** dashboard provides comprehensive performance monitoring for LiteLLM including response times, token throughput, streaming performance, LiteLLM overhead tracking, cache analytics, vector store latency, and MCP tool performance for SRE and platform engineers.

<img src="https://sumologic-app-data-v2.s3.us-east-1.amazonaws.com/dashboards/Litellm/LiteLLM-Performance-and-Cache.png" alt="LiteLLM - Performance and Cache" style={{border: '1px solid gray'}} width="800" />

### Budget, quota and rate limits

The **LiteLLM - Budget, Quota and Rate Limits** dashboard provides the following view. Tracks API key and team budget headroom, consumed budget (calculated as max budget minus remaining budget from recorded gauges; resets cause step changes), hours to budget reset, per-model request and token rate-limit headroom, and budget reset job health. Limitations: these metrics carry no user or provider label, so per-user and per-provider budget views are not possible here. Anomaly panels show detected anomalies, not confirmed incidents. Turns per conversation cannot be measured because no session or conversation id is recorded; that needs a session or conversation id logged on every request.

<img src="https://sumologic-app-data-v2.s3.us-east-1.amazonaws.com/dashboards/Litellm/LiteLLM-Budget-Quota-and-Rate-Limits.png" alt="LiteLLM - Budget, Quota and Rate Limits" style={{border: '1px solid gray'}} width="800" />

### Tag analysis

The **LiteLLM - Tag Analysis** dashboard provides comprehensive cost tracking for LiteLLM including LLM costs, MCP tool costs, prompt version comparison, tag-based attribution, batch operations, end-user costs, budget monitoring, and cache savings analysis.

<img src="https://sumologic-app-data-v2.s3.us-east-1.amazonaws.com/dashboards/Litellm/LiteLLM-Tag-Analysis.png" alt="LiteLLM - Tag Analysis" style={{border: '1px solid gray'}} width="800" />

### Deployment and fallback health

The **LiteLLM - Deployment and Fallback Health** dashboard provides the following view. Deployment health and fallbacks: which deployments are healthy, cooled down or failing, and how often a fallback saved a request.

<img src="https://sumologic-app-data-v2.s3.us-east-1.amazonaws.com/dashboards/Litellm/LiteLLM-Deployment-and-Fallback-Health.png" alt="LiteLLM - Deployment and Fallback Health" style={{border: '1px solid gray'}} width="800" />

### Infrastructure and callback pipeline

The **LiteLLM - Infrastructure and Callback Pipeline** dashboard provides the following view. Backend dependency activity for Postgres, spend-log batch writes to the DB, the router, internal self calls and the pod lock manager, plus failures in Redis and the callback logging pipeline. Callback failures create blind spots in spend and usage telemetry. Latency histograms for these components are dormant, so this dashboard shows no latency panels.

<img src="https://sumologic-app-data-v2.s3.us-east-1.amazonaws.com/dashboards/Litellm/LiteLLM-Infrastructure-and-Callback-Pipeline.png" alt="LiteLLM - Infrastructure and Callback Pipeline" style={{border: '1px solid gray'}} width="800" />

### Error analysis and debugging

The **LiteLLM - Error Analysis and Debugging** dashboard provides comprehensive error tracking and debugging for LiteLLM including error rates, trace IDs for distributed tracing, cost failure debugging, end-user error patterns, IP-based network analysis, and detailed failure investigation.

<img src="https://sumologic-app-data-v2.s3.us-east-1.amazonaws.com/dashboards/Litellm/LiteLLM-Error-Analysis-and-Debugging.png" alt="LiteLLM - Error Analysis and Debugging" style={{border: '1px solid gray'}} width="800" />

### Security and compliance

The **LiteLLM - Security and Compliance** dashboard provides comprehensive security monitoring for LiteLLM including detailed guardrail analytics, entity masking & PII detection, geographic access patterns, network security analysis, and compliance tracking for security teams and compliance officers.

<img src="https://sumologic-app-data-v2.s3.us-east-1.amazonaws.com/dashboards/Litellm/LiteLLM-Security-and-Compliance.png" alt="LiteLLM - Security and Compliance" style={{border: '1px solid gray'}} width="800" />

### MCP overview

The **LiteLLM - MCP Overview** dashboard provides comprehensive monitoring for LiteLLM advanced features including MCP tool call analytics, prompt management & A/B testing, vector store & RAG performance, and request tags classification for ML engineers and feature developers.

<img src="https://sumologic-app-data-v2.s3.us-east-1.amazonaws.com/dashboards/Litellm/LiteLLM-MCP-Overview.png" alt="LiteLLM - MCP Overview" style={{border: '1px solid gray'}} width="800" />

### Vector store and RAG

The **LiteLLM - Vector Store and RAG** dashboard provides the following view. Tracks vector store search operations and RAG-augmented completions: search volume, failure rate, retrieval score quality, source files, endpoint hosts and retrieval latency (response_time in seconds). Limitations: search records carry no user, team or model identifiers, so user and model filters only narrow the RAG completion panels and no team filter is offered. Search cost is not recorded because LiteLLM cost calculation fails for search calls; that gap is shown as its own panel, and no cost values are estimated.

<img src="https://sumologic-app-data-v2.s3.us-east-1.amazonaws.com/dashboards/Litellm/LiteLLM-Vector-Store-and-RAG.png" alt="LiteLLM - Vector Store and RAG" style={{border: '1px solid gray'}} width="800" />

## Create monitors for LiteLLM app

import CreateMonitors from '../../reuse/apps/create-monitors.md';

<CreateMonitors/>

### LiteLLM alerts

| Name | Description | Alert Condition                                     | Recover Condition                                       |
|:--|:--|:----------------------------------------------------|:--------------------------------------------------------|
| `LiteLLM - Callback Failures` | This alert is triggered when the callback logging failure rate exceeds the threshold, indicating issues with observability pipelines such as logging or webhook callbacks. | Count > 0.01                                        | Count < = 0.01                                          |
| `LiteLLM - High End-to-End Latency` | This alert is triggered when the average end-to-end request latency exceeds 25 seconds (warning) or 30 seconds (critical). High latency can indicate slow upstream LLM providers, network issues, or proxy overload. | Warning: Count > 25000ms, Critical: Count > 30000ms | Warning: Count < = 25000ms, Critical: Count < = 30000ms |
| `LiteLLM - High Global Error Rate` | This alert is triggered when the percentage of failed requests relative to total requests exceeds 5%. A high error rate may indicate upstream provider outages, misconfigured routes, or authentication issues. | Count > 5%                                          | Count < = 5%                                            |
| `LiteLLM - Proxy Down No Traffic` | This alert is triggered when no proxy traffic is detected, indicating the LiteLLM proxy may be down or unreachable. | Count < = 0                                         | Count > 0                                               |
| `LiteLLM - Team Budget Exhausted` | This alert is triggered when the remaining budget for any team drops to zero or below, indicating the team has exhausted its allocated spend and new requests may be rejected. | Count < = 0                                         | Count > 0                                               |

## Installing the LiteLLM app

import AppInstall from '../../reuse/apps/app-install-v2.md';

<AppInstall/>

## Upgrading the LiteLLM app

import AppUpdate from '../../reuse/apps/app-update.md';

<AppUpdate/>

## Uninstalling the LiteLLM app

import AppUninstall from '../../reuse/apps/app-uninstall.md';

<AppUninstall/>
