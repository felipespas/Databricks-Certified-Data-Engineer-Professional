# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %fs ls 'dbfs:/mnt/uploads'

# COMMAND ----------

dbutils.secrets.help()

# COMMAND ----------

db_password = dbutils.secrets.get("bookstore_dev", "db_password")

# COMMAND ----------

print(db_password)