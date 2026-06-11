import urllib.request
import json
from collections import Counter

base_url = "http://localhost:9200"

# Fetch logs from Elasticsearch
req = urllib.request.Request(
    f"{base_url}/logs-*/_search?size=1000",
    headers={"Content-Type": "application/json"}
)
response = urllib.request.urlopen(req)
data = json.loads(response.read().decode())

logs = data["hits"]["hits"]
print(f"✅ Fetched {len(logs)} logs\n")

# Analyze logs
levels = Counter()
anomalies = []
ips = Counter()
users = Counter()

for log in logs:
    source = log["_source"]
    level = source.get("level", "UNKNOWN")
    msg = source.get("msg", "")
    levels[level] += 1

    # Extract IP if present
    if "IP:" in msg:
        ip = msg.split("IP:")[-1].strip()
        ips[ip] += 1

    # Detect anomalies
    if level == "ERROR":
        anomalies.append({
            "timestamp": source.get("@timestamp"),
            "level": level,
            "message": msg,
            "type": "Error Event"
        })
    elif level == "WARN":
        anomalies.append({
            "timestamp": source.get("@timestamp"),
            "level": level,
            "message": msg,
            "type": "Warning Event"
        })

# Print results
print("=== LOG LEVEL SUMMARY ===")
for level, count in levels.items():
    print(f"  {level}: {count} occurrences")

print("\n=== TOP IPs ===")
for ip, count in ips.most_common(5):
    print(f"  {ip}: {count} requests")

print(f"\n=== ANOMALIES DETECTED: {len(anomalies)} ===")
for a in anomalies:
    print(f"  [{a['type']}] {a['timestamp']} - {a['message']}")

# Send anomalies back to Elasticsearch
print("\n📤 Sending anomalies to Elasticsearch...")
for a in anomalies:
    data = json.dumps(a).encode("utf-8")
    req = urllib.request.Request(
        f"{base_url}/anomalies/_doc",
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )
    urllib.request.urlopen(req)

print(f"✅ {len(anomalies)} anomalies indexed successfully!")
print("\n🎯 Check Kibana Discover for 'anomalies' index!")