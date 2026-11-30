# Databricks notebook source
# DBTITLE 1,SQL Interview Preparation
# MAGIC %md
# MAGIC # SQL Interview Preparation
# MAGIC
# MAGIC A practical SQL interview notebook for Data Engineering roles. Examples use broadly portable SQL; date functions and DELETE syntax may vary by database.

# COMMAND ----------

# DBTITLE 1,1. Second-highest distinct salary
# MAGIC %md
# MAGIC ## 1. Second-highest distinct salary
# MAGIC
# MAGIC ```sql
# MAGIC WITH ranked AS (
# MAGIC     SELECT *,
# MAGIC            DENSE_RANK() OVER (ORDER BY salary DESC) AS rnk
# MAGIC     FROM employee
# MAGIC )
# MAGIC SELECT *
# MAGIC FROM ranked
# MAGIC WHERE rnk = 2;
# MAGIC ```
# MAGIC Use `DENSE_RANK` when ties should share a rank and the next distinct salary should be rank 2. Use `ROW_NUMBER` when exactly one row is required; add a deterministic tie-breaker.

# COMMAND ----------

# DBTITLE 1,2. Second-highest salary per department
# MAGIC %md
# MAGIC ## 2. Second-highest salary per department
# MAGIC
# MAGIC ```sql
# MAGIC WITH ranked AS (
# MAGIC     SELECT *,
# MAGIC            DENSE_RANK() OVER (
# MAGIC                PARTITION BY department
# MAGIC                ORDER BY salary DESC
# MAGIC            ) AS rnk
# MAGIC     FROM employee
# MAGIC )
# MAGIC SELECT *
# MAGIC FROM ranked
# MAGIC WHERE rnk = 2;
# MAGIC ```

# COMMAND ----------

# DBTITLE 1,3. Find duplicates
# MAGIC %md
# MAGIC ## 3. Find duplicates
# MAGIC
# MAGIC ```sql
# MAGIC SELECT employee_id, COUNT(*) AS row_count
# MAGIC FROM employee
# MAGIC GROUP BY employee_id
# MAGIC HAVING COUNT(*) > 1;
# MAGIC ```
# MAGIC To retain the latest row, rank by update timestamp and delete rows with `rn > 1`. The actual DELETE syntax differs across SQL engines.

# COMMAND ----------

# DBTITLE 1,4. Remove duplicates retaining latest
# MAGIC %md
# MAGIC ## 4. Remove duplicates while retaining latest record
# MAGIC
# MAGIC ```sql
# MAGIC WITH ranked AS (
# MAGIC     SELECT *,
# MAGIC            ROW_NUMBER() OVER (
# MAGIC                PARTITION BY employee_id
# MAGIC                ORDER BY updated_at DESC, ingestion_id DESC
# MAGIC            ) AS rn
# MAGIC     FROM employee
# MAGIC )
# MAGIC SELECT *
# MAGIC FROM ranked
# MAGIC WHERE rn = 1;
# MAGIC ```
# MAGIC The final ordering column should make ties deterministic.

# COMMAND ----------

# DBTITLE 1,5. Top 3 products by region
# MAGIC %md
# MAGIC ## 5. Top 3 products by revenue in each region
# MAGIC
# MAGIC ```sql
# MAGIC WITH product_revenue AS (
# MAGIC     SELECT region, product_id, SUM(revenue) AS total_revenue
# MAGIC     FROM sales
# MAGIC     GROUP BY region, product_id
# MAGIC ),
# MAGIC ranked AS (
# MAGIC     SELECT *,
# MAGIC            DENSE_RANK() OVER (
# MAGIC                PARTITION BY region
# MAGIC                ORDER BY total_revenue DESC
# MAGIC            ) AS rnk
# MAGIC     FROM product_revenue
# MAGIC )
# MAGIC SELECT *
# MAGIC FROM ranked
# MAGIC WHERE rnk <= 3;
# MAGIC ```

# COMMAND ----------

# DBTITLE 1,6. Employee earns more than manager
# MAGIC %md
# MAGIC ## 6. Employee earns more than manager
# MAGIC
# MAGIC ```sql
# MAGIC SELECT e.employee_name, e.salary,
# MAGIC        m.employee_name AS manager_name, m.salary AS manager_salary
# MAGIC FROM employee e
# MAGIC JOIN employee m
# MAGIC   ON e.manager_id = m.employee_id
# MAGIC WHERE e.salary > m.salary;
# MAGIC ```
# MAGIC This is a self-join.

