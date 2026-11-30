# Databricks notebook source
# DBTITLE 1,Company-Reported Interview Questions
# MAGIC %md
# MAGIC # Company-Reported Data Engineering Interview Questions
# MAGIC
# MAGIC A consolidated study notebook based on publicly indexed candidate-reported interview posts discussed in the accompanying research. These are anecdotal reports, not official company question papers or guaranteed repeat questions. Public comment access is incomplete.

# COMMAND ----------

# DBTITLE 1,Research and source caveat
# MAGIC %md
# MAGIC ## Research and source caveat
# MAGIC
# MAGIC Company names and question reports are attributed to public candidate posts. Some links may require LinkedIn login or may change over time. The original posts should be checked before treating a question as a verified company-specific fact. The solutions below are worked explanations, not necessarily the candidate's verbatim answer.

# COMMAND ----------

# DBTITLE 1,Accenture reported topics
# MAGIC %md
# MAGIC ## Accenture – reported topics
# MAGIC
# MAGIC Reported topics: reading Parquet from ADLS Gen2, combining CSV files, consecutive transaction dates, flattening nested JSON, ADF permission troubleshooting, Unity Catalog, duplicate files, late-arriving data and job performance.
# MAGIC
# MAGIC Source: https://www.linkedin.com/ (search LinkedIn for Jagadeesh Kumar Accenture Lead Specialist Data Engineer interview experience).

# COMMAND ----------

# DBTITLE 1,Accenture consecutive dates
# MAGIC %md
# MAGIC ## Accenture – consecutive transaction dates
# MAGIC
# MAGIC ```python
# MAGIC from pyspark.sql import functions as F
# MAGIC from pyspark.sql.window import Window
# MAGIC
# MAGIC dates = (df.select("customer_id",
# MAGIC                    F.to_date("transaction_date").alias("txn_date"))
# MAGIC            .distinct())
# MAGIC w = Window.partitionBy("customer_id").orderBy("txn_date")
# MAGIC result = (dates.withColumn("prev_date", F.lag("txn_date").over(w))
# MAGIC                 .filter(F.datediff("txn_date", "prev_date") == 1)
# MAGIC                 .select("customer_id").distinct())
# MAGIC ```

# COMMAND ----------

# DBTITLE 1,Accenture flatten nested JSON
# MAGIC %md
# MAGIC ## Accenture – flatten nested JSON array
# MAGIC
# MAGIC ```python
# MAGIC from pyspark.sql import functions as F
# MAGIC
# MAGIC df = spark.read.json(path)
# MAGIC result = (df.withColumn("order", F.explode("orders"))
# MAGIC             .select("customer_id",
# MAGIC                     "customer_name",
# MAGIC                     F.col("order.order_id").alias("order_id"),
# MAGIC                     F.col("order.amount").alias("amount")))
# MAGIC ```

# COMMAND ----------

# DBTITLE 1,Deloitte reported topics
# MAGIC %md
# MAGIC ## Deloitte – reported topics
# MAGIC
# MAGIC Reported topics: SQL/Python coding, Catalyst Optimizer, VACUUM, OPTIMIZE, Z-Ordering, liquid clustering, watermark ingestion, executor OOM, AQE skew joins, schema drift, streaming checkpoints and data masking.
# MAGIC
# MAGIC Source: https://www.linkedin.com/ (search LinkedIn for Shirsendu Manna Deloitte Azure Data Engineer interview experience).

# COMMAND ----------

# DBTITLE 1,Deloitte explain Catalyst
# MAGIC %md
# MAGIC ## Deloitte – explain Catalyst
# MAGIC
# MAGIC Catalyst is Spark SQL's optimizer. It analyzes the logical plan, applies logical optimization rules, chooses a physical plan and supports efficient execution/code generation. Use `df.explain(True)` to inspect plans; do not claim every optimization is guaranteed for every query.

# COMMAND ----------

