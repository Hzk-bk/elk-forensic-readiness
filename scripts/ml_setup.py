import urllib.request
import json

base_url = "http://localhost:9200"

headers = {"Content-Type": "application/json"}

# Step 1: Create ML job
job_config = {
    "description": "Log anomaly detection",
    "analysis_config": {
        "bucket_span": "15m",
        "detectors": [{
            "detector_description": "Count anomalies by log level",
            "function": "count",
            "partition_field_name": "level"
        }]
    },
    "data_description": {
        "time_field": "@timestamp"
    }
}

# Create job
data = json.dumps(job_config).encode("utf-8")
req = urllib.request.Request(f"{base_url}/_ml/anomaly_detectors/log-anomaly-job", data=data, headers=headers, method="PUT")
response = urllib.request.urlopen(req)
print("Job created:", response.read().decode())

# Step 2: Create datafeed
datafeed_config = {
    "job_id": "log-anomaly-job",
    "indices": ["logs-*"],
    "query": {"match_all": {}}
}

data = json.dumps(datafeed_config).encode("utf-8")
req = urllib.request.Request(f"{base_url}/_ml/datafeeds/datafeed-log-anomaly-job", data=data, headers=headers, method="PUT")
response = urllib.request.urlopen(req)
print("Datafeed created:", response.read().decode())

print("✅ ML job setup complete!")