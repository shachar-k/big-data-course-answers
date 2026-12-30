
jupyter notebook: https://github.com/shachar-k/big-data-course-answers/blob/main/sparksql.ipynb

df_lines = spark.read.format("com.databricks.spark.csv").options(header='true') \
    .load("/Users/ran/projects/pyspark/simpsons/simpsons_script_lines.csv")

df_lines.createOrReplaceTempView("lines_table")

## print lines file schema
df_lines.printSchema()

## print all fields for first 5 rows
spark.sql("SELECT * from lines_table").show(5)

## print the shortest 10 script lines: 
spark.sql("SELECT word_count AS wc, raw_text FROM lines_table WHERE try_cast(word_count AS INT) > 0 ORDER BY wc ") \
    .show(10,False)

## count the scenes that took more than 10 minutes
spark.sql("SELECT count(*) FROM lines_table WHERE try_cast(timestamp_in_ms AS INT) > (10 * 60 * 1000)").show()

## print the first 50 locations that has the word "Springfield" in them , ignoring letters case.
spark.sql("select * from locations_tb where name like '%Springfield%'").show(50)  

          
## print 20 quotes that are located in any place that has Jerusalem in its name. 
## Note that Jerusalem may appear in any case and in any part of the location name.
## Use JOIN for this query on another table
spark.sql("select li.raw_text, loc.name " \
"from lines_table li, locations_tb loc " \
"where li.location_id = loc.id " \
"and loc.name like '%Jerusalem%'").show(20)

## print first 20 most used locations with the count of lines spoken in them.
## use GROUP BY for that
spark.sql("select count(*), loc.name " \
"from lines_table li, locations_tb loc " \
"where loc.id = li.location_id "  \
"group by loc.name " \
"order by count(*) desc").show(20)

## find the seasons in which the average imdb rating was the highest. 
## Print the seasons number, the number of episodes in each one and the average rating 
## in a descending order from highest average rating to lowest.
spark.sql("select season, count(*) as episode_num,avg(imdb_rating) as avg_rating " \
"from episodes_tb " \
"group by season " \
"order by avg_rating desc").show(30)

# ex2:  highst rating to votes ratio for season:

spark.sql("select season, " \
"count(*) as episode_num, " \
"sum(imdb_votes) / avg(imdb_rating)  as ratio, " \
"sum(imdb_votes) as votes_amount, " \
"avg(imdb_rating) as avg_rating " \
"from episodes_tb " \
"group by season " \
"order by ratio desc").show(30)
