import json
import os

FILE = "expenses.json"

def load():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

def save(expenses):
    with open(FILE, "w") as f:
        json.dump(expenses, f, indent=4)