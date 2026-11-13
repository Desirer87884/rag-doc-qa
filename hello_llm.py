import os
from dotenv import load_dotenv
import requests
load_dotenv()
api_key = os.getenv("DEEPSEEK_API_KEY")
if not api_key:
    raise SystemExit("Error: DEEPSEEK_API_KEY not found in environment variables. Please set it in the .env file.")
url = "https://api.deepseek.com/chat/completions"
headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json",
}
pay_load = {
    "model": "deepseek-chat",
    "messages": [
        {"role": "system", "content": "你是一个简洁的助手，回答不超过两句话。"},
        {"role": "user", "content": "用一句话解释什么是 HTTP。"},
    ],
    "temperature": 0.3,
}

resp = requests.post(url,headers=headers,json=pay_load,timeout=30)
print("HTTP Status Code:", resp.status_code)

data = resp.json()
print("Response:", data["choices"][0]["message"]["content"])
print("用量：",data["usage"])