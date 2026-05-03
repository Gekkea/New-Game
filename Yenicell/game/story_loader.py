import json
from game.config import STORY_FILE

def load_story():
    with open(STORY_FILE, "r", encoding="utf-8") as f:
        return json.load(f)