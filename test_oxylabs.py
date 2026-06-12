import os
import requests
from dotenv import load_dotenv

load_dotenv()
payload = {
    "source": "amazon_product",
    "query": "9355382863",
    "parse": True,
    "domain": "com"
}
username = os.getenv("OXYLABS_USERNAME")
password = os.getenv("OXYLABS_PASSWORD")

response = requests.post("https://realtime.oxylabs.io/v1/queries", auth=(username, password), json=payload)
print("Status:", response.status_code)
print("Response:", response.text)
