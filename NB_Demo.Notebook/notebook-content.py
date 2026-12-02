# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "4a60c7e7-0ffd-4c58-8684-e17457f51d94",
# META       "default_lakehouse_name": "LH_Demo",
# META       "default_lakehouse_workspace_id": "9e65b4ac-0a61-46c5-b133-422a580ef56c",
# META       "known_lakehouses": [
# META         {
# META           "id": "4a60c7e7-0ffd-4c58-8684-e17457f51d94"
# META         }
# META       ]
# META     }
# META   }
# META }

# CELL ********************

print("Version 2")
df = spark.sql("SHOW TABLES")
display(df)


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
