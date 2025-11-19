#!/bin/bash
# Test Housing Price Prediction MLlib Script in Docker Container
# ==============================================================
# This script tests the housing ML pipeline in Docker container mode.

set -e

echo "============================================================"
echo "Testing Housing Price Prediction MLlib (Container Mode)"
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
# Wait for containers to be ready (not restarting)
echo "Waiting for containers to be ready..."
for i in {1..30}; do
    if docker exec spark-master echo "ready" > /dev/null 2>&1; then
        break
    fi
    echo "  Waiting... ($i/30)"
    sleep 2
done

if docker exec spark-master python3 -c "import numpy" > /dev/null 2>&1; then
    echo "✅ numpy already installed"
else
    echo "Installing numpy in Spark containers (required for MLlib)..."
    docker exec spark-master apk add --no-cache py3-numpy 2>&1 | tail -3 || echo "⚠️  numpy install may have issues (continuing anyway)"
    docker exec spark-worker-1 apk add --no-cache py3-numpy 2>&1 | tail -3 || echo "⚠️  numpy install may have issues (continuing anyway)"
    docker exec spark-worker-2 apk add --no-cache py3-numpy 2>&1 | tail -3 || echo "⚠️  numpy install may have issues (continuing anyway)"
    echo "✅ numpy installation attempted"
fi
echo ""

# Paths inside container
CONTAINER_DATA="/app/data/data/housing_dataset.csv"
CONTAINER_SCRIPT="/app/data/scripts/housing_ml.py"
CONTAINER_OUTPUT="/app/data/results/housing_ml_output"

echo "Input: $CONTAINER_DATA"
echo "Script: $CONTAINER_SCRIPT"
echo "Output: $CONTAINER_OUTPUT"
echo ""

# Verify files exist in container
echo "Verifying files exist in container..."
if ! docker exec spark-master test -f "$CONTAINER_SCRIPT"; then
    echo "❌ Error: Script not found in container: $CONTAINER_SCRIPT"
    echo "Checking container mount..."
    docker exec spark-master ls -la /app/data/ | head -20
    echo ""
    echo "💡 Solution: Restart containers to refresh volume mounts:"
    echo "   docker-compose restart spark-master spark-worker-1 spark-worker-2"
    exit 1
fi

if ! docker exec spark-master test -f "$CONTAINER_DATA"; then
    echo "❌ Error: Data file not found in container: $CONTAINER_DATA"
    echo "Checking data directory..."
    docker exec spark-master ls -la /app/data/data/ 2>&1 | head -10 || echo "Data directory not found"
    exit 1
fi

echo "✅ All required files found in container"
echo ""

# Create output directory in container
echo "Creating output directory..."
docker exec spark-master bash -c "mkdir -p $CONTAINER_OUTPUT" || true

# Run the script in spark-master container
echo "Submitting job to Spark cluster..."
echo "This may take several minutes depending on dataset size..."
echo "NOTE: Using increased memory (3g driver, 4g executor) to handle ML workload"
echo ""

set +e  # Don't exit on error, we want to check the output
docker exec spark-master bash -c "
    cd /app/data && \
    /spark/bin/spark-submit \
        --master spark://spark-master:7077 \
        --driver-memory 3g \
        --executor-memory 4g \
        --executor-cores 2 \
        --conf spark.sql.shuffle.partitions=30 \
        --conf spark.driver.maxResultSize=1g \
        --conf spark.memory.fraction=0.8 \
        --conf spark.memory.storageFraction=0.3 \
        --conf spark.sql.adaptive.enabled=true \
        --conf spark.sql.adaptive.coalescePartitions.enabled=true \
        --conf spark.sql.broadcastTimeout=600 \
        --conf spark.executor.memoryFraction=0.8 \
        --conf spark.network.timeout=600s \
        --files $CONTAINER_DATA \
        $CONTAINER_SCRIPT \
        --input $CONTAINER_DATA \
        --output $CONTAINER_OUTPUT \
        --master spark://spark-master:7077
"

EXIT_CODE=$?
set -e

echo ""
if [ $EXIT_CODE -eq 0 ]; then
    echo "✅ Container test completed successfully!"
    echo ""
    echo "Checking output files..."
    docker exec spark-master bash -c "ls -lah $CONTAINER_OUTPUT" 2>/dev/null || echo "Output directory not found"
    echo ""
    echo "Check outputs in: results/housing_ml_output"
    echo "  - predictions/ (Parquet format)"
    echo "  - predictions_csv/ (CSV format)"
    echo "  - evaluation_summary.txt"
else
    echo "❌ Container test failed with exit code: $EXIT_CODE"
    echo "Check the logs above for error details."
    exit $EXIT_CODE
fi

