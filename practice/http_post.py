import requests

r = requests.post(
    "https://httpbin.org/post", 
    json={"title": "三体", "year": 2008},
    timeout=10,
)
print(r.status_code)
print(r.json()["json"])
print(r.json()["headers"]["Content-Type"])
