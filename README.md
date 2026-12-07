# Fault-Tolerant Cassandra on Azure

**IS 497 – Database Administration Final Project**

**Team Members:** Kritika Agrawal and Malia Jennings

## Project Overview

This project focuses on building a fault-tolerant distributed database using Apache Cassandra on Microsoft Azure.

We use publicly available NYC Yellow Taxi Trip Records from the New York City Taxi and Limousine Commission (TLC) for January 2025 to demonstrate distributed data storage, replication, fault tolerance, database security, automated morning backups, and recovery.

Our implementation includes a three-node Cassandra cluster designed to maintain database availability when an individual node becomes unavailable.

## Project Objectives

- Deploy a three-node Apache Cassandra cluster on Microsoft Azure.
- Load and manage NYC Yellow Taxi Trip Records.
- Implement partitioning and replication.
- Demonstrate fault tolerance during node failure.
- Configure database roles, permissions, and TLS encryption.
- Automate morning backups using Linux cron jobs.
- Verify backup restoration using Docker.
- Evaluate query performance and estimated production costs.

## Technology Stack

- Apache Cassandra 5.0.9
- Microsoft Azure
- Ubuntu 24.04
- Python
- Cassandra Python Driver
- CQL
- Docker
- Azure Blob Storage
- Linux Cron
- TLS Encryption

## Project Directory Structure

```text
IS497_Final_Project/
│
├── data/
│   ├── raw/
│   │   ├── taxi_zone_lookup.csv
│   │   └── yellow_tripdata_2025-01.parquet
│   │
│   └── processed/
│       └── yellow_tripdata_2025-01_cleaned.parquet
│
├── scripts/
│   ├── clean_taxi_data.py
│   ├── inspect_taxi_data.py
│   └── inspect_zone_lookup.py
│
└── IS497_Final_Project.docx
```

## Dataset

**Source:** NYC Taxi and Limousine Commission (TLC)

**Dataset:** January 2025 Yellow Taxi Trip Records.
Link: https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page

The dataset contains pickup and drop-off timestamps, location IDs, trip distances, passenger counts, and fare amounts.

### Data Processing

Python scripts were developed to inspect and clean the dataset.

- `inspect_taxi_data.py` – Inspects the original taxi trip dataset.
- `inspect_zone_lookup.py` – Inspects the taxi zone lookup dataset.
- `clean_taxi_data.py` – Cleans the taxi trip data and generates the processed dataset.

Data cleaning included handling missing values, negative fares, and trips outside January 2025.

### Data Loading Results

- Taxi trip records loaded: 3,475,102
- Taxi zones imported: 265
- Total partitions: 7,292

## Cassandra Architecture

The database uses a three-node Cassandra cluster deployed on Microsoft Azure.

- Replication Factor: 3
- Datacenter: dc1
- Cassandra Version: 5.0.9
- Operating System: Ubuntu 24.04

The cluster uses replication to maintain multiple copies of data across nodes.

## Database Design

The trips table uses a composite partition key consisting of:

- `pickup_date`
- `pickup_location_id`

The clustering columns are:

- `pickup_datetime`
- `trip_id`

This design groups taxi trips by pickup date and location to support efficient queries.

## Security

Four security layers were implemented:

1. Network security through Azure Network Security Groups.
2. Server security through SSH keys and separate Linux accounts.
3. Database security through roles and permissions.
4. TLS encryption for client-to-node and node-to-node communication.

## Backup and Recovery

Automated morning backups were configured using Linux cron jobs.

**Backup Schedule (UTC):**

| Node | Time |
|---|---|
| Node 1 | 08:00 |
| Node 2 | 08:15 |
| Node 3 | 08:30 |

The backup process includes Cassandra snapshots, schema exports, compression, and uploads to Azure Blob Storage using managed identity.

A 30-day retention policy was configured.

### Restore Verification

Backups were restored outside Azure using Docker.

Five verification checks were completed, and all five matched the original database:

- Trip partitions: 7,292
- Taxi zones: 265
- Zone 161, January 23 trips: 8,323
- Zone 132, January 10 trips: 5,086
- First five trip IDs: Matched

## Fault Tolerance Testing

We stopped node 3 to simulate a node failure.

Reads and writes continued successfully using QUORUM consistency.

After restarting node 3, we executed `nodetool repair` and verified the previously written record using CONSISTENCY ALL.

## Query Performance

Median query times over five runs:

| Query | Median Time |
|---|---:|
| Single trip (full key) | 16.4 ms |
| 100 trips (one partition) | 9.3 ms |
| Zone lookup | 11.3 ms |

All three query medians were below 20 milliseconds.

## Cost Analysis

Estimated production costs:

| Pricing Model | Monthly Cost |
|---|---:|
| Pay-as-you-go | $677 |
| 1-year reserved | $441 |
| 3-year reserved | $321 |

The test environment cost approximately $31 at the time of the presentation.

## Team Members

- Kritika Agrawal
- Malia Jennings

**Course:** IS 497 – Database Administration

**Project:** Fault-Tolerant Cassandra on Azure

---

*Developed for academic purposes as part of the IS 497 Database Administration final project.*