# COMMAND ----------

# DBTITLE 1,7. Above department average
# MAGIC %md
# MAGIC ## 7. Employees earning above department average
# MAGIC
# MAGIC ```sql
# MAGIC SELECT *
# MAGIC FROM (
# MAGIC     SELECT e.*,
# MAGIC            AVG(salary) OVER (PARTITION BY department) AS dept_avg
# MAGIC     FROM employee e
# MAGIC ) x
# MAGIC WHERE salary > dept_avg;
# MAGIC ```

# COMMAND ----------

# DBTITLE 1,8. Purchased every product
# MAGIC %md
# MAGIC ## 8. Customers who purchased every product
# MAGIC
# MAGIC ```sql
# MAGIC SELECT customer_id
# MAGIC FROM purchases
# MAGIC GROUP BY customer_id
# MAGIC HAVING COUNT(DISTINCT product_id) = (
# MAGIC     SELECT COUNT(*) FROM products
# MAGIC );
# MAGIC ```
# MAGIC This assumes the product catalogue defines the complete required set and that purchases are in scope.

# COMMAND ----------

# DBTITLE 1,9. Transactions on consecutive days
# MAGIC %md
# MAGIC ## 9. Customers with transactions on consecutive days
# MAGIC
# MAGIC ```sql
# MAGIC WITH dates AS (
# MAGIC     SELECT DISTINCT customer_id, CAST(transaction_ts AS DATE) AS txn_date
# MAGIC     FROM transactions
# MAGIC ),
# MAGIC sequenced AS (
# MAGIC     SELECT *,
# MAGIC            LAG(txn_date) OVER (
# MAGIC                PARTITION BY customer_id ORDER BY txn_date
# MAGIC            ) AS previous_date
# MAGIC     FROM dates
# MAGIC )
# MAGIC SELECT DISTINCT customer_id
# MAGIC FROM sequenced
# MAGIC WHERE txn_date = previous_date + INTERVAL '1' DAY;
# MAGIC ```
# MAGIC Date arithmetic varies by engine. In SQL Server use `DATEADD(day, 1, previous_date) = txn_date`; in Databricks SQL use `date_add(previous_date, 1) = txn_date`.

# COMMAND ----------

# DBTITLE 1,10. Three-row moving average
# MAGIC %md
# MAGIC ## 10. Three-row moving average
# MAGIC
# MAGIC ```sql
# MAGIC SELECT sale_date, sales,
# MAGIC        AVG(sales) OVER (
# MAGIC            ORDER BY sale_date
# MAGIC            ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
# MAGIC        ) AS moving_avg_3_rows
# MAGIC FROM daily_sales;
# MAGIC ```
# MAGIC This is a three-row average, not necessarily a three-calendar-day average if dates are missing.

# COMMAND ----------

# DBTITLE 1,11. Games played and won per team
# MAGIC %md
# MAGIC ## 11. Total games played and won per team
# MAGIC
# MAGIC ```sql
# MAGIC WITH played AS (
# MAGIC     SELECT team1 AS team FROM matches
# MAGIC     UNION ALL
# MAGIC     SELECT team2 AS team FROM matches
# MAGIC ),
# MAGIC played_count AS (
# MAGIC     SELECT team, COUNT(*) AS games_played
# MAGIC     FROM played GROUP BY team
# MAGIC ),
# MAGIC won_count AS (
# MAGIC     SELECT winner AS team, COUNT(*) AS games_won
# MAGIC     FROM matches GROUP BY winner
# MAGIC )
# MAGIC SELECT p.team, p.games_played, COALESCE(w.games_won, 0) AS games_won
# MAGIC FROM played_count p
# MAGIC LEFT JOIN won_count w ON p.team = w.team;
# MAGIC ```
# MAGIC Aggregate each side before joining to avoid multiplying rows.

# COMMAND ----------

# DBTITLE 1,12. Latest transaction per customer
# MAGIC %md
# MAGIC ## 12. Latest transaction per customer
# MAGIC
# MAGIC ```sql
# MAGIC WITH ranked AS (
# MAGIC     SELECT *,
# MAGIC            ROW_NUMBER() OVER (
# MAGIC                PARTITION BY customer_id
# MAGIC                ORDER BY transaction_ts DESC, transaction_id DESC
# MAGIC            ) AS rn
# MAGIC     FROM transactions
# MAGIC )
# MAGIC SELECT *
# MAGIC FROM ranked
# MAGIC WHERE rn = 1;
# MAGIC ```

