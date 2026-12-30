
import json
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
HISTORY_PATH = os.path.join(DATA_DIR, "history.json")


def initialize():
    os.makedirs(DATA_DIR, exist_ok=True)

    if not os.path.exists(HISTORY_PATH):
        with open(HISTORY_PATH, "w", encoding="utf-8") as file:
            json.dump([], file)


def read_history():
    initialize()

    try:
        with open(HISTORY_PATH, "r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, list):
            return data

        return []

    except (json.JSONDecodeError, OSError):
        return []


def add(action, details):
    records = read_history()

    records.append({
        "date": datetime.now().strftime("%d.%m.%Y %H:%M:%S"),
        "action": action,
        "details": details
    })

    records = records[-1000:]

    with open(HISTORY_PATH, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=4, ensure_ascii=False)


def show():
    records = read_history()

    if not records:
        print("History is empty.")
        return

    for record in records[-15:]:
        print(
            f"[{record['date']}] "
            f"{record['action']}: {record['details']}"
        )
