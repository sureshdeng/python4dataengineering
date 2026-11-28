from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when, avg

spark = SparkSession.builder.appName("MyFirstApp").getOrCreate()

data = ["suresh", 32), ("limon", 18), ("bob", 24), ("Ganesh", 21), ("Rajendra", 17),("Parbati", 30)]

df = spark.createDataFrame(data, ["first_name", "age"])

df_transformed = df.withColumn(
        "life_stage",
        when(col("age") < 13, "child")
        .when(col("age").between(13,19), "teenager")
        .otherwise("adult")
        )

df_transformed.show()


df_transformed.groupBy("life_stage").avg("age").show()


df_transformed.createOrReplaceTempView("people")
spark.sql("SELECT life_stage, count(*) as COUNT FROM people GROUP BY life_stage").show()



spark.stop()
