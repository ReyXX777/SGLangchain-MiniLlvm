import json
import os

SESSION_FILE = "config/last_session.json"

def save_prompt_tabs(tabs_data: list[dict]):
    os.makedirs(os.path.dirname(SESSION_FILE), exist_ok=True)
    with open(SESSION_FILE, "w", encoding="utf-8") as f:
        json.dump(tabs_data, f, indent=2)

def load_prompt_tabs() -> list[dict]:
    if not os.path.exists(SESSION_FILE):
        return []
    with open(SESSION_FILE, "r", encoding="utf-8") as f:
        return json.load(f)
