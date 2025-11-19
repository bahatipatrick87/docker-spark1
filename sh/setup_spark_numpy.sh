#!/bin/bash
# Install numpy in Spark containers (required for MLlib)
# Run this after starting containers with: docker-compose up -d

echo "Installing numpy in Spark containers..."
echo ""

echo "Installing in spark-master..."
docker exec spark-master apk add --no-cache py3-numpy > /dev/null 2>&1

echo "Installing in spark-worker-1..."
docker exec spark-worker-1 apk add --no-cache py3-numpy > /dev/null 2>&1

echo "Installing in spark-worker-2..."
docker exec spark-worker-2 apk add --no-cache py3-numpy > /dev/null 2>&1

echo ""
echo "✅ numpy installed in all Spark containers!"
echo ""
echo "Note: This installation is temporary and will be lost when containers restart."
echo "Run this script again after restarting containers."






