import sys
from pyspark import SparkContext, SparkConf

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: wordcount <input_folder>", file=sys.stderr)
        sys.exit(-1)

    conf = SparkConf().setAppName("python-word-count")
    sc = SparkContext(conf=conf)

    text_file = sc.textFile("hdfs://" + sys.argv[1])
    words_in_line = text_file.map(lambda line: (line, line.split(" ")))
    words_in_line_count = words_in_line.map(lambda line_tuple: (line_tuple[0], len(line_tuple[1]))) \
                            .sortBy(lambda line_tuple: -line_tuple[1])

    sample_line_words = words_in_line.takeSample(False,10,seed=42)
    words_in_line_count_first_40 = words_in_line_count.take(40)
    result = words_in_line_count.first()

    print("--------------------------------------------")
    print("words in lines debug:")
    print(*sample_line_words, sep="\n")
    print("--------------------------------------------")
    print("words in lines count ordered:")
    print(*words_in_line_count_first_40, sep="\n")
    print("--------------------------------------------")
    print("result:")
    print(result)
    print("--------------------------------------------")


