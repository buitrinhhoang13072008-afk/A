import urllib.request
import json

url = "https://api.chucknorris.io/jokes/random"
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})

try:
    with urllib.request.urlopen(req) as response:
        data = json.loads(response.read().decode("utf-8"))
        print(data["value"])
except Exception as e:
    print(f"Error fetching joke: {e}")