# DBTITLE 1,PwC reported topics
# MAGIC %md
# MAGIC ## PwC – reported topics
# MAGIC
# MAGIC Reported topics: ADF, SQL coding, AQE, Delta Lake, PySpark, SCD and performance tuning.
# MAGIC
# MAGIC Source: https://www.linkedin.com/ (search LinkedIn for Gaurav Gaikwad PwC Azure Data Engineer interview experience).

# COMMAND ----------

# DBTITLE 1,PwC customers who bought all products
# MAGIC %md
# MAGIC ## PwC – customers who bought all products
# MAGIC
# MAGIC ```sql
# MAGIC SELECT customer_id
# MAGIC FROM purchases
# MAGIC GROUP BY customer_id
# MAGIC HAVING COUNT(DISTINCT product_id) = (SELECT COUNT(*) FROM products);
# MAGIC ```

# COMMAND ----------

# DBTITLE 1,PwC team games played and won
# MAGIC %md
# MAGIC ## PwC – team games played and won
# MAGIC
# MAGIC ```sql
# MAGIC WITH played AS (
# MAGIC   SELECT team1 AS team FROM matches
# MAGIC   UNION ALL
# MAGIC   SELECT team2 AS team FROM matches
# MAGIC ),
# MAGIC p AS (
# MAGIC   SELECT team, COUNT(*) AS played
# MAGIC   FROM played GROUP BY team
# MAGIC ),
# MAGIC w AS (
# MAGIC   SELECT winner AS team, COUNT(*) AS won
# MAGIC   FROM matches GROUP BY winner
# MAGIC )
# MAGIC SELECT p.team, p.played, COALESCE(w.won, 0) AS won
# MAGIC FROM p LEFT JOIN w ON p.team = w.team;
# MAGIC ```

# COMMAND ----------

# DBTITLE 1,HCLTech reported topics
# MAGIC %md
# MAGIC ## HCLTech – reported topics
# MAGIC
# MAGIC Reported topics: Spark architecture, PySpark window functions, dynamic ADF file ingestion, SQL and Databricks concepts.
# MAGIC
# MAGIC Source: https://www.linkedin.com/ (search LinkedIn for Dr Sachin Saxena HCLTech interview experience).

# COMMAND ----------

# DBTITLE 1,HCLTech second-highest salary
# MAGIC %md
# MAGIC ## HCLTech – second-highest salary per department
# MAGIC
# MAGIC ```python
# MAGIC from pyspark.sql import functions as F
# MAGIC from pyspark.sql.window import Window
# MAGIC
# MAGIC w = Window.partitionBy("department").orderBy(F.col("salary").desc())
# MAGIC result = (df.withColumn("rnk", F.dense_rank().over(w))
# MAGIC             .filter("rnk = 2"))
# MAGIC ```

# COMMAND ----------

# DBTITLE 1,Persistent Systems reported topics
# MAGIC %md
# MAGIC ## Persistent Systems – reported topics
# MAGIC
# MAGIC Reported topics: SQL window functions, moving average, top employee by department, Spark partitioning, large-scale Delta optimization, small-file handling and deleted-record detection.
# MAGIC
# MAGIC Source: https://www.linkedin.com/ (search LinkedIn for Sumit Mittal Persistent Systems Senior Data Engineer interview and Karthik K Persistent Systems interview questions).

# COMMAND ----------

# DBTITLE 1,Persistent snapshot deletion detection
# MAGIC %md
# MAGIC ## Persistent – snapshot deletion detection
# MAGIC
# MAGIC ```python
# MAGIC deleted = previous_snapshot.join(
# MAGIC     current_snapshot,
# MAGIC     on="employee_id",
# MAGIC     how="left_anti"
# MAGIC )
# MAGIC ```
# MAGIC
# MAGIC This only detects deletions if the current input is a complete snapshot.

# COMMAND ----------

