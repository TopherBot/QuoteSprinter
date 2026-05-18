import sys
import json
import urllib.request

API_URL = "https://api.quotable.io/random"

def fetch_quote():
    try:
        with urllib.request.urlopen(API_URL) as response:
            if response.status != 200:
                raise RuntimeError(f"HTTP {response.status}")
            data = json.loads(response.read().decode())
            return f"\"{data['content']}\" — {data['author']}"
    except Exception as e:
        return f"Error fetching quote: {e}"

if __name__ == "__main__":
    print(fetch_quote())
