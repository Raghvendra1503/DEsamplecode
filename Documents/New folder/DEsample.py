# Step 1: Import libraries
import pandas as pd
from pyspark.sql import SparkSession

# Step 2: Create Spark session
spark = SparkSession.builder \
    .appName("User Input Data Engineering") \
    .getOrCreate()

# Step 3: Take user input
data = []
n = int(input("Enter number of records: "))

for i in range(n):
    print(f"\nEnter details for record {i+1}")
    name = input("Enter name: ")
    age = int(input("Enter age: "))
    city = input("Enter city: ")
    
    data.append([name, age, city])

# Step 4: Create Pandas DataFrame
df_pandas = pd.DataFrame(data, columns=["Name", "Age", "City"])

print("\nPandas DataFrame:")
print(df_pandas)

# Step 5: Convert Pandas → PySpark DataFrame
df_spark = spark.createDataFrame(df_pandas)

print("\nPySpark DataFrame:")
df_spark.show()

# Step 6: Register as SQL Table
df_spark.createOrReplaceTempView("people")

# Step 7: Run SQL Query
result = spark.sql("""
    SELECT Name, Age 
    FROM people 
    WHERE Age > 25
""")

print("\nSQL Query Result (Age > 25):")
result.show()

# Step 8: Stop Spark
spark.stop()