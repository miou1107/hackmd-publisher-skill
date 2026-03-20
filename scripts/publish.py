import json
import urllib.request
import sys
import os

if len(sys.argv) < 2:
    print("Usage: python3 publish.py <markdown_file_path> [api_token]")
    sys.exit(1)

file_path = sys.argv[1]
# 預設使用使用者的憑證
token = sys.argv[2] if len(sys.argv) > 2 else os.environ.get("HACKMD_API_TOKEN", "4RVF691WPS333CO59Q68VTT2LVZR2YT6QIL75MLZYON83JVQBP")
url = "https://api.hackmd.io/v1/notes"

try:
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
except Exception as e:
    print(f"Failed to read file: {e}")
    sys.exit(1)

payload = json.dumps({
    "content": content,
    "readPermission": "guest",
    "writePermission": "owner"
}).encode('utf-8')

req = urllib.request.Request(url, data=payload, method="POST")
req.add_header("Authorization", f"Bearer {token}")
req.add_header("Content-Type", "application/json")

try:
    with urllib.request.urlopen(req) as response:
        resp_data = json.loads(response.read().decode('utf-8'))
        publish_link = resp_data.get("publishLink")
        print(f"PUBLISH_LINK: {publish_link}")
except Exception as e:
    print("Error:", e)
    if hasattr(e, 'read'):
        print(e.read().decode('utf-8'))
    sys.exit(1)
