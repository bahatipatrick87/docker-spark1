# System Architecture

## Spark Standalone Cluster

### Container Structure
```
docker-compose.yml
├── spark-master:
│   └── Spark Master (cluster manager)
│       └── Port 7077
├── spark-worker-1:
│   └── Spark Worker (executor)
└── spark-worker-2:
    └── Spark Worker (executor)
```

### Deployment Features
- Pure Spark deployment (no Hadoop/HDFS)
- Container-based isolation
- Scalable worker nodes
- Simple file distribution

## Data Flow
1. Input data (`customer_data.csv`) distributed to workers
2. Feature engineering and standardization
3. Model training on distributed data
4. Predictions and evaluation
5. Output in CSV and Parquet formats

## File Distribution Strategy
- Option 1: Using `spark-submit --files`
  ```bash
  spark-submit --master spark://spark-master:7077 \
              --files /opt/customer_data.csv \
              /opt/scenario2_ml.py
  ```

- Option 2: Node-local file placement
  ```bash
  # Copy to each worker node
  docker cp customer_data.csv spark-worker-1:/opt/
  docker cp customer_data.csv spark-worker-2:/opt/
  ```