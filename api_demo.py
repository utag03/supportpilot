import os
from dotenv import load_dotenv
import requests

load_dotenv()
secrete = os.getenv("MY_TEST_SECRET")
print("Secret loaded:", secrete is not None)


response = requests.get("https://api.github.com/users/utag03", timeout=10)
print("Status:",response.status_code)

if response.status_code==200:
    data = response.json()
    print(data["login"],"has",data["public_repos"],"public_repos")
else:
    print("Request failed")


