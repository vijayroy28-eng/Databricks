# Databricks notebook source
# DBTITLE 1,Data Engineering Architecture and Scenario Interviews
# MAGIC %md
# MAGIC # Data Engineering Architecture and Scenario Interviews
# MAGIC
# MAGIC End-to-end design, reliability, CDC, streaming, data quality and production troubleshooting.

# COMMAND ----------

# DBTITLE 1,1. ETL vs ELT
# MAGIC %md
# MAGIC ## 1. ETL vs ELT
# MAGIC
# MAGIC ETL transforms before loading into the target. ELT loads raw/staged data first and transforms using destination/platform compute. Modern cloud lakehouse patterns commonly use ELT, retaining raw data for replay and audit.

# COMMAND ----------

# DBTITLE 1,2. CDC vs watermark
# MAGIC %md
# MAGIC ## 2. CDC vs watermark
# MAGIC
# MAGIC CDC captures inserts/updates/deletes from supported database change mechanisms or logs. Watermark ingestion uses a monotonically changing timestamp/ID to select rows after the last processed point. Watermarks need explicit delete handling and late-update strategy.

# COMMAND ----------

# DBTITLE 1,3. Late-arriving data
# MAGIC %md
# MAGIC ## 3. Late-arriving data
# MAGIC
# MAGIC Use ingestion timestamps, lookback windows, CDC, event-time watermarks and idempotent MERGE. Reprocess affected dates/keys and reconcile. Choose lookback from observed lateness and source guarantees.

# COMMAND ----------

# DBTITLE 1,4. Small-file problem
# MAGIC %md
# MAGIC ## 4. Small-file problem
# MAGIC
# MAGIC Many tiny files increase listing, metadata, planning and file-open overhead. Compact files, batch writes, avoid over-partitioning and use Delta OPTIMIZE where appropriate. File-size targets are workload-dependent, not a universal fixed number.

# COMMAND ----------

# DBTITLE 1,5. Partitioning vs bucketing
# MAGIC %md
# MAGIC ## 5. Partitioning vs bucketing
# MAGIC
# MAGIC Partitioning lays data into separate storage partitions, often by low/medium-cardinality filter columns such as date. Bucketing hashes rows into a fixed number of buckets in supported table formats/engines. Do not confuse bucketing with directory partitioning; evaluate support and actual query benefit.

# COMMAND ----------

# DBTITLE 1,6. Exactly-once processing
# MAGIC %md
# MAGIC ## 6. Exactly-once processing
# MAGIC
# MAGIC Exactly-once is end-to-end, not a single Spark switch. It requires replayable source offsets, checkpointing, idempotent/transactional sink writes, stable event IDs, deduplication and well-defined commit boundaries. Clarify whether the source/sink semantics actually support the guarantee.

# COMMAND ----------

# DBTITLE 1,7. Data quality checks
# MAGIC %md
# MAGIC ## 7. Data quality checks
# MAGIC
# MAGIC Examples: schema/type checks, required-field null checks, uniqueness, referential integrity, valid ranges, freshness, volume anomaly checks, reconciliation totals and business-rule checks. Route invalid rows to quarantine with reason and source metadata; alert on threshold breaches.

# COMMAND ----------

# DBTITLE 1,8. Production pipeline recovery
# MAGIC %md
# MAGIC ## 8. Production pipeline recovery
# MAGIC
# MAGIC Identify failed stage and last committed checkpoint. Confirm whether target writes were partial. Do not advance watermarks prematurely. Re-run idempotently from a safe checkpoint, reconcile counts/control totals, and preserve failure status and audit trail.

# COMMAND ----------

# DBTITLE 1,9. Design an Azure lakehouse
# MAGIC %md
# MAGIC ## 9. Design an Azure lakehouse
# MAGIC
# MAGIC Sources (SQL, APIs, SharePoint, files) → ADF/stream ingestion → ADLS Bronze → Databricks/PySpark Silver → Delta Gold → SQL/Power BI consumers.
# MAGIC
# MAGIC Cross-cutting: Unity Catalog, Key Vault/managed identity, monitoring, data quality, CI/CD and audit logging.

# COMMAND ----------

# DBTITLE 1,10. Job slows from 20 minutes to 2 hours
# MAGIC %md
# MAGIC ## 10. Databricks job slows from 20 minutes to 2 hours
# MAGIC
# MAGIC Compare input size and file count, identify slow stage in Spark UI, inspect long-tail tasks, skew, shuffle read/write, spill, executor CPU/memory, query plan, join strategy, partition sizing, caching and storage layout. Change the identified bottleneck rather than blindly scaling the cluster.

# COMMAND ----------

# DBTITLE 1,11. Processing billions of records
# MAGIC %md
# MAGIC ## 11. Processing billions of records
# MAGIC
# MAGIC Design for incremental ingestion, distributed compute, partition pruning, scalable file discovery, schema contracts, deduplication, checkpoint/replay, appropriate clustering/layout, observability, backpressure and cost/performance SLOs. Estimate throughput and data retention before choosing architecture.

# COMMAND ----------

# DBTITLE 1,12. PostgreSQL to Snowflake migration
# MAGIC %md
# MAGIC ## 12. PostgreSQL to Snowflake migration
# MAGIC
# MAGIC Profile source schema and volume; map types; establish full-load snapshot; stage files; load into Snowflake; validate counts, checksums and aggregates; capture ongoing CDC/changes; reconcile cutover window; switch consumers; retain rollback plan. Handle sequences, timestamps, JSON, precision, constraints and delete semantics.

# COMMAND ----------

# DBTITLE 1,13. Streaming clickstream architecture
# MAGIC %md
# MAGIC ## 13. Streaming clickstream architecture
# MAGIC
# MAGIC Application events → Kafka/Event Hubs → Structured Streaming → Bronze Delta → validation/deduplication/watermarks → Silver/Gold aggregates → analytics.
# MAGIC
# MAGIC Discuss event time vs processing time, checkpoints, replay, late events, schema registry/contracts, poison events and delivery semantics.

# COMMAND ----------

# DBTITLE 1,14. Production incident framework
# MAGIC %md
# MAGIC ## 14. Production incident answer framework
# MAGIC
# MAGIC Use this structure:
# MAGIC
# MAGIC 1. State impact and scope.
# MAGIC 2. Establish timeline and recent changes.
# MAGIC 3. Check source freshness/completeness.
# MAGIC 4. Trace counts through Bronze/Silver/Gold.
# MAGIC 5. Inspect logs, metrics and query plans.
# MAGIC 6. Identify root cause with evidence.
# MAGIC 7. Mitigate/rollback.
# MAGIC 8. Replay/reconcile data.
# MAGIC 9. Add prevention: tests, alert, runbook, idempotency or deployment guard.

# COMMAND ----------

# DBTITLE 1,15. System-design prompts
# MAGIC %md
# MAGIC ## 15. Practice system-design prompts
# MAGIC
# MAGIC 1. Build a multi-tenant ingestion platform for 200 databases.
# MAGIC 2. Process 10 million small files per day.
# MAGIC 3. Design CDC from PostgreSQL to Delta.
# MAGIC 4. Design daily employee snapshot comparison with additions/deletions.
# MAGIC 5. Build a metadata-driven ADF framework.
# MAGIC 6. Design data quality and reconciliation for financial reporting.
# MAGIC 7. Implement secure PII access and masking.
# MAGIC 8. Reduce a Databricks platform's cost by 30% without missing SLAs.