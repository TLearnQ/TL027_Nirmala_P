
import requests

data = requests.post(
    "https://httpbin.org/post",
    headers={"Authorization": "Bearer mytoken"},
    json={"msg": "hello"}
)

print(data.json()["headers"].get("Authorization") == "Bearer mytoken")