# COMMAND ----------

# DBTITLE 1,13. Join duplicate multiplication
# MAGIC %md
# MAGIC ## 13. Join behavior and duplicate multiplication
# MAGIC
# MAGIC If table A has two rows for key 1 and table B has three rows for key 1, an equality join returns 2 × 3 = 6 matching rows for that key. Joins do not automatically deduplicate. Check key uniqueness and expected grain before joining.

# COMMAND ----------

# DBTITLE 1,14. Join types
# MAGIC %md
# MAGIC ## 14. INNER / LEFT / RIGHT / FULL JOIN
# MAGIC
# MAGIC - INNER: only matching rows.
# MAGIC - LEFT: every left row plus matching right values; unmatched right columns are NULL.
# MAGIC - RIGHT: every right row plus matching left values.
# MAGIC - FULL OUTER: all rows from both sides, matched where possible.
# MAGIC
# MAGIC A predicate on the right table in the WHERE clause can eliminate NULL-extended rows from a LEFT JOIN. If you want to retain unmatched left rows, place the right-side filter in the ON clause.

# COMMAND ----------

# DBTITLE 1,15. RANK vs DENSE_RANK vs ROW_NUMBER
# MAGIC %md
# MAGIC ## 15. RANK vs DENSE_RANK vs ROW_NUMBER
# MAGIC
# MAGIC For values 100, 100, 90:
# MAGIC - `ROW_NUMBER`: 1, 2, 3 (ordering among ties may be nondeterministic without a tie-breaker)
# MAGIC - `RANK`: 1, 1, 3
# MAGIC - `DENSE_RANK`: 1, 1, 2

# COMMAND ----------

# DBTITLE 1,16. Query optimization checklist
# MAGIC %md
# MAGIC ## 16. Query optimization checklist
# MAGIC
# MAGIC 1. Inspect the execution plan and actual row counts.
# MAGIC 2. Select only required columns.
# MAGIC 3. Filter early where it reduces scanned data.
# MAGIC 4. Avoid functions on filtered/indexed columns when they prevent pruning or index use.
# MAGIC 5. Check join cardinality and duplicate keys.
# MAGIC 6. Review indexes/statistics for relational databases.
# MAGIC 7. Avoid unnecessary DISTINCT, sorts and repeated scans.
# MAGIC 8. Check data types and implicit casts.
# MAGIC 9. Validate partition pruning and predicate pushdown in lakehouse queries.

# COMMAND ----------

# DBTITLE 1,17. DELETE vs TRUNCATE vs DROP
# MAGIC %md
# MAGIC ## 17. DELETE vs TRUNCATE vs DROP
# MAGIC
# MAGIC - DELETE removes selected rows (usually supports WHERE).
# MAGIC - TRUNCATE removes all rows efficiently, subject to engine-specific restrictions.
# MAGIC - DROP removes the table object.
# MAGIC
# MAGIC Transaction behavior, identity reset and foreign-key restrictions differ by database.

# COMMAND ----------

# DBTITLE 1,18. Clustered vs nonclustered indexes
# MAGIC %md
# MAGIC ## 18. Clustered vs nonclustered indexes
# MAGIC
# MAGIC In SQL Server, a clustered index defines the rowstore table's key ordering/organization; a table can have one. A nonclustered index is a separate index structure with row locators; multiple can exist. Indexes can speed reads but add storage and write-maintenance cost. Other database engines have different index/storage models.

# COMMAND ----------

# DBTITLE 1,19. SQL practice prompts
# MAGIC %md
# MAGIC ## 19. SQL practice prompts
# MAGIC
# MAGIC Try solving these without looking at answers:
# MAGIC
# MAGIC 1. Find the third-highest distinct salary per department.
# MAGIC 2. Find customers with no orders in the last 90 days.
# MAGIC 3. Find gaps in a sequence of dates.
# MAGIC 4. Calculate month-over-month revenue growth.
# MAGIC 5. Find duplicate records based on a composite business key.
# MAGIC 6. Return the first and last order per customer.
# MAGIC 7. Find products whose sales increased for three consecutive months.
# MAGIC 8. Pivot monthly sales into columns.
# MAGIC 9. Compare source and target counts by partition.
# MAGIC 10. Find records present in target but absent from a complete source snapshot.