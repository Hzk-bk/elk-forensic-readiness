# Log Integrity and AI-Augmented Forensic Readiness

## 🔍 Project Description

This project implements a **centralized logging system** with **AI-powered noise reduction** using the ELK Stack (Elasticsearch, Logstash, Kibana) combined with a custom Python anomaly detection engine.

### Real-Life Application
In real-world cybersecurity environments, systems generate thousands of log entries every day. Security analysts face the challenge of identifying genuine threats hidden within massive volumes of normal activity. This system solves that problem by:
- **Centralizing** all logs from multiple sources into one searchable platform
- **Automatically detecting** anomalies using an AI engine that filters out normal traffic
- **Visualizing** threats in an interactive dashboard for rapid incident response
- **Demonstrating forensic readiness** — the ability to investigate security incidents using preserved, structured log data

---

## 🛠️ Technologies & Containers Used

| Technology | Version | Role |
|---|---|---|
| Elasticsearch | 8.12.0 | Log storage and indexing engine |
| Logstash | 8.12.0 | Log ingestion and parsing pipeline |
| Kibana | 8.12.0 | Visualization and dashboards |
| Python | 3.11 | Custom AI anomaly detection engine |
| Docker | Latest | Container orchestration |
| Docker Compose | Latest | Multi-container management |

### Containers:
- `elk-project-elasticsearch-1` — Stores and indexes all log data (port 9200)
- `elk-project-logstash-1` — Reads, parses, and forwards logs to Elasticsearch
- `elk-project-kibana-1` — Web dashboard for visualization (port 5601)
- `anomaly-detector` — Custom Python AI engine (built from Dockerfile)

---

## 📁 Project Structure

elk-forensic-readiness/
│
├── docker-compose.yml              # Launches full ELK stack
├── Dockerfile                      # Custom Python anomaly detector image
├── README.md                       # This file
│
├── logstash/
│   └── pipeline/
│       └── logstash.conf           # Log ingestion pipeline config
│
├── logs/
│   └── sample.log                  # Log data (simulated + real Windows logs)
│
└── scripts/
├── generate_logs.py            # Generates simulated log data
├── anomaly_detection.py        # AI anomaly detection engine
└── ml_setup.py                 # Elasticsearch ML setup utilities

---

## 🚀 Step-by-Step Instructions to Run the Project

### Prerequisites
- Windows 10/11 64-bit (or Linux/Mac)
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and running
- [Python 3.x](https://www.python.org/downloads/) installed
- At least 4GB free RAM
- At least 10GB free disk space

### Step 1: Clone the Repository
```bash
git clone https://github.com/Hzk-bk/elk-forensic-readiness.git
cd elk-forensic-readiness
```

### Step 2: Generate Log Data
```bash
python scripts/generate_logs.py
```

### Step 3: Launch the ELK Stack
```bash
docker compose up -d
```

### Step 4: Open Kibana

http://localhost:5601

### Step 5: Create a Data View in Kibana
1. Click ☰ menu → **Stack Management** → **Data Views**
2. Click **Create data view**
3. Set Name and Index pattern to `logs-*`
4. Set Timestamp field to `@timestamp`
5. Click **Save data view to Kibana**

### Step 6: Run AI Anomaly Detection
```bash
python scripts/anomaly_detection.py
```

### Step 7: View Anomalies in Kibana
1. Go to **☰ menu → Discover**
2. Select the **anomalies** data view
3. Set time range to **Last 5 years**

### Step 8: Stop the Stack
```bash
docker compose down
```

---

## 🏗️ Architecture

LOG SOURCES
├── Simulated Logs (generate_logs.py)
└── Real Windows Security Event Logs (PowerShell)
│
▼
LOGSTASH
Reads, parses, forwards logs
│
▼
ELASTICSEARCH
Stores logs and anomalies
│              │
▼              ▼
KIBANA      PYTHON AI ENGINE
Dashboard   Detects anomalies

---

## 📊 Results

| Metric | Value |
|---|---|
| Total logs processed | 479 |
| Normal logs filtered | 424 (88.5%) |
| Anomalies detected | 54 (11.5%) |
| Suspicious IP identified | 45.33.32.156 |
| Brute force attempts | 15 consecutive failed logins |
| Unauthorized access attempts | 10+ /admin endpoint hits |

---

## ⚠️ Notes
- Elastic ML requires a paid license. This project uses a custom Python engine as an equivalent alternative.
- First run may take 5-10 minutes to download Docker images.
- Minimum 4GB free RAM required.

---

## 👤 Author
**Hzk-bk**
GitHub: [https://github.com/Hzk-bk](https://github.com/Hzk-bk)