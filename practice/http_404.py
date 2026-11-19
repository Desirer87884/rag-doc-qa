import requests

r = requests.get(
    "https://httpbin.org/status/404",
    timeout=10,
)
# 对照实验：requests.get("https://httpbin.org/status/500", timeout=10)
print(r.status_code)
print(r.ok)
try:
    r.raise_for_status()
except requests.HTTPError as e:
    print("捕获到:", type(e).__name__, "|", e)
