# bigtable-vs-spanner

# Bigtable vs Spanner Comparison

This project demonstrates the differences between Google Cloud Bigtable and Cloud Spanner, two powerful database services with distinct use cases.

## Overview

### Google Cloud Bigtable
- **Type**: NoSQL wide-column database
- **Best for**: High-throughput, low-latency workloads
- **Use cases**: 
  - Time-series data
  - IoT data ingestion
  - Real-time analytics
  - Ad tech
  - Financial data
- **Characteristics**:
  - Schema-less design
  - Excellent for read/write heavy workloads
  - Scales horizontally
  - Eventual consistency (single region)
  - Lower cost for high-volume data

### Google Cloud Spanner
- **Type**: Relational database with global consistency
- **Best for**: Mission-critical applications requiring ACID transactions
- **Use cases**:
  - Financial transactions
  - Inventory management
  - Multi-region applications
  - Applications requiring strong consistency
- **Characteristics**:
  - SQL interface
  - ACID transactions across regions
  - Strong consistency globally
  - Automatic sharding and replication
  - Higher cost but more features

## Key Differences

| Feature | Bigtable | Spanner |
|---------|----------|---------|
| Data Model | Wide-column (NoSQL) | Relational (SQL) |
| Consistency | Eventual (single region) | Strong (global) |
| Transactions | Limited | Full ACID |
| Query Language | Custom API | SQL |
| Latency | Very low | Low |
| Throughput | Very high | High |
| Cost | Lower | Higher |
| Best For | Analytics, time-series | Transactions, consistency |

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up Google Cloud credentials:
```bash
export GOOGLE_APPLICATION_CREDENTIALS="path/to/your/credentials.json"
```

3. Create instances in Google Cloud Console:
   - Bigtable instance
   - Spanner instance

4. Update configuration in the example files with your:
   - Project ID
   - Instance IDs
   - Table/Database names

## Usage

Run the comparison demo:
```bash
python comparison.py
```

Or run individual examples:
```bash
python bigtable_example.py
python spanner_example.py
```

## Project Structure

- `bigtable_example.py` - Bigtable operations (CRUD)
- `spanner_example.py` - Spanner operations (CRUD with transactions)
- `comparison.py` - Side-by-side comparison demo
- `requirements.txt` - Python dependencies

