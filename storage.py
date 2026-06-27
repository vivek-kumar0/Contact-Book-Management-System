import json
import os

FILE_NAME = "contacts.json"

# -------------------- LOAD --------------------

def load_contacts():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []

# -------------------- SAVE --------------------

def save_contacts(contacts):
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(contacts, file, indent=4)
    except Exception as e:
        print("Error saving contacts:", e)