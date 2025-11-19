#!/bin/bash
# Test Scenario 2 in Docker container

set -e

echo "============================================================"
echo "Testing Scenario 2: MLlib Logistic Regression (Container)"
echo "============================================================"

# Check if containers are running
if ! docker ps | grep -q spark-master; then
    echo "❌ Spark containers are not running!"
    echo "Please start them with: docker-compose up -d"
    exit 1
fi

echo "✅ Spark containers are running"
echo ""

# Check and install numpy if needed
echo "Checking for numpy in Spark containers..."
if ! docker exec spark-master python3 -c "import numpy" > /dev/null 2>&1; then
    echo "Installing numpy in Spark containers (required for MLlib)..."
    docker exec spark-master apk add --no-cache py3-numpy > /dev/null 2>&1
    docker exec spark-worker-1 apk add --no-cache py3-numpy > /dev/null 2>&1
    docker exec spark-worker-2 apk add --no-cache py3-numpy > /dev/null 2>&1
    echo "✅ numpy installed"
else
    echo "✅ numpy already installed"
fi
echo ""

# Paths inside container
CONTAINER_DATA="/app/data/data/customer_data.csv"
CONTAINER_SCRIPT="/app/data/scripts/scenario2.py"
CONTAINER_OUTPUT="/app/data/results/scenario2_output"

echo "Input: $CONTAINER_DATA"
echo "Script: $CONTAINER_SCRIPT"
echo "Output: $CONTAINER_OUTPUT"
echo ""

# Run the script in spark-master container
echo "Submitting job to Spark cluster..."
echo ""
docker exec spark-master bash -c "
    cd /app/data && \
    /spark/bin/spark-submit \
        --master spark://spark-master:7077 \
        --files $CONTAINER_DATA \
        $CONTAINER_SCRIPT \
        --input $CONTAINER_DATA \
        --output $CONTAINER_OUTPUT \
        --container \
        --master spark://spark-master:7077
"

echo ""
echo "✅ Container test completed!"
echo "Check outputs in: results/scenario2_output"

