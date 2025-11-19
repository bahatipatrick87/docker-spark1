from pyspark import SparkContext
from pyspark.streaming import StreamingContext
# Create a local StreamingContext with two working threads and batch interval of 1 second
sc = SparkContext("local[2]", "NetworkWordCount")
ssc = StreamingContext(sc, 1)
# Connect to hostname:port, e.g., localhost:9999
lines = ssc.socketTextStream("127.0.0.1", 9999)
# Split each line into words
words = lines.flatMap(lambda line: line.split(" "))
# Count each word in each batch
pairs = words.map(lambda word: (word, 1))
word_counts = pairs.reduceByKey(lambda x, y: x + y)
# Print the word counts
word_counts.pprint()
# Start computation and wait for the streaming to finish
ssc.start()
ssc.awaitTermination()