import sys
from pyspark import SparkContext, SparkConf

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: wordcount <input_folder>", file=sys.stderr)
        sys.exit(-1)

    conf = SparkConf().setAppName("python-word-count")
    sc = SparkContext(conf=conf)

    text_file = sc.textFile("hdfs://" + sys.argv[1])
    words_len = text_file.flatMap(
                 lambda line: line.replace(",", " ")
                                 .replace(".", " ")
                                 .replace("-", "")
                                 .replace("(", "")
                                 .replace(")", "")
                                 .replace("'", "")
                                 .replace('"', "")
                                 .replace(":", "")
                                 .replace(";", "")
                                 .replace("?", "")
                                 .replace("!", "")
                                 .replace("`", "")
                                 .replace("_", "")
                                 .split()
             ) \
             .map(lambda word: (word, len(word))) \
             .distinct()

    longest_word_pair = words_len.reduce(lambda a, b: a if a[1] >= b[1] else b)    
             
    # "takeOrdered" is an action. 
    words_len_list = words_len.takeOrdered(40, key = lambda x: -x[1])
    print("--------------------------------------------")
    print("word lengths:")
    # print (repr(list)[1:-1])
    print(*words_len_list, sep="\n")
    print("--------------------------------------------")
    print("longest word(with length):")
    print(longest_word_pair)
    print("--------------------------------------------")
    print("longest word:")
    print(longest_word_pair[0])
    print("--------------------------------------------")
