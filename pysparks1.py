from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when, avg

spark = SparkSession.builder.appName("MyFirstApp").getOrCreate()

data = [("sue", 32), ("li", 3), ("bob", 75), ("heo", 13)]
df = spark.createDataFrame(data, ["first_name", "age"])


# transform with adding new colum
df_transformed = df.withColumn(
        "life_stage",
        when(col("age") < 13, "child")
        .when(col("age").between(13,19), "teenager")
        .otherwise("adult")
        )
#calling the action to show
df_transformed.show()

# aggregation with average
df_transformed.groupBy("life_stage").avg("age").show()
df_transformed.createOrReplaceTempView("people")
spark.sql("SELECT life_stage, count(*) as count FROM people GROUP BY life_stage").show()

spark.stop() # to stop the spark session
