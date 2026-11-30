# Databricks notebook source
# DBTITLE 1,PySpark and Spark Interview Preparation
# MAGIC %md
# MAGIC # PySpark and Apache Spark Interview Preparation
# MAGIC
# MAGIC Spark architecture, DataFrame APIs, distributed execution and practical coding.

# COMMAND ----------

# DBTITLE 1,1. Spark architecture
# MAGIC %md
# MAGIC ## 1. Spark architecture
# MAGIC
# MAGIC A Spark application has a driver and executors. The driver builds the execution plan and coordinates work. A cluster manager allocates resources. Executors run tasks and may cache data. An action triggers a job; jobs are divided into stages at shuffle boundaries; stages consist of tasks, typically one task per partition.

# COMMAND ----------

# DBTITLE 1,2. Transformations vs actions
# MAGIC %md
# MAGIC ## 2. Transformations vs actions
# MAGIC
# MAGIC Transformations define a new DataFrame/RDD plan and are generally lazy: `select`, `filter`, `withColumn`, `join`, `groupBy`.
# MAGIC Actions trigger execution or return/write results: `count`, `show`, `collect`, `first`, `write`.
# MAGIC
# MAGIC ```python
# MAGIC df = spark.read.option("header", True).csv(input_path)
# MAGIC filtered = df.filter("salary > 50000")  # transformation
# MAGIC filtered.show()                         # action
# MAGIC ```

# COMMAND ----------

# DBTITLE 1,3. Narrow vs wide transformations
# MAGIC %md
# MAGIC ## 3. Narrow vs wide transformations
# MAGIC
# MAGIC Narrow transformations can compute an output partition from a limited set of parent partitions (e.g. filter). Wide transformations require data redistribution across partitions (e.g. groupBy, distinct, many joins) and generally involve shuffle.

# COMMAND ----------

# DBTITLE 1,4. repartition vs coalesce
# MAGIC %md
# MAGIC ## 4. repartition vs coalesce
# MAGIC
# MAGIC `repartition(n)` performs a shuffle and can increase or decrease partition count, generally redistributing data. `coalesce(n)` is primarily used to reduce partitions with less data movement and may create uneven partitions.
# MAGIC
# MAGIC ```python
# MAGIC balanced = df.repartition(50)
# MAGIC fewer_files = df.coalesce(10)
# MAGIC ```

# COMMAND ----------

# DBTITLE 1,5. Broadcast join
# MAGIC %md
# MAGIC ## 5. Broadcast join
# MAGIC
# MAGIC ```python
# MAGIC from pyspark.sql.functions import broadcast
# MAGIC result = fact_df.join(broadcast(small_dim_df), "dimension_id", "inner")
# MAGIC ```
# MAGIC Broadcast is suitable when the small side safely fits in executor memory. It can avoid shuffling the large side, but broadcasting an oversized table can cause memory pressure.

# COMMAND ----------

# DBTITLE 1,6. Data skew and salting
# MAGIC %md
# MAGIC ## 6. Data skew and salting
# MAGIC
# MAGIC Skew occurs when a small number of keys own a disproportionate share of rows, making some tasks much slower. Diagnose using Spark UI task duration and shuffle metrics. Options: AQE skew handling, broadcast a genuinely small side, isolate heavy keys, or salt skewed keys. Salting requires expanding the matching side with compatible salt values; randomly salting only one side breaks join matches.

# COMMAND ----------

# DBTITLE 1,7. AQE
# MAGIC %md
# MAGIC ## 7. AQE
# MAGIC
# MAGIC Adaptive Query Execution uses runtime statistics to improve physical plans. Supported optimizations include coalescing shuffle partitions, changing some join strategies and handling skewed joins.
# MAGIC
# MAGIC ```python
# MAGIC spark.conf.set("spark.sql.adaptive.enabled", "true")
# MAGIC spark.conf.set("spark.sql.adaptive.skewJoin.enabled", "true")
# MAGIC ```

# COMMAND ----------

# DBTITLE 1,8. Cache and persist
# MAGIC %md
# MAGIC ## 8. Cache and persist
# MAGIC
# MAGIC ```python
# MAGIC from pyspark import StorageLevel
# MAGIC
# MAGIC df.persist(StorageLevel.MEMORY_AND_DISK)
# MAGIC df.count()  # materialize
# MAGIC # Reuse df
# MAGIC df.unpersist()
# MAGIC ```
# MAGIC Cache only when expensive data is reused. Unnecessary caching competes for executor memory.

# COMMAND ----------

# DBTITLE 1,9. Second-highest salary per department
# MAGIC %md
# MAGIC ## 9. Second-highest salary per department
# MAGIC
# MAGIC ```python
# MAGIC from pyspark.sql import functions as F
# MAGIC from pyspark.sql.window import Window
# MAGIC
# MAGIC w = Window.partitionBy("department").orderBy(F.col("salary").desc())
# MAGIC result = (df.withColumn("rnk", F.dense_rank().over(w))
# MAGIC             .filter(F.col("rnk") == 2)
# MAGIC             .drop("rnk"))
# MAGIC ```

# COMMAND ----------

# DBTITLE 1,10. Average sales by region and month
# MAGIC %md
# MAGIC ## 10. Average sales by region and month
# MAGIC
# MAGIC ```python
# MAGIC from pyspark.sql import functions as F
# MAGIC
# MAGIC result = (
# MAGIC     df.groupBy(
# MAGIC         "region",
# MAGIC         F.year("order_date").alias("year"),
# MAGIC         F.month("order_date").alias("month")
# MAGIC     )
# MAGIC     .agg(F.avg("sales").alias("average_sales"))
# MAGIC )
# MAGIC ```

