# Databricks notebook source
# DBTITLE 1,Databricks and Delta Lake Interview Preparation
# MAGIC %md
# MAGIC # Databricks and Delta Lake Interview Preparation
# MAGIC
# MAGIC Lakehouse design, Delta Lake transactions, Unity Catalog, optimization and reliable data pipelines.

# COMMAND ----------

# DBTITLE 1,1. Databricks overview
# MAGIC %md
# MAGIC ## 1. Databricks overview
# MAGIC
# MAGIC Databricks is a managed data/AI platform with Spark-based distributed processing, SQL analytics, governance and workflow capabilities. In a common Azure design, ADF orchestrates ingestion and Databricks performs scalable transformations over ADLS/Delta.

# COMMAND ----------

# DBTITLE 1,2. Delta Lake vs Parquet
# MAGIC %md
# MAGIC ## 2. Delta Lake vs Parquet
# MAGIC
# MAGIC Parquet is a columnar file format. Delta Lake adds a transaction log and table-management layer over data files, providing ACID transactions, schema enforcement/evolution, time travel and MERGE/UPDATE/DELETE support. The log records committed table actions, not one JSON file per row.

# COMMAND ----------

# DBTITLE 1,3. Medallion architecture
# MAGIC %md
# MAGIC ## 3. Medallion architecture
# MAGIC
# MAGIC - **Bronze**: raw source data plus ingestion metadata.
# MAGIC - **Silver**: cleaned, validated, standardized and deduplicated data.
# MAGIC - **Gold**: business-ready aggregates and curated data products.
# MAGIC
# MAGIC The layers separate ingestion, quality/transformation and consumption concerns.

# COMMAND ----------

# DBTITLE 1,4. OPTIMIZE VACUUM ZORDER
# MAGIC %md
# MAGIC ## 4. OPTIMIZE / VACUUM / ZORDER
# MAGIC
# MAGIC - `OPTIMIZE` compacts files.
# MAGIC - `VACUUM` removes obsolete files after retention/safety checks.
# MAGIC - `ZORDER BY` can colocate values for data skipping on selected columns in supported table configurations.
# MAGIC
# MAGIC ```sql
# MAGIC OPTIMIZE catalog.schema.sales;
# MAGIC OPTIMIZE catalog.schema.sales ZORDER BY (customer_id);
# MAGIC ```
# MAGIC
# MAGIC VACUUM affects old-file availability and time travel. Follow retention safeguards and organizational policy.

# COMMAND ----------

# DBTITLE 1,5. Liquid clustering
# MAGIC %md
# MAGIC ## 5. Liquid clustering
# MAGIC
# MAGIC Liquid clustering is a modern data-layout capability that organizes table data around clustering columns and can adapt as data changes. It differs from static directory partitioning and may be preferable for many evolving workloads. Feature availability and syntax depend on the Databricks Runtime/table configuration.

# COMMAND ----------

# DBTITLE 1,6. Unity Catalog hierarchy
# MAGIC %md
# MAGIC ## 6. Unity Catalog hierarchy
# MAGIC
# MAGIC Metastore → Catalog → Schema → Tables/Views/Volumes.
# MAGIC
# MAGIC Unity Catalog centralizes permissions, discovery, lineage and auditing across governed workspaces. Example three-level name: `production.sales.gold_revenue`.

# COMMAND ----------

# DBTITLE 1,7. Hive Metastore vs Unity Catalog
# MAGIC %md
# MAGIC ## 7. Hive Metastore vs Unity Catalog
# MAGIC
# MAGIC Hive Metastore is the traditional metadata service, often workspace-scoped in legacy deployments. Unity Catalog provides centralized governance, fine-grained access control, lineage and cross-workspace data governance.

# COMMAND ----------

