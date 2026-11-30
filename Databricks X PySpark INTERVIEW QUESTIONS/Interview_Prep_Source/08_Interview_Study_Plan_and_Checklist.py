# Databricks notebook source
# DBTITLE 1,Senior Data Engineer Interview Study Plan
# MAGIC %md
# MAGIC # Senior Data Engineer Interview Study Plan
# MAGIC
# MAGIC A suggested four-week plan and final revision checklist.

# COMMAND ----------

# DBTITLE 1,Week 1 SQL and Python
# MAGIC %md
# MAGIC ## Week 1 – SQL and Python
# MAGIC
# MAGIC SQL joins, window functions, CTEs, aggregations, moving averages, duplicate handling, Python strings/lists/dictionaries, hash maps, generators and file processing. Solve at least 2 coding problems daily.

# COMMAND ----------

# DBTITLE 1,Week 2 PySpark
# MAGIC %md
# MAGIC ## Week 2 – PySpark
# MAGIC
# MAGIC Spark architecture, lazy evaluation, narrow/wide transformations, joins, skew, shuffle, partitions, AQE, caching, JSON flattening, deduplication and Spark UI troubleshooting.

# COMMAND ----------

# DBTITLE 1,Week 3 Azure and Databricks
# MAGIC %md
# MAGIC ## Week 3 – Azure and Databricks
# MAGIC
# MAGIC ADF linked services/datasets/activities/IR, watermark pipelines, ADLS Gen2 security, managed identities, Key Vault, Delta Lake, MERGE, SCD2, Unity Catalog, OPTIMIZE, VACUUM and clustering.

# COMMAND ----------

# DBTITLE 1,Week 4 Senior scenarios
# MAGIC %md
# MAGIC ## Week 4 – Senior scenarios
# MAGIC
# MAGIC System design, billions of records, CDC, streaming, late data, idempotency, data quality, production incident recovery, cost optimization, CI/CD, monitoring and project deep dive.

# COMMAND ----------

# DBTITLE 1,Final checklist
# MAGIC %md
# MAGIC ## Final checklist
# MAGIC
# MAGIC - Can I explain one end-to-end project in 5–7 minutes?
# MAGIC - Can I write SQL window-function solutions without help?
# MAGIC - Can I code Python dictionary/list problems?
# MAGIC - Can I explain Spark stages, tasks, partitions and shuffle?
# MAGIC - Can I diagnose skew and OOM using Spark UI?
# MAGIC - Can I design an idempotent incremental pipeline?
# MAGIC - Can I explain Delta transaction behavior and SCD2?
# MAGIC - Can I explain secure ADLS access with Unity Catalog?
# MAGIC - Can I discuss a real production failure and its resolution?
# MAGIC - Can I explain trade-offs rather than recite definitions?

# COMMAND ----------

# DBTITLE 1,Technical corrections to remember
# MAGIC %md
# MAGIC ## Important technical corrections to remember
# MAGIC
# MAGIC 1. A 128 MiB partition target is a heuristic, not a Spark law.
# MAGIC 2. `coalesce` is primarily for reducing partitions; `repartition` reshuffles.
# MAGIC 3. A watermark alone does not detect hard deletes.
# MAGIC 4. A LEFT JOIN can effectively become an INNER JOIN if right-side predicates are placed in WHERE.
# MAGIC 5. `VACUUM` can remove files required for older time travel.
# MAGIC 6. Salting requires matching salt expansion on the other join side.
# MAGIC 7. Exactly-once is an end-to-end design property.
# MAGIC 8. A complete source snapshot is required for reliable anti-join deletion detection.