# DBTITLE 1,Walmart reported topics
# MAGIC %md
# MAGIC ## Walmart – reported topics
# MAGIC
# MAGIC Reported topics across candidate posts: SQL ranking and window functions, PySpark, ETL design, Kafka, Spark performance, memory management, system design and leadership.
# MAGIC
# MAGIC Sources: https://www.linkedin.com/ (search Walmart Data Engineer interview experience and Abhay Singh Senior Data Engineer Walmart interview).

# COMMAND ----------

# DBTITLE 1,Walmart top three products by region
# MAGIC %md
# MAGIC ## Walmart – top three products by region
# MAGIC
# MAGIC ```sql
# MAGIC WITH totals AS (
# MAGIC   SELECT region, product_id, SUM(sales) AS total_sales
# MAGIC   FROM orders
# MAGIC   GROUP BY region, product_id
# MAGIC ),
# MAGIC ranked AS (
# MAGIC   SELECT *,
# MAGIC          DENSE_RANK() OVER (
# MAGIC            PARTITION BY region ORDER BY total_sales DESC
# MAGIC          ) AS rnk
# MAGIC   FROM totals
# MAGIC )
# MAGIC SELECT * FROM ranked WHERE rnk <= 3;
# MAGIC ```

# COMMAND ----------

# DBTITLE 1,OLX reported topics
# MAGIC %md
# MAGIC ## OLX – reported topics
# MAGIC
# MAGIC Reported topics: joins with duplicate keys, NULL behavior, FizzBuzz, PySpark DataFrame APIs, Python, data modeling and problem-solving puzzles.
# MAGIC
# MAGIC Source: https://www.linkedin.com/ (search Preeti Singh OLX Data Engineer I interview experience).

# COMMAND ----------

# DBTITLE 1,OLX duplicate join multiplication
# MAGIC %md
# MAGIC ## OLX – duplicate join multiplication
# MAGIC
# MAGIC If left table has 2 rows for a key and right table has 3 rows for the same key, an equality join returns 2 × 3 = 6 matching rows. Check the grain and uniqueness of join keys.

# COMMAND ----------

# DBTITLE 1,OLX FizzBuzz
# MAGIC %md
# MAGIC ## OLX – FizzBuzz
# MAGIC
# MAGIC ```python
# MAGIC for i in range(1, 16):
# MAGIC     if i % 15 == 0:
# MAGIC         print("FizzBuzz")
# MAGIC     elif i % 3 == 0:
# MAGIC         print("Fizz")
# MAGIC     elif i % 5 == 0:
# MAGIC         print("Buzz")
# MAGIC     else:
# MAGIC         print(i)
# MAGIC ```

# COMMAND ----------

# DBTITLE 1,Amazon reported topics
# MAGIC %md
# MAGIC ## Amazon – reported topics
# MAGIC
# MAGIC Reported topics in the cited candidate accounts include SQL, Python/DSA, Spark, Kafka, system design and project deep dives. Amazon loops and role requirements vary significantly by team and level.
# MAGIC
# MAGIC Source: search LinkedIn for Abhay Singh Senior Data Engineer interview experience and Amazon Data Engineer interview questions.

# COMMAND ----------

# DBTITLE 1,Amazon top K frequent elements
# MAGIC %md
# MAGIC ## Amazon – top K frequent elements
# MAGIC
# MAGIC ```python
# MAGIC from collections import Counter
# MAGIC
# MAGIC values = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
# MAGIC print(Counter(values).most_common(2))
# MAGIC ```

# COMMAND ----------

# DBTITLE 1,Additional company preparation
# MAGIC %md
# MAGIC ## Additional company preparation
# MAGIC
# MAGIC For any company, validate the role's actual stack and level. Prepare the job description, your own project deep dive, SQL/Python coding, Spark execution, cloud security, orchestration, reliability and behavioral examples. A candidate's post is anecdotal evidence, not a promise of repeat questions.