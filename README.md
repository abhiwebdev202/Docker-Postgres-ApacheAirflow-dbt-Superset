# Docker-Postgres-ApacheAirflow-dbt-Superset
Modern Data Stack ELT Platform

# Modern Data Stack ELT Platform

## Airflow | dbt | PostgreSQL | Apache Superset | Docker

A production-style **Modern Data Stack ELT platform** built to demonstrate end-to-end data engineering workflows including data ingestion, orchestration, transformation, data modelling, and business intelligence reporting.

The project implements an **ELT (Extract, Load, Transform)** architecture using industry-standard open-source technologies.

---

# Project Overview

Modern analytics platforms require reliable pipelines that can ingest raw data, transform it into analytics-ready datasets, and provide insights through BI tools.

This project demonstrates:

- Automated data pipeline orchestration using **Apache Airflow**
- Data transformation using **dbt (Data Build Tool)**
- Analytical data modelling using **PostgreSQL**
- Containerized infrastructure using **Docker Compose**
- Business dashboards using **Apache Superset**

---

# Architecture

                  Source Data
                      |
                      |
              Python Data Ingestion
                      |
                      |
              PostgreSQL Raw Layer
                      |
                      |
                Apache Airflow
          (Pipeline Orchestration)
                      |
                      |
                    dbt
          (Transform & Model Data)
                      |
        --------------------------------
        |                              |
   Staging Models                 Mart Models
 (Clean & Standardize)        (Analytics Tables)
        |                              |
        --------------------------------
                      |
                      |
              PostgreSQL Analytics Layer
                      |
                      |
              Apache Superset
             (BI Dashboards)
                      |
                      |
              Business Insights

# 4. Apache Superset Dashboards

Built interactive dashboards for business users.

Dashboard examples:

- Sales performance
- Customer analysis
- Product trends
- Revenue metrics

Dashboard workflow:


PostgreSQL Data Warehouse

      ↓

Apache Superset

      ↓

Business Insights

# 5. Dockerized Environment

The complete platform runs using Docker Compose.

Services:


docker-compose.yml

├── PostgreSQL
├── Apache Airflow
├── dbt
└── Apache Superset


Benefits:

- Reproducible development environment
- Easy deployment
- Consistent configurations