# DBTITLE 1,8. Schema enforcement and evolution
# MAGIC %md
# MAGIC ## 8. Schema enforcement and evolution
# MAGIC
# MAGIC Enforcement rejects writes that do not comply with the target schema. Evolution allows supported schema changes, such as new columns, to be incorporated.
# MAGIC
# MAGIC ```python
# MAGIC (df.write.format("delta")
# MAGIC    .option("mergeSchema", "true")
# MAGIC    .mode("append")
# MAGIC    .save(target_path))
# MAGIC ```
# MAGIC
# MAGIC Do not enable uncontrolled evolution without validating types, unexpected fields and downstream compatibility.

# COMMAND ----------

# DBTITLE 1,9. Delta MERGE and idempotency
# MAGIC %md
# MAGIC ## 9. Delta MERGE and idempotency
# MAGIC
# MAGIC ```sql
# MAGIC MERGE INTO target t
# MAGIC USING source s
# MAGIC ON t.business_key = s.business_key
# MAGIC WHEN MATCHED THEN UPDATE SET *
# MAGIC WHEN NOT MATCHED THEN INSERT *;
# MAGIC ```
# MAGIC
# MAGIC Ensure source has at most one effective row per key or resolve duplicates first. Define delete behavior separately. Idempotency means reruns do not create duplicate or inconsistent results.

# COMMAND ----------

# DBTITLE 1,10. SCD Type 1 and Type 2
# MAGIC %md
# MAGIC ## 10. SCD Type 1 and Type 2
# MAGIC
# MAGIC - Type 1 overwrites the old attribute value and does not preserve history.
# MAGIC - Type 2 expires the current row and inserts a new version with effective start/end dates and current flag.
# MAGIC
# MAGIC A production SCD2 implementation must handle multiple source changes per key, duplicate source rows, effective timestamps and late-arriving changes.

# COMMAND ----------

# DBTITLE 1,11. Time travel and VACUUM safety
# MAGIC %md
# MAGIC ## 11. Time travel and VACUUM safety
# MAGIC
# MAGIC Delta time travel uses transaction history and retained data files. VACUUM can remove obsolete files, making older versions unavailable even if log entries remain. Retention policy should align with recovery, audit and compliance requirements.

# COMMAND ----------

# DBTITLE 1,12. Photon
# MAGIC %md
# MAGIC ## 12. Photon
# MAGIC
# MAGIC Photon is Databricks' native vectorized query engine that accelerates supported SQL/DataFrame execution paths. It complements Spark's query model; it is not a replacement for Spark architecture.

# COMMAND ----------

# DBTITLE 1,13. All-purpose vs job compute
# MAGIC %md
# MAGIC ## 13. All-purpose vs job compute
# MAGIC
# MAGIC Interactive/all-purpose compute supports development and exploration. Job compute is designed for automated workloads and can be configured to terminate after completion. Consider serverless options where available, workload needs and cost controls.

# COMMAND ----------

# DBTITLE 1,14. Cost and performance optimization
# MAGIC %md
# MAGIC ## 14. Cost and performance optimization
# MAGIC
# MAGIC Use job-oriented compute for scheduled workloads, right-size clusters, enable autoscaling when suitable, consider Photon for supported workloads, reduce unnecessary shuffles, optimize file layout, avoid excessive caching, schedule jobs efficiently and monitor DBU/cloud infrastructure costs.

# COMMAND ----------

# DBTITLE 1,15. Practice prompts
# MAGIC %md
# MAGIC ## 15. Practice prompts
# MAGIC
# MAGIC 1. Explain a Delta transaction log commit.
# MAGIC 2. Recover from a failed MERGE.
# MAGIC 3. Implement SCD Type 2 with late-arriving changes.
# MAGIC 4. Choose partitioning vs liquid clustering.
# MAGIC 5. Explain why VACUUM can affect time travel.
# MAGIC 6. Design Unity Catalog external locations.
# MAGIC 7. Tune a 500 GB table used by date/customer filters.
# MAGIC 8. Handle concurrent writes and schema changes.