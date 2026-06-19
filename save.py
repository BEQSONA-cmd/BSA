import json
from typing import List

def save_details_json(details: List[dict], filename: str = "details.json"):
    with open(filename, 'w', encoding='utf-8') as file:
        json.dump(details, file, ensure_ascii=False, indent=2)
