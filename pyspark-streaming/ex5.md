# The .ipynb file that shows you could run the full exercise(had to edit it to make it work):
[notebook](./pyspark_structured_streaming_wikimedia(1).ipynb)

# screenshots of the run:
![kafka console](<Screenshot%202026-12-30%20142548.png>)

![sql result](./Screenshot%202026-12-30%20142650.png)


docker exec -it 4a4994ce478b9e39580982fa51204bf9646bdddc86c453acf1908f22071c66c2 /opt/kafka/bin/kafka-console-consumer.sh --bootstrap-server localhost:9092 --topic input_topic_1 --from-beginning