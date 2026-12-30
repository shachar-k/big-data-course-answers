# pip install pandas

import threading
import time
from pathlib import Path
import pandas as pd
from kafka import KafkaConsumer
from kafka import KafkaProducer
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, from_json, expr
from pyspark.sql.types import StructType, StringType, IntegerType
from pyspark.streaming import StreamingContext

KAFKA_BROKER_URL = "localhost:9092"
KAFKA_TOPIC = "input_topic_1"

producer = KafkaProducer(bootstrap_servers=KAFKA_BROKER_URL)


input_file = Path(__file__).resolve().parent / "input" / "Electric_Vehicle_Population_Data.csv"
text_file = pd.read_csv(input_file).head(1000) # too much data , jupyter crashes so im limiting it

for record in text_file.to_json(orient="records", lines=True).splitlines():
    producer.send(KAFKA_TOPIC, value=record.encode("utf-8"))

producer.flush()
