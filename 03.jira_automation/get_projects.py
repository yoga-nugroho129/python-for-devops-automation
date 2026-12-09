# This code sample uses the 'requests' library:
# http://docs.python-requests.org
import requests
from requests.auth import HTTPBasicAuth
import json

url = "https://<domain>.atlassian.net/rest/api/3/project"

API_TOKEN = ""

auth = HTTPBasicAuth("<email@example.com>", API_TOKEN)

headers = {
  "Accept": "application/json"
}

response = requests.request(
   "GET",
   url,
   headers=headers,
   auth=auth
)

output = json.loads(response.text)

print(output[0]["name"])