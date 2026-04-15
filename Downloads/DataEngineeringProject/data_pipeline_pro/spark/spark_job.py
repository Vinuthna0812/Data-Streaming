from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("Analytics").getOrCreate()

df = spark.read.csv("../storage/output.csv", header=False)

df = df.toDF("user_id", "event", "timestamp")

df.groupBy("event").count().show()
