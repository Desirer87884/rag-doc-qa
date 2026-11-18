import requests

r = requests.get(
    "https://httpbin.org/get",
    params={"q": "python", "page": 2},
    timeout=10,
)
print(r.status_code)
print(r.headers["Content-Type"])
print(r.json()["args"])
print(r.url)
print(r.json())
