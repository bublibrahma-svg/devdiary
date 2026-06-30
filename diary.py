import json
import os
from datetime import date

DIARY_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "diary.json")


def load_entries():
    if os.path.exists(DIARY_FILE):
        with open(DIARY_FILE, "r") as f:
            return json.load(f)
    return []


def save_entry(message):
    entries = load_entries()
    entries.append({"date": str(date.today()), "message": message})
    with open(DIARY_FILE, "w") as f:
        json.dump(entries, f, indent=2)


def main():
    message = input("Diary entry: ")
    save_entry(message)
    print(f"Saved entry for {date.today()}.")


if __name__ == "__main__":
    main()
