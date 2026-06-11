import urllib.request
import json

req = urllib.request.Request("http://localhost:9200/_license")
response = urllib.request.urlopen(req)
print(json.dumps(json.loads(response.read().decode()), indent=2))