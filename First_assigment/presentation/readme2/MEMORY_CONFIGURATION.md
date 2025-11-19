# Memory Configuration for Spark Containers

## Overview
This document describes the memory configuration changes made to the Docker Compose setup to handle ML workloads and prevent OOM (Out of Memory) errors.

## Changes Made

### 1. Spark Master Container
- **Container Memory Limit**: 4GB
- **Memory Reservation**: 2GB
- **Spark Daemon Memory**: 2GB
- **JVM Options**: -Xmx2g -Xms1g

### 2. Spark Worker Containers (worker-1 and worker-2)
- **Container Memory Limit**: 6GB per worker
- **Memory Reservation**: 4GB per worker
- **Spark Worker Memory**: 4GB (available for executors)
- **Spark Worker Cores**: 4 cores per worker
- **Spark Daemon Memory**: 1GB
- **JVM Options**: -Xmx1g -Xms512m

### 3. Spark Application Configuration
- **Driver Memory**: 2GB (updated in test script)
- **Executor Memory**: 2GB (updated in test script)
- **Executor Cores**: 2 cores per executor
- **Max Result Size**: 512MB
- **Memory Fraction**: 0.6 (60% of executor memory for execution)
- **Storage Fraction**: 0.3 (30% of execution memory for caching)

## Total Memory Allocation
- **Spark Master**: 4GB
- **Spark Worker 1**: 6GB
- **Spark Worker 2**: 6GB
- **Total**: 16GB for Spark cluster

## How to Apply Changes

1. **Restart the containers** to apply new memory settings:
   ```bash
   docker-compose down
   docker-compose up -d
   ```

2. **Verify memory settings**:
   ```bash
   docker stats spark-master spark-worker-1 spark-worker-2
   ```

3. **Check Spark worker UI**:
   - Spark Master: http://localhost:8080
   - Spark Worker 1: http://localhost:8081
   - Spark Worker 2: http://localhost:8082

## Notes

- The `mem_limit` and `mem_reservation` settings work in standalone Docker Compose mode
- Spark environment variables (SPARK_WORKER_MEMORY, etc.) control how Spark uses the container memory
- Container memory limits prevent containers from using more than allocated host memory
- The 2GB difference between container limit (6GB) and Spark worker memory (4GB) leaves room for OS, JVM overhead, and other processes

## Troubleshooting

If you still experience OOM errors:

1. **Check available host memory**:
   ```bash
   free -h
   ```

2. **Verify container memory limits**:
   ```bash
   docker inspect spark-worker-1 | grep -i memory
   ```

3. **Reduce memory if host has limited RAM**:
   - Edit `docker-compose.yml` and reduce `mem_limit` and `SPARK_WORKER_MEMORY` values
   - Reduce executor memory in `test_housing_ml_container.sh`

4. **Check Spark UI** for memory usage metrics during job execution

## Memory Usage Breakdown

For a 2GB executor:
- **Execution Memory**: ~1.2GB (60% of 2GB)
- **Storage Memory**: ~360MB (30% of 1.2GB)
- **Reserved Memory**: ~384MB (for system overhead)
- **Other**: Remaining for JVM overhead and Python processes
