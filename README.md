# Fault-Tolerant Cassandra on Azure

**IS 497 – Database Administration Final Project**

**Team Members:** Kritika Agrawal and Malia Jennings

## Project Overview

This project focuses on building and managing a fault-tolerant distributed database using **Apache Cassandra 5.0.9** deployed on **Microsoft Azure**.

We use publicly available NYC Yellow Taxi Trip Records from the New York City Taxi and Limousine Commission (TLC) for January 2025 to demonstrate distributed data storage, replication, fault tolerance, database security, automated backups, and recovery.

The project implements a three-node Cassandra cluster designed to maintain database availability even when an individual node becomes unavailable.

## Project Objectives

- Build a distributed NoSQL database using Apache Cassandra.
- Deploy and configure a three-node Cassandra cluster on Microsoft Azure.
- Implement data partitioning and replication.
- Demonstrate fault tolerance during node failure.
- Configure database authentication, authorization, and TLS encryption.
- Automate nightly database backups.
- Verify backup restoration in an independent Docker environment.
- Evaluate query performance and estimated production costs.

## Technology Stack

| Technology | Purpose |
|---|---|
| Apache Cassandra 5.0.9 | Distributed NoSQL database |
| Microsoft Azure | Cloud infrastructure |
| Ubuntu 24.04 | Operating system |
| Python | Data cleaning and loading |
| Cassandra Python Driver | Database connectivity and data loading |
| CQL | Database schema and queries |
| Docker | Independent backup restoration testing |
| Azure Blob Storage | Backup storage |
| Linux Cron | Automated backup scheduling |
| TLS | Encrypted communication |

## System Architecture

The project uses a three-node Cassandra cluster deployed in Azure's North Central US region.

**Cluster Configuration:**

| Component | Configuration |
|---|---|
| Number of nodes | 3 |
| Node 1 | 10.0.0.4 |
| Node 2 | 10.0.0.5 |
| Node 3 | 10.0.0.6 |
| Datacenter | dc1 |
| Replication Factor | 3 |
| Cassandra Version | 5.0.9 |
| Operating System | Ubuntu 24.04 |

Each row is replicated across three nodes to provide redundancy and support continued operation during an individual node failure.

## Dataset

**Source:** NYC Taxi and Limousine Commission (TLC)

**Dataset:** Yellow Taxi Trip Records – January 2025

The dataset contains information such as:
- Pickup and drop-off timestamps
- Pickup and drop-off location IDs
- Trip distances
- Passenger counts
- Fare amounts

**Data Processing:**
- Downloaded the January 2025 Parquet dataset.
- Inspected and cleaned the data using Python.
- Handled missing values, negative fares, and out-of-month trips.
- Loaded the processed records into Cassandra.

**Data Loading Results:**
- Total taxi trips loaded: 3,475,102
- Taxi zones imported: 265
- Total partitions: 7,292

## Database Design

The primary trips table uses the following primary key:

```sql
PRIMARY KEY (
    (pickup_date, pickup_location_id),
    pickup_datetime,
    trip_id
)
```

**Partition Key:**
- pickup_date
- pickup_location_id

**Clustering Columns:**
- pickup_datetime
- trip_id

This query-oriented data model groups taxi trips by pickup date and pickup location, allowing efficient retrieval of records for specific dates and zones.

## Security Implementation

Security was implemented through four layers:

1. **Network Security:** Azure Network Security Groups restrict SSH access to team IP addresses and Cassandra communication to cluster nodes.
2. **Server Security:** SSH key authentication and separate Linux accounts.
3. **Database Security:** Role-based access control and least-privilege permissions.
4. **Encryption:** TLS encryption for client-to-node and node-to-node communication.

Database roles include administrative, read-write, and read-only users. The default Cassandra account was disabled.

## Backup and Recovery

Automated nightly backups were configured using Linux cron jobs.

**Backup Process:**
1. Create Cassandra snapshots using `nodetool snapshot`.
2. Export database schema using `cqlsh DESCRIBE`.
3. Compress backup files into `.tar.gz` archives.
4. Upload archives to Azure Blob Storage using managed identity.
5. Apply a 30-day retention policy through Azure lifecycle management.

**Backup Verification:**

A nightly backup was restored outside Azure using Docker and Cassandra's `nodetool import`.

Five verification checks were performed:

| Verification | Result |
|---|---|
| Trip partitions (7,292) | Passed |
| Taxi zones (265) | Passed |
| Zone 161, January 23 trips (8,323) | Passed |
| Zone 132, January 10 trips (5,086) | Passed |
| First five trip IDs | Matched |

All five verification checks matched the original database.

## Fault Tolerance Testing

Fault tolerance was demonstrated by simulating a node failure.

**Testing Process:**

1. Verify that all three Cassandra nodes are healthy.
2. Stop node 3.
3. Execute read and write operations using QUORUM consistency.
4. Restart node 3.
5. Execute `nodetool repair`.
6. Verify the previously written record using CONSISTENCY ALL.

**Result:** Reads and writes continued successfully while one node was unavailable, demonstrating fault tolerance with a replication factor of 3.

## Query Performance

Query performance was evaluated using `cqlsh TRACING`, with five runs per query.

| Query | Median Execution Time |
|---|---:|
| Single trip (full key) | 16.4 ms |
| 100 trips (one partition) | 9.3 ms |
| Zone lookup | 11.3 ms |

All three query medians were below 20 milliseconds.

## Cost Analysis

The estimated production costs for the Azure environment are:

| Pricing Model | Estimated Monthly Cost |
|---|---:|
| Pay-as-you-go | $677 |
| 1-year reserved | $441 |
| 3-year reserved | $321 |

The production configuration uses three E4ads v5 virtual machines, Premium SSD storage, and backup capacity.

The test environment cost approximately $31 at the time of the presentation.

## Challenges and Lessons Learned

During implementation, we encountered several technical challenges:

- **Datacenter mismatch:** A duplicate `endpoint_snitch` configuration line caused node 1 to identify itself with the wrong datacenter. We corrected the configuration and rebuilt node 1.
- **TLS keystore permissions:** Node 2 could not access its TLS keystore. We resolved this by granting the Cassandra service account the required certificate-folder permissions.
- **Azure resource limitations:** VM capacity errors and student quota restrictions influenced our infrastructure choices.

These challenges helped us understand the importance of proper cluster configuration, access permissions, cloud resource management, and distributed database administration.

## Project Outcomes

The project successfully demonstrates:

- A three-node distributed Cassandra cluster on Azure.
- Replication factor 3 and partition-based data organization.
- Successful loading of approximately 3.48 million taxi trip records.
- Role-based security and TLS encryption.
- Automated nightly backups.
- Successful restoration outside Azure with five matching verification checks.
- Continued read and write operations during a node failure.
- Query performance measurements and production cost estimates.

## Team Members

- **Kritika Agrawal**
- **Malia Jennings**

**Course:** IS 497 – Database Administration

**Project:** Fault-Tolerant Cassandra on Azure

---

*This project was developed for academic purposes as part of the IS 497 Database Administration final project.*
