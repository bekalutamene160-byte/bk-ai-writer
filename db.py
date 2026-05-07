import json
import uuid

DB_FILE = "users.json"


def load_db():
    try:
        with open(DB_FILE, "r") as f:
            return json.load(f)
    except:
        return {"users": [], "history": []}


def save_db(data):
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=2)


def save_post(username: str, topic: str, content: str):
    data = load_db()

    entry = {
        "id": str(uuid.uuid4()),
        "username": username,
        "topic": topic,
        "content": content
    }

    if "history" not in data:
        data["history"] = []

    data["history"].append(entry)
    save_db(data)

    return entry


def get_history(username: str):
    data = load_db()
    return [h for h in data.get("history", []) if h["username"] == username]