import json

def save_details_json(details: dict, filename: str = "details.json"):
    try:
        with open(filename, 'r') as f:
            existing_data = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        existing_data = []

    existing_data.append(details)

    with open(filename, 'w') as f:
        json.dump(existing_data, f, indent=4)
