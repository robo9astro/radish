import json

def validate_json(raw):
    try:
        data = json.loads(raw)
        return True, data
    except json.JSONDecodeError:
        return False, None