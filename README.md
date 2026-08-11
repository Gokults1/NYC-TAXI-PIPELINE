# 🚕 NYC Taxi Data Engineering Pipeline

A hands-on Data Engineering project built while learning the Data Engineering Zoomcamp.

This project demonstrates how to build and orchestrate a data pipeline using **Docker, PostgreSQL, pgAdmin, Python, and Kestra**.

---

## 🏗️ Architecture

```text
              NYC Taxi Data
                    │
                    ▼
             Python Ingestion
             (ingest_data.py)
                    │
                    ▼
               PostgreSQL
                    │
                    ▼
                 Kestra
          Workflow Orchestration
                    │
          ┌─────────┴─────────┐
          ▼                   ▼
      Scheduling            ETL Tasks
          │                   │
          └─────────┬─────────┘
                    ▼
                pgAdmin
          Data Exploration / SQL
````

---

## 🛠️ Technologies Used

* **Python** – Data ingestion and processing
* **PostgreSQL** – Relational database for storing taxi data
* **pgAdmin** – PostgreSQL management and SQL interface
* **Docker** – Containerization and environment setup
* **Docker Compose** – Running multiple services together
* **Kestra** – Workflow orchestration
* **YAML** – Defining Kestra workflows
* **Git & GitHub** – Version control and project management

---

## 📂 Project Structure

```text
Data-engineering/
│
├── docker-compose.yaml
├── ingest_data.py
├── 01_hello_world.yaml
├── dockerfile
├── pyproject.toml
├── uv.lock
├── README.md
│
└── flows/
    └── Kestra workflow files
```

---

## 🚀 Setup

### 1. Clone the repository

```bash
git clone https://github.com/Gokults1/Data-engineering.git
cd Data-engineering
```

### 2. Start the Docker services

```bash
docker compose up -d
```

Check running containers:

```bash
docker ps
```

The project runs services including:

* PostgreSQL
* pgAdmin
* Kestra

---

## 🔄 Data Pipeline

The pipeline follows an ETL-style workflow:

### Extract

NYC Taxi data is obtained from an external data source.

### Transform

Python is used to process and prepare the data for storage.

### Load

The processed data is loaded into PostgreSQL.

### Orchestration

Kestra manages and executes the workflow.

---

## 🐍 Python Data Ingestion

The `ingest_data.py` script is responsible for loading NYC Taxi data into PostgreSQL.

The ingestion process includes:

1. Downloading/reading the taxi dataset
2. Processing the data
3. Creating the PostgreSQL table
4. Loading the records into PostgreSQL

---

## 🔄 Kestra Workflow

Kestra is used to orchestrate the data pipeline.

The workflow demonstrates concepts such as:

* Tasks
* Inputs
* Outputs
* Data extraction
* Python processing
* PostgreSQL integration
* Workflow execution
* Scheduling
* Backfills

Kestra allows the pipeline to be automated instead of manually executing each step.

---

## 🐘 PostgreSQL & pgAdmin

PostgreSQL is used as the database layer.

pgAdmin provides a graphical interface to:

* Connect to PostgreSQL
* View databases and tables
* Execute SQL queries
* Inspect imported NYC Taxi data
* Verify pipeline results

---

## 🐳 Docker

Docker makes the development environment reproducible.

Instead of installing PostgreSQL, pgAdmin, and Kestra individually, the services can be started using:

```bash
docker compose up -d
```

To stop the services:

```bash
docker compose down
```

To view running containers:

```bash
docker ps
```

To view Kestra logs:

```bash
docker compose logs --tail=50 kestra
```

---

## 📊 What I Learned

Through this project, I gained practical experience with:

* Building a basic ETL pipeline
* Working with NYC Taxi datasets
* Python data ingestion
* PostgreSQL databases
* SQL data exploration
* Docker containers
* Docker Compose
* Workflow orchestration with Kestra
* Scheduling data pipelines
* Backfilling historical data
* Connecting different services together
* Debugging container and pipeline errors
* Managing a Data Engineering project using Git and GitHub

---

## 🎯 Future Improvements

The pipeline can be extended by adding:

* Google Cloud Storage (GCS)
* BigQuery
* Cloud-based orchestration
* Data quality checks
* Data transformations
* dbt
* Data visualization
* Automated monitoring

---

## 📚 Learning Resource

This project was developed as part of my learning journey through the **Data Engineering Zoomcamp** by DataTalksClub.

Official course:

[https://github.com/DataTalksClub/data-engineering-zoomcamp](https://github.com/DataTalksClub/data-engineering-zoomcamp)

---

## 👨‍💻 Author

**Gokul**

B.Tech Information Technology

Currently learning and building projects in:

* Data Engineering
* Python
* SQL
* Cloud Computing
* Data Warehousing
* Workflow Orchestration

---

⭐ This repository documents my hands-on journey into Data Engineering.

````


Then your GitHub repository will immediately have a proper project description instead of just a collection of code files.
