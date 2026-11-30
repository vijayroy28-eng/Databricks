# Databricks notebook source
# DBTITLE 1,Python Coding Interview Preparation
# MAGIC %md
# MAGIC # Python Coding Interview Preparation
# MAGIC
# MAGIC Python coding patterns relevant to Data Engineering interviews. Run each code cell independently.

# COMMAND ----------

# DBTITLE 1,1. Second-largest distinct number
# MAGIC %md
# MAGIC ## 1. Second-largest distinct number without sorting

# COMMAND ----------

# DBTITLE 1,1. Second-largest distinct number (code)
numbers = [10, 20, 5, 40, 30, 40]
largest = second = float("-inf")

for n in numbers:
    if n > largest:
        second, largest = largest, n
    elif largest > n > second:
        second = n

print(second if second != float("-inf") else None)  # 30

# Time: O(n), extra space: O(1).

# COMMAND ----------

# DBTITLE 1,2. Character frequency
# MAGIC %md
# MAGIC ## 2. Character frequency

# COMMAND ----------

# DBTITLE 1,2. Character frequency (code)
from collections import Counter
text = "databricks"
print(Counter(text))

# COMMAND ----------

# DBTITLE 1,3. First non-repeating character
# MAGIC %md
# MAGIC ## 3. First non-repeating character

# COMMAND ----------

# DBTITLE 1,3. First non-repeating character (code)
from collections import Counter

text = "swiss"
counts = Counter(text)
answer = next((ch for ch in text if counts[ch] == 1), None)
print(answer)  # w

# Time: O(n), extra space: O(k) unique characters.

# COMMAND ----------

# DBTITLE 1,4. Palindrome check
# MAGIC %md
# MAGIC ## 4. Palindrome check

# COMMAND ----------

# DBTITLE 1,4. Palindrome check (code)
def is_palindrome(value):
    cleaned = "".join(ch.lower() for ch in value if ch.isalnum())
    return cleaned == cleaned[::-1]

print(is_palindrome("A man, a plan, a canal: Panama"))

# COMMAND ----------

# DBTITLE 1,5. Anagram check
# MAGIC %md
# MAGIC ## 5. Anagram check

# COMMAND ----------

# DBTITLE 1,5. Anagram check (code)
from collections import Counter

def are_anagrams(a, b):
    normalize = lambda s: "".join(ch.lower() for ch in s if ch.isalnum())
    return Counter(normalize(a)) == Counter(normalize(b))

print(are_anagrams("listen", "silent"))

# COMMAND ----------

# DBTITLE 1,6. Remove duplicates preserving order
# MAGIC %md
# MAGIC ## 6. Remove duplicates while preserving order

# COMMAND ----------

# DBTITLE 1,6. Remove duplicates preserving order (code)
values = [3, 1, 3, 2, 1, 4]
unique = list(dict.fromkeys(values))
print(unique)  # [3, 1, 2, 4]

# COMMAND ----------

# DBTITLE 1,7. Find missing numbers
# MAGIC %md
# MAGIC ## 7. Find missing numbers in a range

# COMMAND ----------

# DBTITLE 1,7. Find missing numbers (code)
numbers = [1, 2, 3, 5, 6, 8]
present = set(numbers)
missing = [n for n in range(min(numbers), max(numbers) + 1) if n not in present]
print(missing)  # [4, 7]

# Time: O(n + range_size), extra space: O(n).

# COMMAND ----------

# DBTITLE 1,8. Two Sum
# MAGIC %md
# MAGIC ## 8. Two Sum

# COMMAND ----------

# DBTITLE 1,8. Two Sum (code)
def two_sum(nums, target):
    seen = {}
    for i, value in enumerate(nums):
        needed = target - value
        if needed in seen:
            return [seen[needed], i]
        seen[value] = i
    return None

print(two_sum([2, 7, 11, 15], 9))  # [0, 1]

# Time: O(n), space: O(n).

# COMMAND ----------

# DBTITLE 1,9. Top K frequent elements
# MAGIC %md
# MAGIC ## 9. Top K frequent elements

# COMMAND ----------

# DBTITLE 1,9. Top K frequent elements (code)
from collections import Counter

def top_k_frequent(values, k):
    return Counter(values).most_common(k)

print(top_k_frequent([1, 2, 2, 3, 3, 3, 4, 4, 4, 4], 2))

# COMMAND ----------

# DBTITLE 1,10. FizzBuzz
# MAGIC %md
# MAGIC ## 10. FizzBuzz

# COMMAND ----------

# DBTITLE 1,10. FizzBuzz (code)
def fizzbuzz(n):
    result = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(i))
    return result

print(fizzbuzz(15))

# COMMAND ----------

# DBTITLE 1,11. Flatten nested dictionary
# MAGIC %md
# MAGIC ## 11. Flatten nested dictionary

# COMMAND ----------

