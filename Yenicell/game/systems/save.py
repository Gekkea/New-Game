import os
import json
from game.config import SAVE_DIR, AUTO_SAVE_FILE

os.makedirs(SAVE_DIR, exist_ok=True)

def autosave(state):
    with open(AUTO_SAVE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)

def load_autosave():
    if os.path.exists(AUTO_SAVE_FILE):
        with open(AUTO_SAVE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return None

def save_slot(state, slot=1):
    path = os.path.join(SAVE_DIR, f"save{slot}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)

def load_slot(slot=1):
    path = os.path.join(SAVE_DIR, f"save{slot}.json")
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return None