# COMMAND ----------

# DBTITLE 1,11. Flatten array of structs
# MAGIC %md
# MAGIC ## 11. Flatten array of structs in JSON
# MAGIC
# MAGIC Input has `customer_id` and `orders` as an array of structs.
# MAGIC
# MAGIC ```python
# MAGIC from pyspark.sql import functions as F
# MAGIC
# MAGIC df = spark.read.json(input_path)
# MAGIC result = (
# MAGIC     df.withColumn("order", F.explode("orders"))
# MAGIC       .select(
# MAGIC           "customer_id",
# MAGIC           F.col("order.order_id").alias("order_id"),
# MAGIC           F.col("order.amount").alias("amount")
# MAGIC       )
# MAGIC )
# MAGIC ```

# COMMAND ----------

# DBTITLE 1,12. Union multiple CSV files
# MAGIC %md
# MAGIC ## 12. Union multiple CSV files
# MAGIC
# MAGIC ```python
# MAGIC df1 = spark.read.option("header", True).csv(path1)
# MAGIC df2 = spark.read.option("header", True).csv(path2)
# MAGIC combined = df1.unionByName(df2, allowMissingColumns=True)
# MAGIC ```
# MAGIC Validate type compatibility and schema drift. `unionByName` aligns by column name.

# COMMAND ----------

# DBTITLE 1,13. Latest transaction per customer
# MAGIC %md
# MAGIC ## 13. Latest transaction per customer
# MAGIC
# MAGIC ```python
# MAGIC from pyspark.sql import functions as F
# MAGIC from pyspark.sql.window import Window
# MAGIC
# MAGIC w = Window.partitionBy("customer_id").orderBy(
# MAGIC     F.col("transaction_ts").desc(),
# MAGIC     F.col("transaction_id").desc()
# MAGIC )
# MAGIC latest = (df.withColumn("rn", F.row_number().over(w))
# MAGIC             .filter("rn = 1")
# MAGIC             .drop("rn"))
# MAGIC ```

# COMMAND ----------

# DBTITLE 1,14. Records deleted from snapshot
# MAGIC %md
# MAGIC ## 14. Find records deleted from a complete snapshot
# MAGIC
# MAGIC ```python
# MAGIC deleted = previous_snapshot.join(
# MAGIC     current_snapshot,
# MAGIC     on="employee_id",
# MAGIC     how="left_anti"
# MAGIC )
# MAGIC ```
# MAGIC Only interpret this as deletion when the current source is a complete snapshot, not a partial incremental feed.

# COMMAND ----------

# DBTITLE 1,15. Performance troubleshooting
# MAGIC %md
# MAGIC ## 15. Spark performance troubleshooting
# MAGIC
# MAGIC 1. Compare input volume and file counts.
# MAGIC 2. Inspect Spark UI jobs/stages/tasks.
# MAGIC 3. Find long-tail tasks and skew.
# MAGIC 4. Review shuffle read/write and spill.
# MAGIC 5. Check executor CPU and memory.
# MAGIC 6. Inspect physical plan (`explain(True)`).
# MAGIC 7. Review join strategy, partition counts and caching.
# MAGIC 8. Validate file layout, predicate pushdown and partition pruning.
# MAGIC 9. Tune only after identifying the bottleneck.

# COMMAND ----------

# DBTITLE 1,16. Driver vs executor OOM
# MAGIC %md
# MAGIC ## 16. Driver OOM vs executor OOM
# MAGIC
# MAGIC Driver OOM: large `collect()`, huge local objects, oversized query plans, too many driver-side objects.
# MAGIC Executor OOM: skew, oversized partitions, large broadcasts, caching pressure, too many concurrent tasks.
# MAGIC
# MAGIC The remedy depends on which process fails; adding cluster memory alone may not fix a poor data plan.

# COMMAND ----------

# DBTITLE 1,17. Partition sizing example
# MAGIC %md
# MAGIC ## 17. Partition sizing example
# MAGIC
# MAGIC For 10 GiB at a rough target of 128 MiB per partition:
# MAGIC
# MAGIC 10 × 1024 / 128 = 80 partitions.
# MAGIC
# MAGIC This is an initial estimate, not a universal rule. Input partitions, shuffle partitions, executor cores, skew and file layout must be measured independently.

# COMMAND ----------

# DBTITLE 1,18. UDF vs native functions
# MAGIC %md
# MAGIC ## 18. Python UDF vs native Spark functions
# MAGIC
# MAGIC Prefer built-in Spark SQL functions when possible because Spark can optimize their expressions and avoid Python serialization overhead.
# MAGIC
# MAGIC ```python
# MAGIC from pyspark.sql import functions as F
# MAGIC df = df.withColumn("name_upper", F.upper("name"))
# MAGIC ```

# COMMAND ----------

# DBTITLE 1,19. Practice prompts
# MAGIC %md
# MAGIC ## 19. Practice prompts
# MAGIC
# MAGIC 1. Top three salaries per department.
# MAGIC 2. Deduplicate by business key and latest update timestamp.
# MAGIC 3. Flatten nested JSON with arrays and structs.
# MAGIC 4. Join a 2 TB fact table with a 20 MB dimension.
# MAGIC 5. Diagnose one task running 40 minutes while others finish in 2 minutes.
# MAGIC 6. Process late-arriving events.
# MAGIC 7. Handle corrupt records and quarantine them.
# MAGIC 8. Compare daily snapshots and produce additions/deletions.