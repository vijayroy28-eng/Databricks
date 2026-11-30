# Databricks notebook source
# DBTITLE 1,Azure Data Engineering Interview Preparation
# MAGIC %md
# MAGIC # Azure Data Engineering Interview Preparation
# MAGIC
# MAGIC ADF, ADLS Gen2, identity, orchestration, incremental ingestion and production operations.

# COMMAND ----------

# DBTITLE 1,1. ADF components
# MAGIC %md
# MAGIC ## 1. ADF components
# MAGIC
# MAGIC - Pipeline: workflow container.
# MAGIC - Activity: individual operation.
# MAGIC - Dataset: describes the data structure/location used by an activity.
# MAGIC - Linked service: connection information and authentication.
# MAGIC - Integration Runtime: compute/connectivity infrastructure.
# MAGIC - Trigger: starts pipeline execution.

# COMMAND ----------

# DBTITLE 1,2. Integration Runtime types
# MAGIC %md
# MAGIC ## 2. Integration Runtime types
# MAGIC
# MAGIC - Azure IR: cloud data movement and supported activity execution.
# MAGIC - Self-hosted IR: connectivity to private/on-premises networks.
# MAGIC - Azure-SSIS IR: runs SSIS packages in Azure.

# COMMAND ----------

# DBTITLE 1,3. Parameters vs variables
# MAGIC %md
# MAGIC ## 3. Parameters vs variables
# MAGIC
# MAGIC Parameters are inputs to a pipeline/dataset and are generally immutable during a run. Variables are pipeline-scoped values that can be changed during execution. Use parameters for reusable folder names, dates and environment values; variables for counters and intermediate flags.

# COMMAND ----------

# DBTITLE 1,4. Watermark incremental load
# MAGIC %md
# MAGIC ## 4. Watermark incremental load
# MAGIC
# MAGIC Pattern:
# MAGIC
# MAGIC 1. Lookup last successful watermark.
# MAGIC 2. Capture a fixed upper watermark for this run.
# MAGIC 3. Extract `modified_at > lower AND modified_at <= upper`.
# MAGIC 4. Land data in Bronze.
# MAGIC 5. Transform/load destination.
# MAGIC 6. Validate success.
# MAGIC 7. Update watermark only after successful commit.
# MAGIC
# MAGIC ```sql
# MAGIC SELECT *
# MAGIC FROM source_employee
# MAGIC WHERE modified_at > @last_watermark
# MAGIC   AND modified_at <= @current_watermark;
# MAGIC ```
# MAGIC
# MAGIC Use a stable upper bound, idempotent destination writes, and a plan for deletes/late updates. A timestamp watermark alone does not reliably capture hard deletes.

# COMMAND ----------

# DBTITLE 1,5. ADF triggers
# MAGIC %md
# MAGIC ## 5. ADF triggers
# MAGIC
# MAGIC - Schedule: runs at specified times/recurrence.
# MAGIC - Tumbling Window: fixed, contiguous time windows with dependencies and rerun semantics.
# MAGIC - Event-based: responds to configured storage events such as file arrival.

# COMMAND ----------

# DBTITLE 1,6. Failure handling
# MAGIC %md
# MAGIC ## 6. Failure handling
# MAGIC
# MAGIC Use failure dependencies to capture error details and invoke Logic Apps/Azure Functions or another notification service. Log pipeline name, run ID, activity, error, source file and timestamp. Retry transient failures only. Preserve the true failed pipeline status rather than masking it as success.

# COMMAND ----------

# DBTITLE 1,7. Blob Storage vs ADLS Gen2
# MAGIC %md
# MAGIC ## 7. Blob Storage vs ADLS Gen2
# MAGIC
# MAGIC ADLS Gen2 is Blob Storage with hierarchical namespace capabilities enabled. It supports directory/file semantics and POSIX-style ACLs useful for analytics data lakes. Both support object storage; access and feature behavior depend on account configuration.

# COMMAND ----------

# DBTITLE 1,8. Secure Databricks access to ADLS
# MAGIC %md
# MAGIC ## 8. Secure Databricks access to ADLS
# MAGIC
# MAGIC A modern Unity Catalog pattern:
# MAGIC
# MAGIC 1. Create an Azure Databricks Access Connector.
# MAGIC 2. Use its managed identity.
# MAGIC 3. Grant required Storage Blob Data permissions.
# MAGIC 4. Create a Unity Catalog storage credential.
# MAGIC 5. Create an external location for the ADLS path.
# MAGIC 6. Grant least-privilege access to groups/users.
# MAGIC
# MAGIC Avoid embedding account keys in notebooks.

# COMMAND ----------

# DBTITLE 1,9. Key Vault
# MAGIC %md
# MAGIC ## 9. Key Vault
# MAGIC
# MAGIC Stores secrets, keys and certificates. Use managed identity or service principal integration to retrieve authorized secrets. Authentication verifies identity; authorization determines permitted actions.

# COMMAND ----------

# DBTITLE 1,10. Ingest SharePoint files to ADLS
# MAGIC %md
# MAGIC ## 10. Ingest SharePoint files to ADLS
# MAGIC
# MAGIC Choose a supported SharePoint connector/authentication method for the tenant and source. Configure linked service credentials, dataset/file path and Copy Activity. If connector limitations apply, use Microsoft Graph through a supported REST/HTTP integration or an Azure Function intermediary. Land files in ADLS with source metadata, validate counts and implement retries. Do not assume every SharePoint list/library path behaves like a normal file system.

# COMMAND ----------

# DBTITLE 1,11. Process millions of small files
# MAGIC %md
# MAGIC ## 11. Process millions of small files
# MAGIC
# MAGIC Profile file sizes and layout. Filter by partition/path/metadata, avoid repeated full listings, ingest incrementally (for example Auto Loader where suitable), batch where possible, compact Delta output, control output partitioning and monitor file discovery/metadata overhead.

# COMMAND ----------

# DBTITLE 1,12. Troubleshoot access denied
# MAGIC %md
# MAGIC ## 12. Troubleshoot access denied
# MAGIC
# MAGIC Check the identity actually used by the linked service/compute. Verify RBAC roles, ADLS ACLs on every parent directory, storage firewall/private endpoint/DNS, credential validity, tenant settings and exact path. RBAC and ACLs are separate layers and both may matter.

# COMMAND ----------

# DBTITLE 1,13. Practice prompts
# MAGIC %md
# MAGIC ## 13. Practice prompts
# MAGIC
# MAGIC 1. Design metadata-driven ingestion for 200 source tables.
# MAGIC 2. Build a reusable pipeline with dynamic schema/table parameters.
# MAGIC 3. Process only newly arrived files.
# MAGIC 4. Recover safely after a partial copy.
# MAGIC 5. Handle API pagination and rate limits.
# MAGIC 6. Explain Self-hosted IR high availability.
# MAGIC 7. Secure storage access without account keys.
# MAGIC 8. Implement daily reconciliation and failure alerting.