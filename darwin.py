from pyspark.sql import SparkSession
from pyspark.sql import functions as F
##i need to make an wtl pipline 1.read the csv file and return a df,next for each point calculate the max and avg plugin
##save the output a a parquet letss goo dd we practised 
## start with initiating a spark session pretty straight no issue
## next extract function practised clean

class ChargePointsETLJob:
    input_path = 'data/input/electric-chargepoints-2017.csv'
    output_path = 'data/output/chargpoints-2017-analysis'
    def __init__(self):
        self.spark=(
            SparkSession.builder
            .master("local[*]")
            .appName("ChargePointsETL")
            .getOrCreate()
        )
    def extract(self,input_path):
        return self.spark.read.csv(
            input_path,
            header = True,
            inferSchema = True

        )
    def transform(self,df):
        cleaned_df = df.filter(F.col("PlugInDuration").isNotNull())

        return(
            cleaned_df.groupby("CPID")
            .agg(
                F.round(F.max("PlugInDuration"),2).alias("max_duration"),
                F.round(F.avg("PlugInDuration"),2).alias("average_duration")

            )
            .withColumnRenamed("CPID","chargepoint_id")

        )
    def load(self,df,output_path):
        df.write.mode("overwrite").parquet(output_path)
    def run(self):
        raw_df = self.extract(self.input_path)
        transformed_df = self.transform(raw_df)
        self.load(transformed_df,self.output_path)
if __name__ == "__main__":
    job = ChargePointsETLJob()
    job.run()

    