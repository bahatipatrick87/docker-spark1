#!/bin/bash
ITER=1
MAX_ITER=10
INPUT="file:///tmp/webgraph.txt"
OUTPUT_BASE="file:///tmp/pagerank_local_output"

# Copy input file to /tmp if not already there
cp webgraph.txt /tmp/webgraph.txt

while [ $ITER -le $MAX_ITER ]; do
  echo "=== Running PageRank Iteration $ITER of $MAX_ITER ==="
  OUTPUT="${OUTPUT_BASE}_${ITER}"

  # Remove old output if exists (local file path)
  rm -rf /tmp/pagerank_local_output_${ITER}

  # Run Hadoop Streaming in local mode
  hadoop jar $HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-*.jar \
    -D mapreduce.framework.name=local \
    -files pagerank_mapper.py,pagerank_reducer.py \
    -mapper "python3 pagerank_mapper.py" \
    -reducer "python3 pagerank_reducer.py" \
    -input ${INPUT} \
    -output ${OUTPUT}

  # Prepare input for next iteration
  INPUT="${OUTPUT}/part-00000"

  ITER=$((ITER+1))
done




##some udeful commands to view final output

#  cat /tmp/pagerank_local_output_10/part-00000 | sed -n '1,50p'
#  cat /tmp/pagerank_local_output_10/part-00000 | sort -k2 -nr | head -n 50



##
 ##Facebook has the highest rank — it receives many inbound links.

#Wikipedia is lowest — likely a dangling node or poorly linked.

#The damping factor (0.85) ensures no page gets zero rank.


