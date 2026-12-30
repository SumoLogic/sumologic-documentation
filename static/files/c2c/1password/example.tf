resource "sumologic_cloud_to_cloud_source" "1password_source" {
  collector_id = sumologic_collector.collector.id
  schema_ref = {
    type = "1Password"
  }
  config = jsonencode({
    "name" : "1Pass",
    "requestEndpoint" : "api.1password.com",
    "clientId" : "<oauth-client-id>",
    "clientSecret" : "********",
    "pollingIntervalAuditEventsMin" : 5
  })

}
resource "sumologic_collector" "collector" {
  name        = "my-collector"
  description = "Just testing this"
}