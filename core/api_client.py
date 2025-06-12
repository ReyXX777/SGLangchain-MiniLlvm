import requests
from config import settings

def send_prompt(prompt: str, stream: bool = False):
    headers = {"Content-Type": "application/json"}
    payload = {
        "model": settings.DEFAULT_MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "stream": stream
    }

    response = requests.post(settings.API_BASE_URL, json=payload, headers=headers, stream=stream)
    return response
