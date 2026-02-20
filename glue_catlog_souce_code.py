import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job

args = getResolvedOptions(sys.argv, ['JOB_NAME'])
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

# Script generated for node AWS Glue Data Catalog
AWSGlueDataCatalog_node1771593482158 = glueContext.create_dynamic_frame.from_catalog(database="chaitu_saaransh", table_name="saaransh_data_lake_dev_224461848039", transformation_ctx="AWSGlueDataCatalog_node1771593482158")

job.commit()
