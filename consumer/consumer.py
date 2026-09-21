# Engineer B - Consumer
# Reads the finance data using PySpark

from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField
from pyspark.sql.types import StringType, DoubleType, IntegerType


# Start Spark
spark = SparkSession.builder \
    .appName("FinanceConsumer") \
    .getOrCreate()


# Define the data contract
schema = StructType([
    StructField("event_id", StringType(), False),
    StructField("symbol", StringType(), False),
    StructField("price", DoubleType(), False),
    StructField("volume", IntegerType(), False),
    StructField("timestamp", StringType(), False)
])


# Read the mock JSON data
data = spark.read \
    .option("multiline", "true") \
    .schema(schema) \
    .json("consumer/mock_data.json")


# Show the data
print("Finance Data:")
data.show()


# Show the schema
print("Data Schema:")
data.printSchema()


# Stop Spark
spark.stop()