# DBTITLE 1,11. Flatten nested dictionary (code)
def flatten_dict(data, prefix=""):
    result = {}
    for key, value in data.items():
        new_key = f"{prefix}_{key}" if prefix else str(key)
        if isinstance(value, dict):
            result.update(flatten_dict(value, new_key))
        else:
            result[new_key] = value
    return result

sample = {
    "customer": {"id": 101, "name": "Rahul"},
    "location": {"city": "Delhi"}
}
print(flatten_dict(sample))

# COMMAND ----------

# DBTITLE 1,12. Deduplicate dictionaries by key
# MAGIC %md
# MAGIC ## 12. Deduplicate dictionaries by business key

# COMMAND ----------

# DBTITLE 1,12. Deduplicate dictionaries (code)
employees = [
    {"id": 1, "name": "Rahul", "updated": 1},
    {"id": 2, "name": "Amit", "updated": 1},
    {"id": 1, "name": "Rahul Roy", "updated": 2},
]

# Keep the record with the greatest updated value.
latest = {}
for row in employees:
    key = row["id"]
    if key not in latest or row["updated"] > latest[key]["updated"]:
        latest[key] = row

result = list(latest.values())
print(result)

# COMMAND ----------

# DBTITLE 1,13. Merge two sorted lists
# MAGIC %md
# MAGIC ## 13. Merge two sorted lists

# COMMAND ----------

# DBTITLE 1,13. Merge two sorted lists (code)
def merge_sorted(a, b):
    i = j = 0
    result = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result.append(a[i]); i += 1
        else:
            result.append(b[j]); j += 1
    result.extend(a[i:])
    result.extend(b[j:])
    return result

print(merge_sorted([1, 3, 5], [2, 4, 6]))

# COMMAND ----------

# DBTITLE 1,14. Generator for large files
# MAGIC %md
# MAGIC ## 14. Generator for large files

# COMMAND ----------

# DBTITLE 1,14. Generator for large files (code)
def read_in_batches(rows, batch_size):
    for start in range(0, len(rows), batch_size):
        yield rows[start:start + batch_size]

# For actual large files, stream rows from a file reader rather than
# keeping all rows in a list first.

# COMMAND ----------

# DBTITLE 1,15. Process large CSV in chunks
# MAGIC %md
# MAGIC ## 15. Process large CSV in Pandas chunks

# COMMAND ----------

# DBTITLE 1,15. Process large CSV in chunks (code)
import pandas as pd

for chunk in pd.read_csv("/dbfs/FileStore/input/large.csv", chunksize=100_000):
    # Validate / transform / write each chunk
    print(len(chunk))

# COMMAND ----------

# DBTITLE 1,16. Exception handling pattern
# MAGIC %md
# MAGIC ## 16. Exception handling for a pipeline step

# COMMAND ----------

# DBTITLE 1,16. Exception handling pattern (code)
try:
    process_file(file_path)
except FileNotFoundError:
    logger.exception("Input file not found: %s", file_path)
    raise
except Exception:
    logger.exception("Unexpected failure processing: %s", file_path)
    raise
finally:
    cleanup_resources()

# COMMAND ----------

# DBTITLE 1,17. List tuple set dictionary
# MAGIC %md
# MAGIC ## 17. List / tuple / set / dictionary

# COMMAND ----------

# DBTITLE 1,17. List tuple set dictionary (code)
items = [1, 2, 2]            # ordered, mutable, duplicates
fixed = (1, 2, 2)             # ordered, immutable
unique = {1, 2, 2}            # unique values
mapping = {"id": 1, "name": "A"}  # key-value mapping

# COMMAND ----------

# DBTITLE 1,18. Generator vs iterator
# MAGIC %md
# MAGIC ## 18. Generator vs iterator

# COMMAND ----------

# DBTITLE 1,18. Generator vs iterator (code)
# An iterator implements __iter__ and __next__.
# A generator is a convenient way to create an iterator using yield.

def numbers():
    yield 1
    yield 2
    yield 3

for number in numbers():
    print(number)

# COMMAND ----------

# DBTITLE 1,19. Python practice prompts
# MAGIC %md
# MAGIC ## 19. Python coding practice prompts
# MAGIC
# MAGIC 1. Reverse words in a sentence without reversing characters.
# MAGIC 2. Find the longest substring without repeating characters.
# MAGIC 3. Move all zeros to the end while preserving order.
# MAGIC 4. Find the maximum subarray sum.
# MAGIC 5. Group anagrams.
# MAGIC 6. Merge overlapping intervals.
# MAGIC 7. Implement a stack using a list.
# MAGIC 8. Read multiple JSON files and flatten nested fields.
# MAGIC 9. Compare two lists of dictionaries by primary key.
# MAGIC 10. Implement retry with exponential backoff.
# MAGIC 11. Parse a log file and count errors by hour.
# MAGIC 12. Find the most common word while excluding stop words.