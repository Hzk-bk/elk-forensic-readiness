import urllib.request
import json

base_url = "http://localhost:9200"
headers = {"Content-Type": "application/json"}

# Activate trial license
data = json.dumps({}).encode("utf-8")
req = urllib.request.Request(
    f"{base_url}/_license/start_trial?acknowledge=true",
    data=data,
    headers=headers,
    method="POST"
)

response = urllib.request.urlopen(req)
print("Trial activated:", response.read().decode())
print("✅ Trial license active!")